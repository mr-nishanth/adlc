"""Real Docker: the Node validation toolchain in the locally built Node execution image (task T4).
Local result (Docker Desktop), not the Linux acceptance run.

Records what `node --check` does per extension in node 24.24.0: .js, .mjs and .cjs parse (a syntax
error fails each); TypeScript and JSX are rejected even when valid, so the platform never gives
them to node. Run with: uv run pytest -m docker -rs tests/integration/test_node_checks_docker.py.
A missing Docker or image is a SKIP with a reason (build with: make image-build-node)."""

import os
import shutil
import subprocess
import uuid
from pathlib import Path

import pytest

from ai_code_change_agent.agents.coding.schemas import ImplementationPlan
from ai_code_change_agent.application.workspaces.models import ChangeOp, FileChange
from ai_code_change_agent.domain.repositories.command_policy import CommandPolicy
from ai_code_change_agent.domain.repositories.templates import node_profile
from ai_code_change_agent.execution.docker.node_toolchain import NODE_CONTAINER
from ai_code_change_agent.execution.docker.runtime import DockerWorkspaceRuntime
from ai_code_change_agent.validation.engine import ValidationEngine, ValidationInput
from ai_code_change_agent.validation.node_checks import NODE_CHECKS
from ai_code_change_agent.validation.schemas import CheckKind, CheckStatus
from tests.unit.execution.fakes import ListBaseline

pytestmark = pytest.mark.docker
IMAGE = os.environ.get("WORKSPACE_NODE_IMAGE", "ai-code-change-agent/execution-node:0.1.0")
PYTHON_IMAGE = os.environ.get("WORKSPACE_IMAGE", "ai-code-change-agent/execution-python:0.3.0")
BASE = {"package.json": b'{"name": "x"}', "README.md": b"# x\n"}
GOOD = b"const a = 1;\nmodule.exports = a;\n"
BAD = b"const = ;\n"
ESM = b'import fs from "node:fs";\nexport default fs;\n'
TS = b"const x: number = 1;\nexport {x};\n"
JSX = b"const e = <div/>;\n"


def _docker(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(  # noqa: S603 - fixed docker argv in a test helper
        ["docker", *args],  # noqa: S607
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )


@pytest.fixture(scope="module", autouse=True)
def docker_ready() -> None:
    if shutil.which("docker") is None:
        pytest.skip("docker CLI not found")
    if _docker("version", "--format", "{{.Server.Version}}").returncode != 0:
        pytest.skip("docker daemon not reachable")
    if _docker("image", "inspect", IMAGE).returncode != 0:
        pytest.skip(f"node image '{IMAGE}' is not built (make image-build-node)")


async def _check(
    tmp_path: Path,
    path: str,
    content: bytes,
    files: dict[str, bytes] | None = None,
    dependency_dir: str | None = None,
) -> tuple[CheckStatus, str | None, str]:
    change = FileChange(path, ChangeOp.CREATE, content)

    async def baseline() -> ListBaseline:
        return ListBaseline(dict(files or BASE))

    plan = ImplementationPlan.model_validate(
        {
            "summary": "s",
            "acceptance_criteria": ["a"],
            "changes": [{"path": path, "operation": "create", "purpose": "p"}],
            "tests": [],
        }
    )
    d = ValidationInput(
        uuid.uuid4(), uuid.uuid4(), uuid.uuid4(), uuid.uuid4(), "c" * 40, node_profile(),
        plan, (change,), baseline, dependency_dir=dependency_dir,
    )  # fmt: skip
    runtime = DockerWorkspaceRuntime(
        root=tmp_path / "ws",
        images={"node": IMAGE},
        policy=CommandPolicy(),
        containers={"node": NODE_CONTAINER},
        dependency_root=tmp_path / "deps",
    )
    report = await ValidationEngine(runtime, toolchains={"node": NODE_CHECKS}).validate(d)
    syntax = next((c for c in report.checks if c.kind is CheckKind.SYNTAX), None)
    assert syntax is not None, (report.decision, report.reasons)
    return syntax.status, syntax.reason_code, syntax.detail or ""


@pytest.mark.parametrize("path", ["src/a.js", "src/a.mjs", "src/a.cjs"])
async def test_a_valid_file_parses_in_each_javascript_extension(tmp_path: Path, path: str) -> None:
    status, _, detail = await _check(tmp_path, path, GOOD if path.endswith("js") else b"1;\n")
    assert status is CheckStatus.PASSED, detail


@pytest.mark.parametrize("path", ["src/a.js", "src/a.mjs", "src/a.cjs"])
async def test_a_syntax_error_fails_in_each_javascript_extension(tmp_path: Path, path: str) -> None:
    status, reason, detail = await _check(tmp_path, path, BAD)
    assert (status, reason) == (CheckStatus.FAILED, "syntax_error"), detail
    assert "SyntaxError" in detail


async def test_module_syntax_in_a_plain_js_file_parses_on_node_24(tmp_path: Path) -> None:
    status, _, detail = await _check(tmp_path, "src/esm.js", ESM)
    assert status is CheckStatus.PASSED, detail  # node 24 detects a module by its syntax


@pytest.mark.parametrize(("path", "content"), [("src/a.ts", TS), ("src/v.jsx", JSX)])
async def test_typescript_and_jsx_are_never_given_to_node(
    tmp_path: Path, path: str, content: bytes
) -> None:
    status, reason, _ = await _check(tmp_path, path, content)
    assert status is CheckStatus.BLOCKED  # not parsed by node, and nothing else proves them
    assert reason in {"typecheck_unavailable", "check_script_unavailable"}


def test_node_itself_rejects_valid_typescript_and_jsx_which_is_why(tmp_path: Path) -> None:
    (tmp_path / "ok.ts").write_bytes(TS)
    (tmp_path / "ok.jsx").write_bytes(JSX)
    for name in ("ok.ts", "ok.jsx"):
        done = _docker(
            "run", "--rm", "--network", "none", "-v", f"{tmp_path}:/w:ro", "-w", "/w",
            "--entrypoint", "node", IMAGE, "--check", name,
        )  # fmt: skip
        assert done.returncode != 0, name


async def test_the_typecheck_script_judges_a_typescript_change_with_the_real_bundle(
    tmp_path: Path,
) -> None:
    """Real npm ci through the resolver proxy (network), then the sandboxed `npm run typecheck`:
    a correct file passes, a type error fails as typecheck_failed (never syntax_error)."""
    import httpx

    from tests.integration.test_node_dependency_bundle_docker import FIXTURES, prepared

    try:
        httpx.get("https://registry.npmjs.org/ms", timeout=10).raise_for_status()  # noqa: ASYNC210
    except Exception:
        pytest.skip("npm registry not reachable from this host")
    if _docker("image", "inspect", os.environ.get("WORKSPACE_IMAGE", PYTHON_IMAGE)).returncode:
        pytest.skip("the python image (resolver proxy) is not built")
    _, site, _, _ = await prepared(tmp_path, "ts")
    root = FIXTURES / "ts"
    files = {str(p.relative_to(root)): p.read_bytes() for p in root.rglob("*") if p.is_file()}
    ok = b"export const answer: number = 42;\n"
    status, _, detail = await _check(tmp_path, "src/ok.ts", ok, files, str(site))
    assert status is CheckStatus.PASSED, detail
    assert "typecheck: passed" in detail
    bad = b"export const answer: number = 'forty-two';\n"
    status, reason, detail = await _check(tmp_path, "src/bad.ts", bad, files, str(site))
    assert (status, reason) == (CheckStatus.FAILED, "typecheck_failed"), detail
    assert "TS2322" in detail


LINT = b"const fs = require('node:fs');\nconst t = fs.readFileSync('src/view.jsx', 'utf8');\nprocess.exit(t.includes('<') ? 0 : 1);\n"


def _pkg(**scripts: str) -> bytes:
    import json

    return json.dumps({"name": "x", "scripts": scripts}).encode()


async def test_a_jsx_change_is_judged_by_the_repository_lint_script_in_the_sandbox(
    tmp_path: Path,
) -> None:
    """Local proof: no packages needed; the script runs read-only in the real node image."""
    bundle = tmp_path / "deps" / "bundle"
    bundle.mkdir(parents=True)
    files = {**BASE, "package.json": _pkg(lint="node lint.js"), "lint.js": LINT}
    status, reason, detail = await _check(tmp_path, "src/view.jsx", JSX, files, str(bundle))
    assert status is CheckStatus.PASSED, (reason, detail)
    assert "npm run lint: passed" in detail and "typecheck" not in detail
    failing = {**files, "lint.js": b"process.exit(3);\n"}  # red before the change too (T9)
    status, reason, _ = await _check(tmp_path, "src/view.jsx", JSX, failing, str(bundle))
    assert (status, reason) == (CheckStatus.BLOCKED, "check_failed_before_change")


# fails while any file in src/ holds the word BAD (exit code only)
BAD_LINT = (
    b"const fs = require('node:fs');\n"
    b"const bad = fs.readdirSync('src').some((f) => fs.readFileSync('src/' + f, 'utf8').includes('BAD'));\n"
    b"process.exit(bad ? 1 : 0);\n"
)


async def test_a_failing_lint_is_blamed_on_the_change_only_when_the_base_passes(
    tmp_path: Path,
) -> None:
    """T9, real sandbox: the same lint script runs once more on the untouched base tree (the
    workspace reset to the baseline, same image, bundle mount and hardening). Base green and
    after red is FAILED (the change broke it); base red and after red is BLOCKED
    check_failed_before_change (the repository was red already, never repaired)."""
    bundle = tmp_path / "deps" / "bundle"
    bundle.mkdir(parents=True)
    files = {**BASE, "package.json": _pkg(lint="node lint.js"), "lint.js": BAD_LINT}
    green = {**files, "src/ok.js": b"module.exports = 1;\n"}
    status, reason, detail = await _check(
        tmp_path, "src/view.jsx", b"BAD <p/>;\n", green, str(bundle)
    )
    assert (status, reason) == (CheckStatus.FAILED, "check_script_failed"), detail
    red = {**files, "src/old.js": b"// BAD\nmodule.exports = 1;\n"}
    status, reason, detail = await _check(tmp_path, "src/view.jsx", JSX, red, str(bundle))
    assert (status, reason) == (CheckStatus.BLOCKED, "check_failed_before_change"), detail
    assert "npm run lint was already failing before the change" in detail


async def test_a_js_file_with_jsx_defers_to_the_repository_script(tmp_path: Path) -> None:
    bundle = tmp_path / "deps" / "bundle"
    bundle.mkdir(parents=True)
    files = {**BASE, "package.json": _pkg(lint="node lint.js"), "lint.js": b"process.exit(0);\n"}
    status, _, detail = await _check(tmp_path, "src/App.js", JSX, files, str(bundle))
    assert status is CheckStatus.PASSED, detail  # node said "Unexpected token '<'", then lint ran
    status, reason, _ = await _check(tmp_path, "src/App.js", JSX, dict(BASE), str(bundle))
    assert (status, reason) == (CheckStatus.BLOCKED, "check_script_unavailable")


async def test_a_missing_native_binary_of_an_install_script_package_is_blocked(
    tmp_path: Path,
) -> None:
    """Real npm ci --ignore-scripts bundle (esbuild, bufferutil have install scripts that never
    run): a script that needs their native build fails, and that is BLOCKED, never FAILED."""
    import httpx

    from tests.integration.test_node_dependency_bundle_docker import FIXTURES, prepared

    try:
        httpx.get("https://registry.npmjs.org/ms", timeout=10).raise_for_status()  # noqa: ASYNC210
    except Exception:
        pytest.skip("npm registry not reachable from this host")
    if _docker("image", "inspect", PYTHON_IMAGE).returncode:
        pytest.skip("the python image (resolver proxy) is not built")
    _, site, _, _ = await prepared(tmp_path, "scripts")
    root = FIXTURES / "scripts"
    files = {str(p.relative_to(root)): p.read_bytes() for p in root.rglob("*") if p.is_file()}
    files["package.json"] = _pkg(
        # the from-source build output the skipped install script would have produced; the package
        # also ships prebuilt binaries for some platforms (linux-x64), so a prebuild lookup would
        # pass there and prove nothing
        build="node -e \"require('/workspace/node_modules/bufferutil/build/Release/bufferutil.node')\""
    )
    status, reason, detail = await _check(tmp_path, "src/v.jsx", JSX, files, str(site))
    assert (status, reason) == (CheckStatus.BLOCKED, "dependency_install_scripts_unsupported"), (
        detail
    )
    assert "bufferutil" in detail
    files["package.json"] = _pkg(build='node -e "process.exit(0)"')
    status, _, detail = await _check(tmp_path, "src/v.jsx", JSX, files, str(site))
    assert status is CheckStatus.PASSED, detail  # install-script packages alone never block
