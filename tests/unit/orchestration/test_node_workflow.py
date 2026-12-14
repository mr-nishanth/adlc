"""A Node repository through the workflow with the real engine and the Node toolchain (scripted
docker): "Add tests" is delivered with its tests NOT RUN (never a block, never a pass), JavaScript
is parsed by node --check, a TypeScript change is judged only by the repository's typecheck script
with the dependency bundle prepared and mounted read-only, and none of it is prepared when no
script needs it."""

import json
from pathlib import Path
from typing import Any

import pytest

from ai_code_change_agent.agents.coding.schemas import ImplementationPlan
from ai_code_change_agent.application.dependencies.node import NodeDependencyToolchain
from ai_code_change_agent.application.dependencies.ports import (
    DependencyBundle,
    LockedPackage,
    NodeProjectFiles,
)
from ai_code_change_agent.application.git_providers.baseline import OpaqueEntry
from ai_code_change_agent.domain.changes.states import AttemptStatus as S
from ai_code_change_agent.domain.dependencies.policy import DependencyRequest
from ai_code_change_agent.domain.repositories.command_policy import CommandPolicy
from ai_code_change_agent.domain.repositories.templates import node_profile_document
from ai_code_change_agent.execution.docker.node_toolchain import NODE_CONTAINER
from ai_code_change_agent.execution.docker.process import ProcessResult
from ai_code_change_agent.execution.docker.runtime import DockerWorkspaceRuntime
from ai_code_change_agent.validation.engine import ValidationEngine
from ai_code_change_agent.validation.node_checks import NODE_CHECKS
from ai_code_change_agent.validation.schemas import Decision
from tests.support.workflow import Rig, StubReader, make_rig
from tests.unit.execution.fakes import IMAGE, NOW
from tests.unit.orchestration.test_task_options_workflow import (
    OptionsJira,
    latest_report,
    run,
)

FIXTURE = Path(__file__).parents[2] / "fixtures" / "node" / "ts"
REGISTRY = "https://registry.npmjs.org/"
PLAIN = {
    "package.json": json.dumps({"name": "plain", "scripts": {"start": "node src/app.js"}}).encode(),
    "package-lock.json": b'{"lockfileVersion": 3, "packages": {}}',
    "src/app.js": b"module.exports = 1;\n",
    "README.md": b"# app\n",
}
TYPED = {
    "package.json": (FIXTURE / "package.json").read_bytes(),
    "package-lock.json": (FIXTURE / "package-lock.json").read_bytes(),
    "tsconfig.json": (FIXTURE / "tsconfig.json").read_bytes(),
    "src/app.ts": b"export const a: number = 1;\n",
}


class FakeNodePreparer:
    def __init__(self, root: Path) -> None:
        self.root = root
        self.staged: list[NodeProjectFiles] = []
        self.calls: list[tuple[DependencyRequest, ...]] = []

    def stage(self, files: NodeProjectFiles) -> None:
        self.staged.append(files)

    async def prepare(self, requests: tuple[DependencyRequest, ...]) -> DependencyBundle:
        self.calls.append(requests)
        site = self.root / "k1" / "node_modules"
        site.mkdir(parents=True, exist_ok=True)
        return DependencyBundle(
            "k1", "b" * 64, str(site), (LockedPackage("typescript", "5.6.3", "t", "a" * 64, 1),)
        )


def _plan(path: str) -> ImplementationPlan:
    return ImplementationPlan.model_validate(
        {
            "summary": "s",
            "acceptance_criteria": ["a"],
            "changes": [{"path": path, "operation": "modify", "purpose": "p"}],
            "tests": ["src/app.test.js: cover it"],
        }
    )


async def _node_rig(
    tmp_path: Path,
    files: dict[str, bytes],
    path: str,
    *labels: str,
    opaque: tuple[OpaqueEntry, ...] = (),
) -> tuple[Rig, FakeNodePreparer]:
    rig = await make_rig(
        tmp_path,
        profile=node_profile_document(),
        approval_mode="automatic",
        reader=StubReader(files, opaque),
    )
    rig.deps.jira = OptionsJira(*labels)
    runner = rig.deps.runtime._runner  # type: ignore[attr-defined]
    runtime = DockerWorkspaceRuntime(
        root=tmp_path / "node-ws",
        images={"node": IMAGE},
        policy=CommandPolicy(),
        runner=runner,
        clock=lambda: NOW,
        uid=1000,
        gid=1000,
        containers={"node": NODE_CONTAINER},
        dependency_root=tmp_path / "deps",
    )
    preparer = FakeNodePreparer(tmp_path / "deps")
    rig.deps.runtime = runtime
    rig.deps.engine = ValidationEngine(runtime, toolchains={"node": NODE_CHECKS})
    rig.deps.toolchains = frozenset({"node"})
    rig.deps.dependency_toolchains = {
        "node": NodeDependencyToolchain(registry_url=REGISTRY, preparer=preparer)
    }
    rig.agent.plan_result = _plan(path)
    rig.agent.edits = [{path: b"export const a: number = 2;\n"}]
    return rig, preparer


def _sandbox_commands(rig: Rig) -> list[list[str]]:
    return [c[c.index(IMAGE) + 1 :] for c in rig.commands if len(c) > 1 and c[1] == "run"]


async def test_add_tests_on_a_node_repository_is_delivered_with_tests_not_run(
    tmp_path: Path,
) -> None:
    rig, preparer = await _node_rig(tmp_path, PLAIN, "src/app.js", "Add tests")
    rig.agent.edits = [{"src/app.js": b"module.exports = 2;\n"}]
    a = await run(rig)
    assert a.status is S.COMPLETED, a.failure_code
    report = await latest_report(rig)
    assert report.decision is Decision.NOT_VALIDATED and not report.passed
    assert report.unobtainable is not None and report.unobtainable.code == "toolchain_runs_no_tests"
    assert [c for c in _sandbox_commands(rig) if c[0] == "node"] == [
        ["node", "--check", "src/app.js"]
    ]
    assert not any(c[0] == "npm" for c in _sandbox_commands(rig))
    assert preparer.calls == [] and preparer.staged == []  # no script needs the packages
    (published,) = rig.publisher.requests
    body = published.pull_request.body  # type: ignore[union-attr]
    assert "TESTS NOT RUN" in body and "cannot run tests for this repository's toolchain" in body
    assert "PASSED" not in body and "Tests: not run" in published.commit_message


async def test_a_typescript_change_runs_the_typecheck_with_the_bundle_mounted_read_only(
    tmp_path: Path,
) -> None:
    rig, preparer = await _node_rig(tmp_path, TYPED, "src/app.ts")
    a = await run(rig)
    assert a.status is S.COMPLETED, a.failure_code
    assert len(preparer.calls) == 2  # implementation and validation use the same bundle
    report = await latest_report(rig)
    assert report.decision is Decision.NOT_VALIDATED and report.unobtainable is None
    typecheck = [c for c in rig.commands if c[-3:] == ["npm", "run", "typecheck"]]
    assert len(typecheck) == 1
    assert "dst=/workspace/node_modules,readonly" in " ".join(typecheck[0])
    assert not any("--check" in c for c in _sandbox_commands(rig))  # never node on TypeScript


async def test_a_typescript_change_without_packages_to_run_it_is_never_delivered(
    tmp_path: Path,
) -> None:
    no_script = {**TYPED, "package.json": json.dumps({"name": "x", "scripts": {}}).encode()}
    rig, preparer = await _node_rig(tmp_path, no_script, "src/app.ts")
    a = await run(rig)
    assert a.status is not S.COMPLETED and rig.publisher.requests == []
    assert preparer.calls == [] and not any(c[0] == "npm" for c in _sandbox_commands(rig))
    report = await latest_report(rig)
    assert report.decision is Decision.BLOCKED
    assert any(c.reason_code == "check_script_unavailable" for c in report.checks)


def _typecheck_by_tree(rig: Rig, *, base: int) -> list[str]:
    """`npm run typecheck` fails (exit 2) on the tree with the agent's edit and answers `base`
    on the untouched base tree; returns which tree each run saw."""
    seen: list[str] = []
    runner = rig.deps.runtime._runner  # type: ignore[attr-defined]
    default = runner.on_run

    def respond(argv: list[str]) -> Any:
        if argv[-3:] != ["npm", "run", "typecheck"]:
            return default(argv)
        (mount,) = [a for a in argv if a.endswith(",dst=/workspace")]
        work = Path(mount.removeprefix("type=bind,src=").removesuffix(",dst=/workspace"))
        edited = (work / "src/app.ts").read_bytes() != TYPED["src/app.ts"]
        seen.append("after" if edited else "base")
        code = 2 if edited else base
        return ProcessResult(
            code, b"", b"src/app.ts(1,1): error TS1\n" if code else b"", False, False
        )

    runner.on_run = respond
    return seen


async def test_a_check_already_red_before_the_change_ends_blocked_without_a_repair(
    tmp_path: Path,
) -> None:
    rig, _ = await _node_rig(tmp_path, TYPED, "src/app.ts")
    seen = _typecheck_by_tree(rig, base=2)
    a = await run(rig)
    assert (a.status, a.failure_code) == (S.BLOCKED, "check_failed_before_change")
    assert a.repair_count == 0 and rig.agent.feedback == [None]  # never a repair cycle
    assert rig.publisher.requests == [] and seen == ["after", "base"]


async def test_a_check_green_before_the_change_is_failed_and_repaired(tmp_path: Path) -> None:
    rig, _ = await _node_rig(tmp_path, TYPED, "src/app.ts")
    seen = _typecheck_by_tree(rig, base=0)
    a = await run(rig)
    assert a.status is S.FAILED and rig.publisher.requests == []
    assert len(rig.agent.feedback) >= 2  # the FAILED report reached the repair loop
    assert seen[:2] == ["after", "base"]


_: Any = None


UNSUPPORTED = {
    "foreign-lockfile": ({"yarn.lock": b"# yarn\n"}, "dependency_node_unsupported"),
    "pnpm-lockfile": ({"pnpm-lock.yaml": b"lockfileVersion: 9\n"}, "dependency_node_unsupported"),
    "workspaces": (
        {"package.json": b'{"name": "m", "workspaces": ["a"], "scripts": {"start": "x"}}'},
        "dependency_node_unsupported",
    ),
    "engines": (
        {"package.json": b'{"name": "m", "engines": {"node": ">=26"}, "scripts": {"start": "x"}}'},
        "dependency_node_unsupported",
    ),
    "second-package-json": ({"sub/package.json": b"{}"}, "dependency_manifest_conflict"),
    "no-lockfile": ({"package-lock.json": None}, "dependency_manifest_invalid"),
}


@pytest.mark.parametrize("case", UNSUPPORTED.values(), ids=UNSUPPORTED.keys())
async def test_an_unsupported_node_project_is_blocked_even_without_a_check_script(
    tmp_path: Path, case: tuple[dict[str, bytes | None], str]
) -> None:
    """Detection runs for every Node attempt, not only when a typecheck, lint or build script
    exists: a shape the platform cannot run is BLOCKED with its reason, never silently delivered."""
    override, code = case
    merged = {**PLAIN, **override}
    files = {k: v for k, v in merged.items() if v is not None}
    rig, preparer = await _node_rig(tmp_path, files, "src/app.js")
    a = await run(rig)
    assert (a.status, a.failure_code) == (S.BLOCKED, code)
    assert preparer.calls == [] and rig.publisher.requests == []


async def test_a_lockfile_over_one_mib_blocks_with_a_clear_code_not_a_missing_lockfile(
    tmp_path: Path,
) -> None:
    """The lockfile is kept as metadata only, so npm ci could never see it: the run stops before
    any agent work with the size-cap code, not with `package_lock_missing`."""
    files = {k: v for k, v in PLAIN.items() if k != "package-lock.json"}
    big = (OpaqueEntry("package-lock.json", "100644", "a" * 40, "oversize"),)
    rig, preparer = await _node_rig(tmp_path, files, "src/app.js", opaque=big)
    a = await run(rig)
    assert (a.status, a.failure_code) == (S.BLOCKED, "dependency_limit_exceeded")
    assert preparer.calls == [] and rig.publisher.requests == []
