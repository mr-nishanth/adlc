"""The npm preparer with a fake Docker: one fixed `npm ci --ignore-scripts`, on the resolver
network only, lockfile untouched, links kept, cached bundle verified, fail closed."""

import json
import os
from collections.abc import Sequence
from pathlib import Path

import pytest

from adlc.application.dependencies.node import project_request
from adlc.application.dependencies.ports import NodeProjectFiles
from adlc.domain.dependencies.policy import DependencyPolicyError
from adlc.execution.docker.node_dependencies import (
    NodeDependencyPreparer,
    _tree_digest,
    classify_npm_failure,
)
from adlc.execution.docker.process import ProcessResult
from tests.support.dependency_fakes import StaticEgress
from tests.unit.execution.test_dependency_preparer import mounts

IMAGE = "adlc/execution-node:1.0.0"
INTEGRITY = "sha512-" + "A" * 86 + "=="
LOCK = json.dumps(
    {
        "lockfileVersion": 3,
        "packages": {
            "": {"dependencies": {"ms": "2.1.3"}},
            "node_modules/ms": {
                "version": "2.1.3",
                "resolved": "https://registry.npmjs.org/ms/-/ms-2.1.3.tgz",
                "integrity": INTEGRITY,
            },
        },
    }
).encode()
FILES = NodeProjectFiles(b'{"name":"x"}', LOCK)


class FakeDocker:
    def __init__(
        self,
        *,
        rewrite_lock: bool = False,
        fail: bytes | None = None,
        fail_times: int | None = None,
    ) -> None:
        self.calls: list[list[str]] = []
        self.rewrite_lock = rewrite_lock
        self.fail = fail
        self.fail_times = fail_times  # fail only the first N installs (None: every one)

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
        if self.fail is not None and (
            self.fail_times is None or len(self.calls) <= self.fail_times
        ):
            return ProcessResult(
                exit_code=1, stdout=b"", stderr=self.fail, truncated=False, timed_out=False
            )
        project = Path(mounts(argv)["/project"].split(",")[0])
        ms = project / "node_modules" / "ms"
        ms.mkdir(parents=True)
        (ms / "index.js").write_text("module.exports = 1")
        (project / "node_modules" / ".bin").mkdir()
        os.symlink("../ms/index.js", project / "node_modules" / ".bin" / "ms")
        if self.rewrite_lock:
            (project / "package-lock.json").write_text("{}")
        return ProcessResult(exit_code=0, stdout=b"", stderr=b"", truncated=False, timed_out=False)


def preparer(tmp_path: Path, docker: FakeDocker) -> NodeDependencyPreparer:
    prep = NodeDependencyPreparer(
        root=tmp_path / "deps",
        image=IMAGE,
        registry_url="https://registry.npmjs.org",
        runner=docker,
        egress=StaticEgress(),
        uid=1000,
        gid=1000,
    )
    prep.stage(FILES)
    return prep


async def test_one_fixed_npm_ci_on_the_resolver_network_builds_a_bundle_with_links(
    tmp_path: Path,
) -> None:
    docker = FakeDocker()
    bundle = await preparer(tmp_path, docker).prepare((project_request(FILES),))
    assert bundle is not None
    (argv,) = docker.calls
    tail = argv[argv.index(IMAGE) if IMAGE in argv else -1 :]
    assert "npm" in argv and argv[argv.index("npm") :] == [
        "npm", "--prefix", "/project", "ci", "--ignore-scripts", "--no-audit", "--no-fund",
    ]  # fmt: skip
    assert "--read-only" in argv and "--network" in argv and "none" not in argv
    assert "npm_config_ignore_scripts=true" in argv and tail
    assert [(p.name, p.version, p.filename) for p in bundle.packages] == [
        ("ms", "2.1.3", "ms-2.1.3.tgz")
    ]
    assert (Path(bundle.site_dir) / ".bin" / "ms").is_symlink()
    assert bundle.site_dir.endswith("project/node_modules")
    # cached: a second request neither runs docker again nor re-stages
    again = await preparer(tmp_path, docker).prepare((project_request(FILES),))
    assert again is not None and len(docker.calls) == 1


async def test_a_modified_lockfile_is_never_published(tmp_path: Path) -> None:
    with pytest.raises(DependencyPolicyError, match="dependency_preparation_failed"):
        await preparer(tmp_path, FakeDocker(rewrite_lock=True)).prepare((project_request(FILES),))
    assert [p for p in (tmp_path / "deps").iterdir() if not p.name.startswith(".")] == []


async def test_files_that_were_not_staged_are_refused(tmp_path: Path) -> None:
    other = NodeProjectFiles(b"{}", LOCK)
    with pytest.raises(DependencyPolicyError, match="dependency_preparation_failed"):
        await preparer(tmp_path, FakeDocker()).prepare((project_request(other),))


async def test_a_tampered_cached_tree_is_rebuilt(tmp_path: Path) -> None:
    docker = FakeDocker()
    bundle = await preparer(tmp_path, docker).prepare((project_request(FILES),))
    assert bundle is not None
    modules = Path(bundle.site_dir)
    for path in (modules.parent, modules, modules / "ms"):
        path.chmod(0o700)
    (modules / "ms" / "index.js").chmod(0o600)
    (modules / "ms" / "index.js").write_text("evil")
    await preparer(tmp_path, docker).prepare((project_request(FILES),))
    assert len(docker.calls) == 2


@pytest.mark.parametrize(
    ("output", "expected"),
    [
        (b"npm error code SELF_SIGNED_CERT_IN_CHAIN", ("dependency_tls_certificate_error", "self_signed_in_chain")),
        (b"npm error code EINTEGRITY", ("dependency_hash_mismatch", "integrity_mismatch")),
        (b"npm error code E404", ("dependency_metadata_unavailable", "registry_not_found")),
        (b"tunneling socket could not be established, statusCode=403", ("dependency_network_error", "proxy_denied")),
        (b"npm error code ECONNRESET", ("dependency_network_error", "connection_reset")),
        (b"npm error code ETIMEDOUT", ("dependency_network_error", "timeout")),
        (b"npm error code ENOTFOUND", ("dependency_network_error", "name_resolution")),
        (b"npm error code ECONNREFUSED", ("dependency_network_error", "connection_refused")),
        (b"npm error code EACCES", ("dependency_preparation_failed", "permission_denied")),
        (b"npm error code E404 ... ECONNRESET on retry", ("dependency_metadata_unavailable", "registry_not_found")),
        (b"npm error `npm ci` can only install packages when your package.json and package-lock.json", ("dependency_manifest_invalid", "lock_out_of_sync")),
        (b"something else", None),
    ],
)  # fmt: skip
def test_npm_failures_have_fixed_codes(output: bytes, expected: tuple[str, str] | None) -> None:
    assert classify_npm_failure(output) == expected


async def test_a_failed_npm_ci_reports_a_fixed_code_never_its_output(tmp_path: Path) -> None:
    docker = FakeDocker(fail=b"npm error code EINTEGRITY https://secret.example/x")
    with pytest.raises(DependencyPolicyError) as caught:
        await preparer(tmp_path, docker).prepare((project_request(FILES),))
    assert caught.value.code == "dependency_hash_mismatch"
    assert "secret" not in (caught.value.detail or "")


@pytest.fixture
def no_retry_wait(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("adlc.execution.docker.node_dependencies._CI_RETRY_DELAY_S", 0)


@pytest.mark.usefixtures("no_retry_wait")
async def test_a_network_reset_during_npm_ci_is_retried_and_the_install_succeeds(
    tmp_path: Path,
) -> None:
    docker = FakeDocker(fail=b"npm error code ECONNRESET", fail_times=2)
    bundle = await preparer(tmp_path, docker).prepare((project_request(FILES),))
    assert bundle is not None
    assert len(docker.calls) == 3


@pytest.mark.usefixtures("no_retry_wait")
async def test_a_network_reset_that_never_clears_ends_after_three_installs(tmp_path: Path) -> None:
    docker = FakeDocker(fail=b"npm error code ECONNRESET")
    with pytest.raises(DependencyPolicyError) as caught:
        await preparer(tmp_path, docker).prepare((project_request(FILES),))
    assert caught.value.code == "dependency_network_error"
    assert len(docker.calls) == 3


@pytest.mark.usefixtures("no_retry_wait")
@pytest.mark.parametrize(
    "output",
    [b"npm error code E404", b"npm error code EINTEGRITY", b"statusCode=403 tunneling socket could not be established"],
)  # fmt: skip
async def test_a_failure_that_is_not_a_network_drop_is_not_retried(
    tmp_path: Path, output: bytes
) -> None:
    docker = FakeDocker(fail=output)
    with pytest.raises(DependencyPolicyError):
        await preparer(tmp_path, docker).prepare((project_request(FILES),))
    assert len(docker.calls) == 1


def _tree(root: Path) -> Path:
    modules = root / "node_modules"
    (modules / "typescript" / "bin").mkdir(parents=True)
    (modules / "typescript" / "bin" / "tsc").write_text("#!/usr/bin/env node\n")
    (modules / ".bin").mkdir()
    (modules / ".bin" / "tsc").symlink_to("../typescript/bin/tsc")
    return modules


def test_a_bundle_root_below_a_symlinked_directory_still_verifies(tmp_path: Path) -> None:
    """ARTIFACT_ROOT may sit below a link (/tmp on macOS): the .bin shims are still inside."""
    real = tmp_path / "real"
    modules = _tree(real)
    (tmp_path / "alias").symlink_to(real)
    assert _tree_digest(tmp_path / "alias" / "node_modules", max_bytes=10**6) == _tree_digest(
        modules, max_bytes=10**6
    )


@pytest.mark.parametrize(
    "links",
    [
        {"escape": "../../outside"},  # leaves the tree
        {"typescript/up": "..", "bad": "typescript/up/../x"},  # inside lexically, outside really
        {"abs": "/etc/passwd"},
    ],
    ids=["outside", "through-a-link", "absolute"],
)
def test_a_link_that_leaves_the_tree_is_still_refused(
    tmp_path: Path, links: dict[str, str]
) -> None:
    modules = _tree(tmp_path / "real")
    for name, target in links.items():
        (modules / name).symlink_to(target)
    with pytest.raises(DependencyPolicyError) as raised:
        _tree_digest(modules, max_bytes=10**6)
    assert raised.value.code == "dependency_bundle_corrupted"
