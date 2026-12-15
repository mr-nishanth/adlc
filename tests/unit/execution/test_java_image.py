"""The Java execution image (task W2a): its container toolchain, per-family image resolution and
identity, release manifest, Dockerfile pins and the guarantee that a Java family never falls back to
the Python one. Nothing here needs Docker."""

from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path
from typing import Any

import pytest

from ai_code_change_agent import composition
from ai_code_change_agent.composition import (
    execution_adapters,
    execution_families,
    require_execution_image,
)
from ai_code_change_agent.core.config import Settings
from ai_code_change_agent.core.errors import ConfigurationError
from ai_code_change_agent.domain.dependencies.maven_project import (
    JAVA_RUNTIME_MAJOR,
    MAVEN_VERSION,
)
from ai_code_change_agent.execution.docker import runtime as rt
from ai_code_change_agent.execution.docker.java_toolchain import (
    JAVA_CONTAINER,
    MAVEN_BASEDIR,
    MAVEN_BUNDLE_REPOSITORY,
    MAVEN_REPOSITORY_MOUNT,
)
from ai_code_change_agent.execution.docker.node_toolchain import NODE_CONTAINER
from ai_code_change_agent.execution.docker.release_manifest import (
    DEFAULT_JAVA_MANIFEST,
    JavaReleaseManifest,
    ManifestError,
    ReleaseManifest,
    load_java_release_manifest,
    load_node_release_manifest,
)

ROOT = Path(__file__).resolve().parents[3]
DIGEST = "sha256:" + "ef" * 32
IMAGE_ID = "sha256:" + "ab" * 32
REPO = "ghcr.io/example-org/acca-execution-java"
JAVA_IMAGE = "ai-code-change-agent/execution-java:0.1.0"
GOOD: dict[str, Any] = {
    "schema_version": 1,
    "profile": "java",
    "repository": REPO,
    "digest": DIGEST,
    "platform": "linux/amd64",
    "image_id": IMAGE_ID,
    "source_commit": "0123456789abcdef0123456789abcdef01234567",
    "build_run": "https://github.com/example-org/acca/actions/runs/123456789",
}


# ----- the container toolchain ----------------------------------------------------------------


def test_java_results_are_not_captured_through_a_launcher() -> None:
    assert JAVA_CONTAINER.capture_argv(["mvn", "test"]) is None


def test_sandbox_and_command_env_are_fixed_identical_and_offline(tmp_path: Path) -> None:
    sandbox = JAVA_CONTAINER.sandbox_env(tmp_path, None)
    command = JAVA_CONTAINER.command_env(["mvn", "test"], {}, tmp_path, None)
    assert sandbox == command
    assert sandbox == {
        "HOME": "/tmp",  # noqa: S108
        "MAVEN_BASEDIR": MAVEN_BASEDIR,
        "MAVEN_ARGS": f"-B -ntp -o -C -Dmaven.repo.local={MAVEN_REPOSITORY_MOUNT}",
        "MAVEN_OPTS": "",
        "JAVA_TOOL_OPTIONS": "",
        "JDK_JAVA_OPTIONS": "",
        "_JAVA_OPTIONS": "",
    }
    assert MAVEN_REPOSITORY_MOUNT == "/m2"
    assert not any(k.startswith(("PYTHON", "PIP", "npm_", "NODE")) for k in sandbox)


def test_a_profile_cannot_override_the_fixed_java_environment(tmp_path: Path) -> None:
    profile = {
        "MAVEN_OPTS": "-javaagent:/x.jar",
        "JAVA_TOOL_OPTIONS": "-Xmx9g",
        "JDK_JAVA_OPTIONS": "--add-opens a/b=ALL-UNNAMED",
        "_JAVA_OPTIONS": "-Xmx9g",
        "MAVEN_ARGS": "-U",
        "MAVEN_BASEDIR": "/workspace",
        "A": "b",
    }
    env = JAVA_CONTAINER.command_env(["mvn", "test"], profile, tmp_path, None)
    fixed = JAVA_CONTAINER.sandbox_env(tmp_path, None)
    assert {k: env[k] for k in fixed} == fixed
    assert env["A"] == "b"


def test_the_maven_repository_mounts_read_only_from_the_bundle() -> None:
    assert JAVA_CONTAINER.dependency_args(None) == []
    assert MAVEN_BUNDLE_REPOSITORY == "repo"
    assert JAVA_CONTAINER.dependency_args("/deps/b1") == [
        "--mount",
        "type=bind,src=/deps/b1/repo,dst=/m2,readonly",
    ]


def test_the_sandbox_takes_the_mount_and_env_from_the_java_toolchain(tmp_path: Path) -> None:
    from datetime import UTC, datetime
    from uuid import uuid4

    from ai_code_change_agent.application.workspaces.models import WorkspaceHandle
    from ai_code_change_agent.execution.docker.sandbox import SandboxLimits, sandbox_run_argv

    handle = WorkspaceHandle(
        id="ws-1", request_id=uuid4(), attempt_id=uuid4(), repository_id=uuid4(),
        profile_version_id=uuid4(), base_commit_sha="a" * 40, baseline_tree_hash="b" * 64,
        created_at=datetime.now(UTC), dependency_dir="/deps/b1",
    )  # fmt: skip
    argv = sandbox_run_argv(
        docker="docker", name="aica-sbx-0123abcd-0123456789ab", image=JAVA_IMAGE, work=tmp_path,
        handle=handle, writable=True, limits=SandboxLimits(), uid=1000, gid=1000,
        toolchain=JAVA_CONTAINER,
    )  # fmt: skip
    joined = " ".join(argv)
    assert "src=/deps/b1/repo,dst=/m2,readonly" in joined
    assert "PYTHONPATH" not in joined and "node_modules" not in joined
    assert "--env=MAVEN_OPTS=" in joined or "MAVEN_OPTS=" in joined
    assert argv[argv.index("--network") + 1] == "none" and "--read-only" in argv


# ----- per-family image presence check -------------------------------------------------------


def _inspect(monkeypatch: pytest.MonkeyPatch, labels: Any, rc: int = 0) -> None:
    def fake_run(cmd: list[str], **_kw: Any) -> subprocess.CompletedProcess[bytes]:
        out = json.dumps(labels).encode() + b"\n"
        return subprocess.CompletedProcess(cmd, rc, out, b"Error: No such image: x" if rc else b"")

    monkeypatch.setattr(subprocess, "run", fake_run)


@pytest.mark.parametrize(
    ("labels", "state"),
    [
        ({"ai-code-change-agent.toolchain": "java"}, "present"),
        ({"ai-code-change-agent.toolchain": "node"}, "wrong_toolchain"),
        ({"ai-code-change-agent.toolchain": "python"}, "wrong_toolchain"),
        ({"ai-code-change-agent.test-result-protocol": "v4"}, "wrong_toolchain"),
        (None, "wrong_toolchain"),
    ],
)
def test_the_java_image_must_declare_the_java_toolchain(
    monkeypatch: pytest.MonkeyPatch, labels: Any, state: str
) -> None:
    _inspect(monkeypatch, labels)
    assert rt.check_image_present("a:b", toolchain="java") == state


def test_java_is_never_checked_as_python_and_python_and_node_are_unchanged(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _inspect(monkeypatch, {"ai-code-change-agent.toolchain": "java"})
    assert rt.check_image_present("a:b", toolchain="java") == "present"
    assert rt.check_image_present("a:b") == "outdated"
    assert rt.check_image_present("a:b", toolchain="node") == "wrong_toolchain"
    with pytest.raises(ValueError, match="unknown toolchain"):
        rt.check_image_present("a:b", toolchain="ruby")


def test_a_missing_java_image_is_missing(monkeypatch: pytest.MonkeyPatch) -> None:
    _inspect(monkeypatch, None, rc=1)
    assert rt.check_image_present("a:b", toolchain="java") == "missing"


# ----- settings ------------------------------------------------------------------------------


def _s(**kw: Any) -> Settings:
    return Settings(_env_file=None, workspace_root="/var/acca-test", **kw)


def test_java_image_settings_are_validated_and_empty_is_unset() -> None:
    assert _s().workspace_java_image is None and _s().workspace_java_image_id is None
    s = _s(workspace_java_image=JAVA_IMAGE, workspace_java_image_id=IMAGE_ID)
    assert s.workspace_java_image == JAVA_IMAGE and s.workspace_java_image_id == IMAGE_ID
    with pytest.raises(ValueError, match="WORKSPACE_JAVA_IMAGE"):
        _s(workspace_java_image="img; rm -rf /")
    with pytest.raises(ValueError, match="WORKSPACE_JAVA_IMAGE_ID"):
        _s(workspace_java_image_id="sha256:abc")


def test_empty_java_image_env_is_unset(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("WORKSPACE_JAVA_IMAGE", "")
    monkeypatch.setenv("WORKSPACE_JAVA_IMAGE_ID", "")
    s = Settings(_env_file=None)
    assert s.workspace_java_image is None and s.workspace_java_image_id is None


def test_the_maven_repository_url_is_validated_like_the_other_registries() -> None:
    assert _s().dependency_maven_repository_url == "https://repo.maven.apache.org/maven2"
    assert (
        _s(
            dependency_maven_repository_url="https://nexus.example.com/repo/"
        ).dependency_maven_repository_url
        == "https://nexus.example.com/repo"
    )
    for bad in ("http://repo.example.com/m2", "https://user:pw@repo.example.com/m2", "file:///x"):
        with pytest.raises(ValueError, match="DEPENDENCY_MAVEN_REPOSITORY_URL"):
            _s(dependency_maven_repository_url=bad)


# ----- release manifest ----------------------------------------------------------------------


def _write(tmp_path: Path, data: Any) -> Path:
    path = tmp_path / "java-image.json"
    path.write_text(json.dumps(data))
    return path


def test_a_java_manifest_names_the_immutable_reference(tmp_path: Path) -> None:
    manifest = load_java_release_manifest(_write(tmp_path, GOOD))
    assert manifest.reference == f"{REPO}@{DIGEST}" and manifest.profile == "java"
    arm = load_java_release_manifest(_write(tmp_path, {**GOOD, "platform": "linux/arm64"}))
    assert arm.platform == "linux/arm64"


def test_the_committed_java_manifest_pins_the_published_linux_amd64_image() -> None:
    assert DEFAULT_JAVA_MANIFEST == ROOT / "release" / "java-image.json"
    manifest = load_java_release_manifest()
    assert manifest.platform == "linux/amd64"
    assert manifest.reference.startswith("ghcr.io/")
    assert re.search(r"@sha256:[0-9a-f]{64}$", manifest.reference)


def test_a_missing_java_manifest_is_refused(tmp_path: Path) -> None:
    with pytest.raises(ManifestError) as err:
        load_java_release_manifest(tmp_path / "nope.json")
    assert err.value.code == "manifest_missing"


@pytest.mark.parametrize(
    "data",
    [
        {**GOOD, "profile": "node"},
        {**GOOD, "profile": "python"},
        {**GOOD, "extra": 1},
        {**GOOD, "platform": "linux/s390x"},
        {**GOOD, "digest": "sha256:abc"},
        {k: v for k, v in GOOD.items() if k != "image_id"},
    ],
)
def test_a_malformed_java_manifest_is_refused(tmp_path: Path, data: dict[str, Any]) -> None:
    with pytest.raises(ManifestError) as err:
        load_java_release_manifest(_write(tmp_path, data))
    assert err.value.code == "manifest_invalid"


def test_manifests_are_not_interchangeable_with_java(tmp_path: Path) -> None:
    with pytest.raises(ManifestError):
        load_node_release_manifest(_write(tmp_path, GOOD))


# ----- composition: per-family resolution, identity, no fallback -----------------------------


@pytest.fixture(autouse=True)
def _fresh_manifest_cache() -> None:
    for fn in (
        composition._java_release_manifest,
        composition._node_release_manifest,
        composition._release_manifest,
    ):
        fn.cache_clear()


def test_the_families_are_python_node_java_in_that_order() -> None:
    assert execution_families(_s(workspace_image="py:1")) == ("python",)
    assert execution_families(_s(workspace_java_image=JAVA_IMAGE)) == ("python", "java")
    both = _s(workspace_node_image="node:1", workspace_java_image=JAVA_IMAGE)
    assert execution_families(both) == ("python", "node", "java")


def test_the_java_image_resolves_by_its_own_setting_and_pin() -> None:
    plain = _s(workspace_image="py:1", workspace_java_image=JAVA_IMAGE)
    assert composition._image(plain, "java") == JAVA_IMAGE
    pinned = _s(
        workspace_image="py:1", workspace_java_image=JAVA_IMAGE, workspace_java_image_id=IMAGE_ID
    )
    assert composition._image(pinned, "java") == IMAGE_ID
    assert composition._image(pinned, "python") == "py:1"  # python is unchanged


def test_there_is_no_fallback_to_another_image() -> None:
    with pytest.raises(ConfigurationError, match="WORKSPACE_JAVA_IMAGE"):
        composition._image(_s(workspace_image="py:1"), "java")  # never the python image
    with pytest.raises(ConfigurationError, match="no execution image"):
        composition._image(_s(workspace_image="py:1"), "ruby")  # an unknown family is not python


def test_an_unknown_family_has_no_identity_or_manifest_to_fall_back_on() -> None:
    s = _s(workspace_image="py:1")
    with pytest.raises(ConfigurationError, match="no image identity"):
        composition._require_image_identity(s, lambda _i, _p: "verified", "ruby")
    with pytest.raises(ConfigurationError, match="no release manifest"):
        composition._require_release_identity(s, lambda _m: "verified", "ruby")


def test_a_configured_family_without_an_adapter_never_routes_to_python(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    settings = _s(workspace_image="py:1")
    monkeypatch.setattr(composition, "execution_families", lambda _s: ("python", "ruby"))
    with pytest.raises(ConfigurationError, match=r"ruby toolchain family.*no execution adapter"):
        execution_adapters(settings)
    monkeypatch.undo()
    # and without the image, the Python-only registration is unchanged
    assert list(execution_adapters(settings)) == ["python"]


class Probe:
    def __init__(self, check: str = "present", pin: str = "verified", release: str = "verified"):
        self.check_state, self.pin, self.release = check, pin, release
        self.calls: list[str] = []

    def present(self, image: str) -> str:
        self.calls.append(f"present:{image}")
        return self.check_state

    def identity(self, image: str, pin: str | None) -> str:
        self.calls.append(f"identity:{image}:{pin}")
        return self.pin

    def state(self, manifest: Any) -> str:
        self.calls.append(f"release:{manifest.profile}")
        return self.release


def _start(s: Settings, p: Probe) -> None:
    require_execution_image(s, p.present, p.identity, p.state)


def test_worker_start_verifies_the_configured_java_image_too() -> None:
    p = Probe()
    _start(_s(workspace_image="py:1", workspace_java_image=JAVA_IMAGE), p)
    assert "present:py:1" in p.calls and f"present:{JAVA_IMAGE}" in p.calls
    assert p.calls.count("identity:py:1:None") == 1 and f"identity:{JAVA_IMAGE}:None" in p.calls


def test_worker_start_without_a_java_image_checks_python_only() -> None:
    p = Probe()
    _start(_s(workspace_image="py:1"), p)
    assert p.calls == ["identity:py:1:None", "present:py:1"]


@pytest.mark.parametrize(
    ("state", "match"),
    [
        ("missing", "execution-java.*make image-build-java"),
        ("wrong_toolchain", "not a java execution image"),
        ("docker_unavailable", "Docker is not reachable"),
    ],
)
def test_a_java_image_that_is_missing_or_of_another_family_blocks_start(
    state: str, match: str
) -> None:
    class P(Probe):
        def present(self, image: str) -> str:
            return "present" if image == "py:1" else state

    with pytest.raises(ConfigurationError, match=match):
        _start(_s(workspace_image="py:1", workspace_java_image=JAVA_IMAGE), P())


def test_the_default_java_check_requires_the_java_label(monkeypatch: pytest.MonkeyPatch) -> None:
    seen: list[tuple[str, str]] = []

    def fake(image: str, docker: str = "docker", toolchain: str = "python") -> str:
        seen.append((image, toolchain))
        return "present"

    monkeypatch.setattr(composition, "check_image_present", fake)
    s = _s(workspace_image="py:1", workspace_java_image=JAVA_IMAGE)
    require_execution_image(s, None, lambda _i, _p: "verified")
    assert seen == [("py:1", "python"), (JAVA_IMAGE, "java")]


def test_a_java_pin_that_does_not_hold_blocks_start() -> None:
    class P(Probe):
        def identity(self, image: str, pin: str | None) -> str:
            return "mismatch" if image == JAVA_IMAGE else "verified"

    with pytest.raises(ConfigurationError, match="WORKSPACE_JAVA_IMAGE_ID"):
        _start(_s(workspace_image="py:1", workspace_java_image=JAVA_IMAGE), P())


JAVA_MANIFEST = JavaReleaseManifest.model_validate(GOOD)
PY_MANIFEST = ReleaseManifest.model_validate(
    {**GOOD, "profile": "python", "repository": "ghcr.io/example-org/acca-execution-python",
     "digest": "sha256:" + "11" * 32, "image_id": "sha256:" + "22" * 32}
)  # fmt: skip


def _prod(java_image: str | None, **kw: Any) -> Settings:
    s = Settings(
        _env_file=None,
        workspace_root="/var/acca-test",
        workspace_image=PY_MANIFEST.reference,
        workspace_java_image=java_image,
        **kw,
    )
    return s.model_copy(update={"app_env": "production"})


def _manifests(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(composition, "load_release_manifest", lambda: PY_MANIFEST)
    monkeypatch.setattr(composition, "load_java_release_manifest", lambda: JAVA_MANIFEST)


def test_production_runs_the_java_manifest_image_id(monkeypatch: pytest.MonkeyPatch) -> None:
    _manifests(monkeypatch)
    s = _prod(JAVA_MANIFEST.reference)
    assert composition._image(s, "java") == IMAGE_ID
    p = Probe()
    _start(s, p)
    assert f"present:{IMAGE_ID}" in p.calls and "release:java" in p.calls


@pytest.mark.parametrize("image", [JAVA_IMAGE, f"{REPO}:latest", f"{REPO}@sha256:{'0' * 64}"])
def test_production_refuses_any_java_image_but_the_manifest_reference(
    monkeypatch: pytest.MonkeyPatch, image: str
) -> None:
    _manifests(monkeypatch)
    with pytest.raises(ConfigurationError, match=r"execution_image_not_approved.*WORKSPACE_JAVA"):
        _start(_prod(image), Probe())


def test_production_without_a_java_manifest_refuses_a_configured_java_image(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(composition, "load_release_manifest", lambda: PY_MANIFEST)

    def gone() -> JavaReleaseManifest:
        raise ManifestError("manifest_missing", "the java manifest is not usable")

    monkeypatch.setattr(composition, "load_java_release_manifest", gone)
    with pytest.raises(ConfigurationError, match="manifest_missing"):
        _start(_prod(f"{REPO}@{DIGEST}"), Probe())


def test_a_java_release_mismatch_blocks_production(monkeypatch: pytest.MonkeyPatch) -> None:
    _manifests(monkeypatch)

    class P(Probe):
        def state(self, manifest: Any) -> str:
            return "mismatch" if manifest.profile == "java" else "verified"

    with pytest.raises(ConfigurationError, match="execution_image_mismatch"):
        _start(_prod(JAVA_MANIFEST.reference), P())


def test_node_behaviour_is_unchanged_next_to_java() -> None:
    assert NODE_CONTAINER.capture_argv(["npm", "test"]) is None
    node_only = _s(workspace_image="py:1", workspace_node_image="node:1")
    assert composition._image(node_only, "node") == "node:1"


# ----- Dockerfile ----------------------------------------------------------------------------


def _dockerfile() -> str:
    return (ROOT / "docker" / "execution-java" / "Dockerfile").read_text()


def test_the_dockerfile_pins_match_the_runtime_constants() -> None:
    text = _dockerfile()
    base = re.search(
        r"^ARG JDK_IMAGE=eclipse-temurin:(\d+)-jdk-noble@(sha256:[0-9a-f]{64})$", text, re.M
    )
    assert base is not None, "the base must be eclipse-temurin:<major>-jdk-noble@sha256:<digest>"
    assert int(base.group(1)) == JAVA_RUNTIME_MAJOR
    assert re.search(rf"^ARG MAVEN_VERSION={re.escape(MAVEN_VERSION)}$", text, re.M)
    label = re.search(r'org\.opencontainers\.image\.description="([^"]*)"', text)
    assert label is not None
    assert f"Temurin JDK {JAVA_RUNTIME_MAJOR}" in label.group(1)
    assert f"Apache Maven {MAVEN_VERSION}" in label.group(1)
    assert re.findall(r"^FROM \$\{JDK_IMAGE\}", text, re.M)  # every stage starts from the pin


def test_the_dockerfile_follows_the_execution_image_conventions() -> None:
    text = _dockerfile()
    assert re.search(r"^ENTRYPOINT \[\]$", text, re.M)
    assert not re.search(r"^USER ", text, re.M)  # the runtime injects the non-root user
    assert re.search(r"^WORKDIR /workspace$", text, re.M)
    assert 'ai-code-change-agent.toolchain="java"' in text
    assert "ai-code-change-agent.test-result-protocol" not in text


def test_the_dockerfile_provides_the_empty_root_owned_maven_basedir() -> None:
    text = _dockerfile()
    assert f"mkdir {MAVEN_BASEDIR} && chmod 555 {MAVEN_BASEDIR}" in text
