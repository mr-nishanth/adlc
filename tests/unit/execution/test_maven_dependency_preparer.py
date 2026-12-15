"""The Maven preparer with a fake Docker: poms only reach the container, one fixed prefetch on the
resolver network, a generated settings.xml, poms untouched, cached bundle verified, fail closed."""

import json
from collections.abc import Sequence
from pathlib import Path

import pytest

from ai_code_change_agent.application.dependencies.maven import project_digest, project_request
from ai_code_change_agent.application.dependencies.ports import MavenProjectFiles
from ai_code_change_agent.core.config import Settings
from ai_code_change_agent.domain.dependencies.policy import DependencyPolicyError
from ai_code_change_agent.execution.docker.java_toolchain import (
    JAVA_CONTAINER,
    MAVEN_BUNDLE_REPOSITORY,
    MAVEN_REPOSITORY_MOUNT,
)
from ai_code_change_agent.execution.docker.maven_dependencies import (
    CHECKSUM_POLICY,
    PROVENANCE,
    MavenDependencyPreparer,
    build_java_dependency_toolchain,
    classify_maven_failure,
    maven_settings_xml,
)
from ai_code_change_agent.execution.docker.process import ProcessResult
from ai_code_change_agent.execution.docker.resolver_network import ResolverEgress
from tests.support.dependency_fakes import TEST_NETWORK, TEST_PROXY, StaticEgress
from tests.unit.execution.test_dependency_preparer import mounts
from tests.unit.execution.test_resolver_tls import _pem_certificate

IMAGE = "ai-code-change-agent/execution-java:0.1.0"
REPOSITORY = "https://repo.maven.apache.org/maven2"
POM = b"<project><modelVersion>4.0.0</modelVersion></project>"
FILES = MavenProjectFiles((("module-a/pom.xml", POM + b"<!-- a -->"), ("pom.xml", POM)))


class FakeDocker:
    def __init__(self, *, change_pom: bool = False, fail: bytes | None = None) -> None:
        self.calls: list[list[str]] = []
        self.change_pom = change_pom
        self.fail = fail
        self.seen_project: dict[str, bytes] = {}  # everything that was in /project at run time

    async def run(self, argv: Sequence[str], *, deadline: float, max_output: int) -> ProcessResult:
        argv = list(argv)
        if argv[1:3] == ["image", "inspect"]:
            out = b"sha256:" + b"2" * 64 + b"\n"
            return ProcessResult(
                exit_code=0, stdout=out, stderr=b"", truncated=False, timed_out=False
            )
        if argv[1] in {"ps", "rm"}:
            return ProcessResult(
                exit_code=0, stdout=b"", stderr=b"", truncated=False, timed_out=False
            )
        self.calls.append(argv)
        project = Path(mounts(argv)["/project"].split(",")[0])
        repo = Path(mounts(argv)["/repo"].split(",")[0])
        self.seen_project = {
            p.relative_to(project).as_posix(): p.read_bytes()
            for p in project.rglob("*")  # noqa: ASYNC240
            if p.is_file()
        }
        if self.fail is not None:
            return ProcessResult(
                exit_code=1, stdout=b"", stderr=self.fail, truncated=False, timed_out=False
            )
        artifact = repo / "org" / "example" / "lib" / "1.0"
        artifact.mkdir(parents=True)
        (artifact / "lib-1.0.jar").write_bytes(b"jar")
        (artifact / "_remote.repositories").write_text("lib-1.0.jar>central=\n")
        if self.change_pom:
            (project / "pom.xml").write_bytes(b"<project/>")
        return ProcessResult(exit_code=0, stdout=b"", stderr=b"", truncated=False, timed_out=False)


def preparer(tmp_path: Path, docker: FakeDocker, **kw: object) -> MavenDependencyPreparer:
    prep = MavenDependencyPreparer(
        root=tmp_path / "deps",
        image=IMAGE,
        repository_url=REPOSITORY,
        runner=docker,
        egress=StaticEgress(),
        uid=1000,
        gid=1000,
        **kw,
    )
    prep.stage(FILES)
    return prep


async def test_only_the_poms_and_a_settings_file_reach_the_container(tmp_path: Path) -> None:
    docker = FakeDocker()
    await preparer(tmp_path, docker).prepare((project_request(FILES),))
    assert sorted(docker.seen_project) == [".adlc-settings.xml", "module-a/pom.xml", "pom.xml"]
    assert docker.seen_project["pom.xml"] == POM
    assert docker.seen_project["module-a/pom.xml"] == POM + b"<!-- a -->"


async def test_the_container_runs_one_fixed_argv_and_env_hardened_on_the_resolver_network(
    tmp_path: Path,
) -> None:
    docker = FakeDocker()
    bundle = await preparer(tmp_path, docker).prepare((project_request(FILES),))
    assert bundle is not None
    (argv,) = docker.calls
    image_at = argv.index(IMAGE) if IMAGE in argv else argv.index("sha256:" + "2" * 64)
    assert argv[image_at + 1 :] == [
        "/opt/acca/acca-maven-prefetch", "/project", "/repo", "/project/.adlc-settings.xml",
    ]  # fmt: skip
    assert argv[argv.index("--network") + 1] == TEST_NETWORK
    for flag in ("--rm", "--read-only", "--cap-drop", "ALL", "no-new-privileges"):
        assert flag in argv
    assert argv[argv.index("--user") + 1] == "1000:1000"
    assert argv[argv.index("--pull") + 1] == "never"
    envs = [argv[i + 1] for i, a in enumerate(argv) if a == "--env"]
    assert "HOME=/tmp" in envs and "MAVEN_OPTS=-Xmx512m" in envs
    assert not [e for e in envs if e.startswith(("HTTPS_PROXY", "MAVEN_ARGS", "JAVA_TOOL"))]
    assert not any(e.startswith("ACCA_CA_FILE") for e in envs)  # no CA configured
    mount = mounts(argv)
    assert set(mount) == {"/project", "/repo"}
    assert not mount["/project"].endswith("readonly") and not mount["/repo"].endswith("readonly")
    assert bundle.packages == () and bundle.site_dir.endswith(bundle.key)


async def test_hardening_flags_are_those_of_the_node_preparer(tmp_path: Path) -> None:
    from ai_code_change_agent.application.dependencies.node import project_request as node_request
    from tests.unit.execution.test_node_dependency_preparer import FILES as NODE_FILES
    from tests.unit.execution.test_node_dependency_preparer import FakeDocker as NodeFake
    from tests.unit.execution.test_node_dependency_preparer import preparer as node_preparer

    node_docker = NodeFake()
    await node_preparer(tmp_path / "n", node_docker).prepare((node_request(NODE_FILES),))
    docker = FakeDocker()
    await preparer(tmp_path / "m", docker).prepare((project_request(FILES),))

    def hardening(argv: list[str]) -> list[str]:
        flags = ("--rm", "--pull", "--network", "--read-only", "--cap-drop", "--security-opt",
                 "--pids-limit", "--memory", "--memory-swap", "--cpus", "--ulimit", "--user",
                 "--tmpfs")  # fmt: skip
        found = [
            f"{a} {argv[i + 1] if a != '--rm' else ''}" for i, a in enumerate(argv) if a in flags
        ]
        return [
            f for f in found if not f.startswith("--ulimit fsize")
        ]  # npm gets 4x the bundle cap

    assert hardening(docker.calls[0]) == hardening(node_docker.calls[0])


def test_the_settings_have_the_proxy_and_the_central_mirror_and_nothing_else() -> None:
    xml = maven_settings_xml(proxy_host="aica-egress-1", proxy_port=3128, repository_url=REPOSITORY)
    import xml.etree.ElementTree as ET

    root = ET.fromstring(xml)  # noqa: S314 - generated here
    assert [child.tag for child in root] == ["proxies", "mirrors"]
    (proxy,) = root.findall("proxies/proxy")
    assert {c.tag: c.text for c in proxy} == {
        "id": "adlc-resolver", "active": "true", "protocol": "https",
        "host": "aica-egress-1", "port": "3128",
    }  # fmt: skip
    (mirror,) = root.findall("mirrors/mirror")
    assert {c.tag: c.text for c in mirror} == {"id": "central", "mirrorOf": "*", "url": REPOSITORY}
    for forbidden in ("servers", "username", "password", "profiles", "localRepository", "offline"):
        assert forbidden not in xml


def test_settings_values_are_escaped() -> None:
    xml = maven_settings_xml(proxy_host="h", proxy_port=1, repository_url="https://x/?a=1&b=<2>")
    assert "a=1&amp;b=&lt;2&gt;" in xml


async def test_the_staged_settings_name_the_resolver_proxy_and_the_approved_repository(
    tmp_path: Path,
) -> None:
    docker = FakeDocker()
    await preparer(tmp_path, docker).prepare((project_request(FILES),))
    settings = docker.seen_project[".adlc-settings.xml"].decode()
    host, _, port = TEST_PROXY.removeprefix("http://").partition(":")
    assert f"<host>{host}</host>" in settings and f"<port>{port}</port>" in settings
    assert f"<url>{REPOSITORY}</url>" in settings and "<id>central</id>" in settings


async def test_the_bundle_layout_and_lock_json(tmp_path: Path) -> None:
    docker = FakeDocker()
    bundle = await preparer(tmp_path, docker).prepare((project_request(FILES),))
    assert bundle is not None
    final = Path(bundle.site_dir)
    names = sorted(p.name for p in final.iterdir())  # noqa: ASYNC240
    assert names == ["lock.json", MAVEN_BUNDLE_REPOSITORY]
    assert JAVA_CONTAINER.dependency_args(bundle.site_dir)[1].endswith(
        f"dst={MAVEN_REPOSITORY_MOUNT},readonly"
    )
    assert (final / "repo" / "org" / "example" / "lib" / "1.0" / "lib-1.0.jar").is_file()
    assert not (final / "repo").stat().st_mode & 0o222  # frozen read-only
    meta = json.loads((final / "lock.json").read_text())
    assert meta["schema"] == 1 and meta["repository"] == REPOSITORY
    assert meta["checksum_policy"] == CHECKSUM_POLICY == "strict"
    assert meta["provenance"] == PROVENANCE == "transport_checksums_only"
    assert meta["poms_sha256"] == {
        path: __import__("hashlib").sha256(raw).hexdigest() for path, raw in FILES.poms
    }
    assert list(meta["poms_sha256"]) == sorted(meta["poms_sha256"])
    assert meta["project_sha256"] == project_digest(FILES) == bundle.lock_sha256
    assert meta["image"] == IMAGE and meta["image_id"] == "sha256:" + "2" * 64
    assert len(meta["repo_sha256"]) == 64 and meta["installed_bytes"] > 0
    assert "install_scripts_not_run" not in meta and "packages" not in meta
    assert "hash" not in json.dumps(meta).replace("poms_sha256", "").replace("sha256", "")


async def test_a_cached_bundle_is_reused(tmp_path: Path) -> None:
    docker = FakeDocker()
    first = await preparer(tmp_path, docker).prepare((project_request(FILES),))
    again = await preparer(tmp_path, docker).prepare((project_request(FILES),))
    assert first is not None and again is not None and first.site_dir == again.site_dir
    assert len(docker.calls) == 1


async def test_a_tampered_cached_repository_is_rebuilt(tmp_path: Path) -> None:
    docker = FakeDocker()
    bundle = await preparer(tmp_path, docker).prepare((project_request(FILES),))
    assert bundle is not None
    final = Path(bundle.site_dir)
    jar = final / "repo" / "org" / "example" / "lib" / "1.0" / "lib-1.0.jar"
    for path in (final, *jar.relative_to(final).parents):
        (final / path).chmod(0o700)
    jar.chmod(0o600)
    jar.write_bytes(b"evil")
    await preparer(tmp_path, docker).prepare((project_request(FILES),))
    assert len(docker.calls) == 2
    assert any(p.name.startswith(".corrupt-") for p in (tmp_path / "deps").iterdir())


async def test_a_pom_changed_during_the_run_is_never_published(tmp_path: Path) -> None:
    with pytest.raises(DependencyPolicyError, match="dependency_preparation_failed") as caught:
        await preparer(tmp_path, FakeDocker(change_pom=True)).prepare((project_request(FILES),))
    assert caught.value.detail == "poms_or_tree_changed"
    assert [p for p in (tmp_path / "deps").iterdir() if not p.name.startswith(".")] == []


async def test_files_that_were_not_staged_are_refused(tmp_path: Path) -> None:
    other = MavenProjectFiles((("pom.xml", b"<project/>"),))
    with pytest.raises(DependencyPolicyError, match="dependency_preparation_failed"):
        await preparer(tmp_path, FakeDocker()).prepare((project_request(other),))


async def test_a_repository_over_the_size_cap_is_refused(tmp_path: Path) -> None:
    with pytest.raises(DependencyPolicyError, match="dependency_limit_exceeded"):
        await preparer(tmp_path, FakeDocker(), max_bytes=1).prepare((project_request(FILES),))


async def test_a_corporate_ca_is_mounted_read_only_and_named_by_env(tmp_path: Path) -> None:
    cert, key = _pem_certificate()
    pem = tmp_path / "ca.pem"
    pem.write_bytes(key + cert)  # the private key in the file is never copied
    docker = FakeDocker()
    await preparer(tmp_path, docker, corporate_ca_file=pem).prepare((project_request(FILES),))
    (argv,) = docker.calls
    assert mounts(argv)["/adlc-ca"].endswith(",readonly")
    assert "ACCA_CA_FILE=/adlc-ca/bundle.pem" in argv


@pytest.mark.parametrize(
    ("output", "expected"),
    [
        (b"sun.security.provider.certpath.SunCertPathBuilderException: PKIX path building failed", ("dependency_tls_certificate_error", "unknown_issuer")),
        (b"unable to find valid certification path to requested target", ("dependency_tls_certificate_error", "unknown_issuer")),
        (b"Checksum validation failed, expected abc but is def", ("dependency_hash_mismatch", "checksum_mismatch")),
        (b"Transfer failed: status code: 403, reason phrase: Forbidden", ("dependency_network_error", "proxy_denied")),
        (b"Tunnel failed, got: 403", ("dependency_network_error", "proxy_denied")),
        (b"Proxy CONNECT aborted", ("dependency_network_error", "proxy_denied")),
        (b"java.net.UnknownHostException: repo.maven.apache.org", ("dependency_network_error", "name_resolution")),
        (b"repo.maven.apache.org: Temporary failure in name resolution", ("dependency_network_error", "name_resolution")),
        (b"java.net.ConnectException: Connection refused", ("dependency_network_error", "connection_refused")),
        (b"Connect timed out", ("dependency_network_error", "timeout")),
        (b"java.net.SocketException: Connection reset", ("dependency_network_error", "connection_reset")),
        (b"Could not find artifact org.x:y:jar:1.0 in central", ("dependency_metadata_unavailable", "artifact_not_found")),
        (b"status code: 404, reason phrase: Not Found", ("dependency_metadata_unavailable", "artifact_not_found")),
        (b"Non-resolvable parent POM for a:b:1: Could not transfer", ("dependency_manifest_invalid", "parent_pom_unresolvable")),
        (b"Malformed POM /project/pom.xml: expected START_TAG", ("dependency_manifest_invalid", "pom_malformed")),
        (b"Could not resolve dependencies for project a:b:jar:1", ("dependency_conflict", "resolution_failed")),
        (b"Fatal error compiling: error: release version 25 not supported", ("dependency_java_unsupported", "release_unsupported")),
        (b"error: invalid target release: 99", ("dependency_java_unsupported", "release_unsupported")),
        (b"UnsupportedClassVersionError: class file major version 69", None),
        (b"Unsupported class file major version 69", ("dependency_java_unsupported", "jdk_unsupported")),
        (b"something else", None),
    ],
)  # fmt: skip
def test_maven_failures_have_fixed_codes(output: bytes, expected: tuple[str, str] | None) -> None:
    assert classify_maven_failure(output) == expected


def test_a_network_marker_wins_over_the_generic_resolution_failure() -> None:
    out = b"Could not resolve dependencies ... UnknownHostException: repo.maven.apache.org"
    assert classify_maven_failure(out) == ("dependency_network_error", "name_resolution")


async def test_a_failed_prefetch_reports_a_fixed_code_never_its_output(tmp_path: Path) -> None:
    docker = FakeDocker(fail=b"Checksum validation failed https://secret.example/x")
    with pytest.raises(DependencyPolicyError) as caught:
        await preparer(tmp_path, docker).prepare((project_request(FILES),))
    assert caught.value.code == "dependency_hash_mismatch"
    assert "secret" not in (caught.value.detail or "")
    assert [p for p in (tmp_path / "deps").iterdir() if not p.name.startswith(".")] == []


async def test_a_denied_host_is_reported_as_policy_not_outage(tmp_path: Path) -> None:
    docker = FakeDocker(fail=b"Tunnel failed, got: 403")
    with pytest.raises(DependencyPolicyError) as caught:
        await preparer(tmp_path, docker).prepare((project_request(FILES),))
    assert caught.value.code == "dependency_network_error"
    assert "allow-list" in (caught.value.detail or "")


async def test_an_unrecognised_failure_is_install_failed(tmp_path: Path) -> None:
    with pytest.raises(DependencyPolicyError, match="dependency_install_failed"):
        await preparer(tmp_path, FakeDocker(fail=b"boom")).prepare((project_request(FILES),))


def test_the_builder_wires_the_repository_host_and_the_images(tmp_path: Path) -> None:
    settings = Settings(_env_file=None)
    chain = build_java_dependency_toolchain(
        settings, image=IMAGE, proxy_image="proxy:1", root=tmp_path
    )
    assert chain.repository_url == settings.dependency_maven_repository_url
    preparer_ = chain.preparer
    assert isinstance(preparer_, MavenDependencyPreparer)
    egress = preparer_.egress
    assert isinstance(egress, ResolverEgress)
    assert egress._allow == frozenset({"repo.maven.apache.org"})
