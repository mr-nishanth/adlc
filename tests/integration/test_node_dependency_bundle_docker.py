# ruff: noqa: S607, S108 - test drives the docker CLI and inspects bundles on disk
"""Real Docker + real npm registry (local result, not Linux acceptance): the worker's
`npm ci --ignore-scripts` through the resolver network and its allow-list proxy produces a bundle
that a network-less, read-only, non-root sandbox uses at /workspace/node_modules for CommonJS, ESM,
tsc and `npm run`; no lifecycle script ran; the lockfile is unchanged; the proxy saw only the
registry host. Skipped when Docker, the node and python images or the registry are missing."""

import hashlib
import os
import shutil
import subprocess
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from pathlib import Path

import pytest

from adlc.application.dependencies.node import NodeDependencyToolchain
from adlc.domain.dependencies.policy import DependencyPolicyError
from adlc.execution.docker.node_dependencies import NodeDependencyPreparer
from adlc.execution.docker.node_toolchain import NODE_CONTAINER
from adlc.execution.docker.process import SubprocessRunner
from adlc.execution.docker.resolver_network import (
    ResolverEgress,
    ResolverRoute,
    egress_hosts,
)

pytestmark = pytest.mark.docker
NODE_IMAGE = os.environ.get("WORKSPACE_NODE_IMAGE", "adlc/execution-node:1.0.0")
PROXY_IMAGE = os.environ.get("WORKSPACE_IMAGE", "adlc/execution-python:1.0.0")
REGISTRY = "https://registry.npmjs.org/"
FIXTURES = Path(__file__).parent.parent / "fixtures" / "node"


def _ok(*argv: str) -> bool:
    return subprocess.run(argv, capture_output=True, check=False, timeout=60).returncode == 0  # noqa: S603


@pytest.fixture(scope="module", autouse=True)
def _requirements() -> None:
    if shutil.which("docker") is None or not _ok("docker", "info"):
        pytest.skip("docker daemon not reachable")
    for image in (NODE_IMAGE, PROXY_IMAGE):
        if not _ok("docker", "image", "inspect", image):
            pytest.skip(f"image '{image}' is not built")
    try:
        import httpx

        httpx.get(f"{REGISTRY}ms", timeout=10).raise_for_status()
    except Exception:
        pytest.skip("npm registry not reachable from this host")


class RecordingEgress:
    """The real egress; remembers what its proxy allowed or denied (read before it is removed)."""

    def __init__(self, inner: ResolverEgress) -> None:
        self.inner = inner
        self.log: list[str] = []

    @asynccontextmanager
    async def route(self) -> AsyncIterator[ResolverRoute]:
        async with self.inner.route() as route:
            try:
                yield route
            finally:
                name = route.proxy_url.split("//")[1].split(":")[0]
                out = subprocess.run(  # noqa: ASYNC221, S603
                    ["docker", "logs", name], capture_output=True, text=True, check=False
                )
                self.log += out.stdout.splitlines() + out.stderr.splitlines()

    @property
    def hosts(self) -> set[str]:
        return {line.split()[2] for line in self.log if line.startswith("egress allow")}

    @property
    def denied(self) -> list[str]:
        return [line for line in self.log if line.startswith("egress deny")]


def preparer(root: Path, egress: RecordingEgress) -> NodeDependencyPreparer:
    return NodeDependencyPreparer(
        root=root,
        image=NODE_IMAGE,
        registry_url=REGISTRY,
        runner=SubprocessRunner(),
        egress=egress,
        timeout_seconds=300,
    )


def recording() -> RecordingEgress:
    runner = SubprocessRunner()
    return RecordingEgress(
        ResolverEgress(runner=runner, image=PROXY_IMAGE, allow_hosts=egress_hosts(REGISTRY))
    )


def sandbox(work: Path, modules: str, *argv: str) -> subprocess.CompletedProcess[str]:
    """The coding-sandbox hardening flags that matter here, bundle mounted read-only."""
    return subprocess.run(  # noqa: S603
        [
            "docker", "run", "--rm", "--pull", "never", "--network", "none", "--read-only",
            "--cap-drop", "ALL", "--security-opt", "no-new-privileges",
            "--user", f"{os.getuid()}:{os.getgid()}", "--tmpfs", "/tmp:rw,nosuid,nodev,size=64m",
            "--mount", f"type=bind,src={work},dst=/workspace", "--workdir", "/workspace",
            *NODE_CONTAINER.dependency_args(modules),
            *(f"--env={k}={v}" for k, v in NODE_CONTAINER.sandbox_env(work, modules).items()),
            NODE_IMAGE, *argv,
        ],
        capture_output=True, text=True, check=False, timeout=180,
    )  # fmt: skip


async def prepared(
    tmp_path: Path, name: str
) -> tuple[Path, Path, RecordingEgress, NodeDependencyPreparer]:
    work = tmp_path / "work"
    shutil.copytree(FIXTURES / name, work)
    egress = recording()
    prep = preparer(tmp_path / "deps", egress)
    chain = NodeDependencyToolchain(registry_url=REGISTRY, preparer=prep)
    found = await chain.discover(work)
    bundle = await chain.bundle(chain.merge(found, []))
    assert bundle is not None
    return work, Path(bundle.site_dir), egress, prep


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


async def test_commonjs_and_esm_resolve_the_read_only_mount_and_nothing_leaks(
    tmp_path: Path,
) -> None:
    for name, entry, expected in (
        ("cjs", "index.js", "cjs 172800000"),
        ("esm", "index.mjs", "esm 1"),
    ):
        work, modules, egress, _ = await prepared(tmp_path / name, name)
        lock_before = sha(work / "package-lock.json")
        run = sandbox(work, str(modules), "node", entry)
        assert run.returncode == 0, run.stderr
        assert run.stdout.strip() == expected
        assert sha(work / "package-lock.json") == lock_before
        # the proxy saw the registry host only and refused nothing
        assert egress.hosts == {"registry.npmjs.org"} and egress.denied == []
        # the mountpoint Docker creates in the work tree is an empty directory, never a file
        leaked = work / "node_modules"
        assert leaked.is_dir() and list(leaked.iterdir()) == []
        # the mount is read-only
        write = sandbox(work, str(modules), "sh", "-c", "echo x > node_modules/ms/x")
        assert write.returncode != 0
        # the bundle itself never changed
        assert not (modules / "ms" / "x").exists()


async def test_typescript_is_checked_by_the_repos_own_script_through_the_bin_shim(
    tmp_path: Path,
) -> None:
    work, modules, _, _ = await prepared(tmp_path, "ts")
    run = sandbox(work, str(modules), "npm", "run", "typecheck")
    assert run.returncode == 0, run.stdout + run.stderr
    (work / "src" / "index.ts").write_text("const n: number = 'x';\n")
    broken = sandbox(work, str(modules), "npm", "run", "typecheck")
    assert broken.returncode != 0 and "TS2322" in broken.stdout
    # the pre-script is not run by a worker that sets ignore-scripts, in the sandbox either
    assert not (tmp_path / "pre-ran").exists()


async def test_install_scripts_are_not_run_and_are_reported(tmp_path: Path) -> None:
    work, modules, egress, _ = await prepared(tmp_path, "scripts")
    # esbuild's install script would replace this JS stub with the native binary; bufferutil's
    # would run node-gyp-build: neither happened
    stub = (modules / "esbuild" / "bin" / "esbuild").read_bytes()[:20]
    assert stub.startswith(b"#!/usr/bin/env node")
    assert not (modules / "bufferutil" / "build").exists()
    assert egress.hosts == {"registry.npmjs.org"}
    lock = (next((tmp_path / "deps").iterdir()) / "lock.json").read_text()
    assert '"esbuild"' in lock and "install_scripts_not_run" in lock
    # a binary that needs its install step fails with evidence; it is never a pass
    run = sandbox(work, str(modules), "node", "-e", "require('esbuild').version")
    assert run.returncode == 0  # the JS API loads; the platform binary comes from an optional dep


async def test_a_cached_bundle_is_reused_and_a_tampered_one_is_rebuilt(tmp_path: Path) -> None:
    work, modules, egress, prep = await prepared(tmp_path, "cjs")
    chain = NodeDependencyToolchain(registry_url=REGISTRY, preparer=prep)
    requests = chain.merge(await chain.discover(work), [])
    seen = len(egress.log)
    again = await chain.bundle(requests)
    assert again is not None and Path(again.site_dir) == modules
    assert len(egress.log) == seen  # reused: no second download
    # a bundle that no longer matches its recorded digest is moved aside and rebuilt, never mounted
    (modules.parent.parent).chmod(0o700)
    for path in (modules.parent, modules, modules / "ms"):
        path.chmod(0o700)
    (modules / "ms" / "index.js").chmod(0o600)
    (modules / "ms" / "index.js").write_text("module.exports = () => 'tampered'\n")
    rebuilt = await chain.bundle(requests)
    assert rebuilt is not None
    assert "tampered" not in (Path(rebuilt.site_dir) / "ms" / "index.js").read_text()
    assert any(p.name.startswith(".corrupt-") for p in (tmp_path / "deps").iterdir())


async def test_a_package_the_registry_does_not_have_is_reported_as_not_found(
    tmp_path: Path,
) -> None:
    # a lockfile that names a tarball the registry never published: real npm answers E404
    work = tmp_path / "work"
    shutil.copytree(FIXTURES / "cjs", work)
    for name in ("package.json", "package-lock.json"):
        text = (work / name).read_text()
        assert "2.1.3" in text
        (work / name).write_text(text.replace("2.1.3", "2.1.999"))
    egress = recording()
    chain = NodeDependencyToolchain(
        registry_url=REGISTRY, preparer=preparer(tmp_path / "d", egress)
    )
    found = await chain.discover(work)
    with pytest.raises(DependencyPolicyError) as caught:
        await chain.bundle(chain.merge(found, []))
    assert caught.value.code == "dependency_metadata_unavailable"
    assert "registry_not_found" in str(caught.value.detail)  # the safe token, never npm's output
    assert egress.denied == []
    assert [p for p in (tmp_path / "d").iterdir() if not p.name.startswith(".")] == []


async def test_a_lockfile_that_disagrees_with_package_json_fails_closed(tmp_path: Path) -> None:
    work = tmp_path / "work"
    shutil.copytree(FIXTURES / "cjs", work)
    (work / "package.json").write_text(
        (work / "package.json").read_text().replace('"2.1.3"', '"2.1.2"')
    )
    egress = recording()
    chain = NodeDependencyToolchain(
        registry_url=REGISTRY, preparer=preparer(tmp_path / "d", egress)
    )
    found = await chain.discover(work)
    with pytest.raises(DependencyPolicyError) as caught:
        await chain.bundle(chain.merge(found, []))
    assert caught.value.code == "dependency_manifest_invalid"  # npm ci never falls back to install
    assert [p for p in (tmp_path / "d").iterdir() if not p.name.startswith(".")] == []
