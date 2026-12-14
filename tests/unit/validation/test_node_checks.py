"""The Node validation toolchain through the real engine and workspace runtime (scripted docker):
JavaScript is parsed by `node --check` one file at a time, TypeScript only by the repository's own
typecheck script, tests are NOT RUN (never a pass), and the outcomes stay distinct."""

import json
import uuid
from dataclasses import replace
from pathlib import Path
from typing import Any

import pytest

from ai_code_change_agent.agents.coding.schemas import ImplementationPlan
from ai_code_change_agent.application.jira.task_options import NO_OPTIONS, TaskOptions
from ai_code_change_agent.application.workspaces.models import ChangeOp, FileChange
from ai_code_change_agent.domain.dependencies.policy import TESTS_NOT_SUPPORTED
from ai_code_change_agent.domain.repositories.command_policy import CommandPolicy
from ai_code_change_agent.domain.repositories.templates import node_profile
from ai_code_change_agent.execution.docker.node_toolchain import NODE_CONTAINER
from ai_code_change_agent.execution.docker.process import ProcessResult
from ai_code_change_agent.execution.docker.runtime import DockerWorkspaceRuntime
from ai_code_change_agent.validation.eligibility import delivery_refusals
from ai_code_change_agent.validation.engine import ValidationEngine, ValidationInput
from ai_code_change_agent.validation.node_checks import NODE_CHECKS
from ai_code_change_agent.validation.schemas import (
    CheckKind,
    CheckRecord,
    CheckStatus,
    Decision,
    ValidationReport,
)
from tests.support.changes import ADD_TESTS
from tests.unit.execution.fakes import IMAGE, NOW, FakeRunner, ListBaseline

SCRIPTS = {"scripts": {"typecheck": "tsc --noEmit", "lint": "eslint .", "build": "vite build"}}
FILES = {
    "package.json": json.dumps(SCRIPTS).encode(),
    "package-lock.json": b"{}",
    "src/a.js": b"module.exports = 1;\n",
    "src/b.ts": b"export const b: number = 1;\n",
    "README.md": b"# app\n",
}
JS = FileChange("src/a.js", ChangeOp.MODIFY, b"module.exports = 2;\n")
MJS = FileChange("src/c.mjs", ChangeOp.CREATE, b"export const c = 1;\n")
TS = FileChange("src/b.ts", ChangeOp.MODIFY, b"export const b: number = 2;\n")
DOC = FileChange("README.md", ChangeOp.MODIFY, b"# app 2\n")


def _plan(changes: tuple[FileChange, ...]) -> ImplementationPlan:
    return ImplementationPlan.model_validate(
        {
            "summary": "s",
            "acceptance_criteria": ["a"],
            "changes": [{"path": c.path, "operation": c.op.value, "purpose": "p"} for c in changes],
            "tests": [],
        }
    )


def _input(
    changes: tuple[FileChange, ...],
    files: dict[str, bytes] | None = None,
    options: TaskOptions = NO_OPTIONS,
    dependency_dir: str | None = None,
) -> ValidationInput:
    async def baseline() -> ListBaseline:
        return ListBaseline(dict(files or FILES))

    return ValidationInput(
        uuid.uuid4(), uuid.uuid4(), uuid.uuid4(), uuid.uuid4(), "c" * 40, node_profile(),
        _plan(changes), changes, baseline,
        dependency_dir=dependency_dir,
        task_options=options,
        unobtainable=TESTS_NOT_SUPPORTED if options.add_tests else None,
    )  # fmt: skip


def _runtime(tmp_path: Path, runner: FakeRunner) -> DockerWorkspaceRuntime:
    return DockerWorkspaceRuntime(
        root=tmp_path / "ws",
        images={"node": IMAGE},
        policy=CommandPolicy(),
        runner=runner,
        clock=lambda: NOW,
        uid=1000,
        gid=1000,
        containers={"node": NODE_CONTAINER},
        dependency_root=tmp_path / "deps",
    )


async def _validate(
    tmp_path: Path,
    changes: tuple[FileChange, ...],
    runner: FakeRunner | None = None,
    *,
    bundle: bool = True,
    **kw: Any,
) -> tuple[ValidationReport, ValidationInput, FakeRunner]:
    fake = runner or FakeRunner()
    mount = tmp_path / "deps" / "bundle"
    mount.mkdir(parents=True)
    d = _input(changes, dependency_dir=str(mount) if bundle else None, **kw)
    engine = ValidationEngine(_runtime(tmp_path, fake), toolchains={"node": NODE_CHECKS})
    return await engine.validate(d), d, fake


def _syntax(report: ValidationReport) -> CheckRecord:
    return next(c for c in report.checks if c.kind is CheckKind.SYNTAX)


def _commands(fake: FakeRunner) -> list[list[str]]:
    """The command (after the image) of every sandbox container the run started."""
    out = []
    for cli in fake.runs():
        tail = cli[cli.index(IMAGE) + 1 :]
        out.append(tail)
    return out


def _answer(
    fake: FakeRunner,
    code: int,
    stderr: bytes = b"",
    only: str | None = None,
    base: int | None = None,
) -> None:
    """Every matching command answers `code`; with `base`, every `npm run` after the first (the
    run of the same script on the untouched base tree, T9) answers `base` instead."""
    scripts = 0

    def respond(argv: list[str]) -> ProcessResult:
        nonlocal scripts
        if base is not None and "npm" in argv:
            scripts += 1
            if scripts > 1:
                return ProcessResult(base, b"", stderr if base else b"ok", False, False)
        if only is None or only in argv:
            return ProcessResult(code, b"", stderr, False, False)
        return ProcessResult(0, b"ok", b"", False, False)

    fake.on_run = respond


async def test_javascript_files_are_parsed_one_node_check_each(tmp_path: Path) -> None:
    report, _, fake = await _validate(tmp_path, (JS, MJS, DOC))
    assert _commands(fake) == [["node", "--check", "src/a.js"], ["node", "--check", "src/c.mjs"]]
    assert _syntax(report).status is CheckStatus.PASSED
    assert "2 JavaScript file(s) parsed" in (_syntax(report).detail or "")
    assert report.decision is Decision.NOT_VALIDATED and not report.passed
    assert report.tests_not_run and report.commands == []


async def test_a_javascript_file_that_does_not_parse_fails_with_the_node_message(
    tmp_path: Path,
) -> None:
    runner = FakeRunner()
    _answer(runner, 1, b"src/a.js:1\nSyntaxError: Unexpected token '='\n")
    report, _, _ = await _validate(tmp_path, (JS,), runner)
    syntax = _syntax(report)
    assert syntax.status is CheckStatus.FAILED and syntax.reason_code == "syntax_error"
    assert "SyntaxError" in (syntax.detail or "") and report.decision is Decision.FAILED


async def test_a_check_that_cannot_run_is_blocked_not_passed(tmp_path: Path) -> None:
    runner = FakeRunner()
    _answer(runner, 125, b"docker: error")
    report, _, _ = await _validate(tmp_path, (JS,), runner)
    assert _syntax(report).status is CheckStatus.BLOCKED
    assert report.decision is Decision.BLOCKED


async def test_typescript_is_never_given_to_node_but_to_the_typecheck_script(
    tmp_path: Path,
) -> None:
    report, _, fake = await _validate(tmp_path, (TS,))
    assert _commands(fake) == [["npm", "run", "typecheck"]]
    assert all("--check" not in c for c in _commands(fake))
    assert _syntax(report).status is CheckStatus.PASSED
    assert "typecheck: passed" in (_syntax(report).detail or "")
    mounts = [a for a in fake.runs()[0] if a.endswith(",dst=/workspace/node_modules,readonly")]
    assert len(mounts) == 1  # the read-only dependency bundle is mounted


async def test_a_mixed_change_runs_each_stage_and_names_both(tmp_path: Path) -> None:
    report, _, fake = await _validate(tmp_path, (JS, TS))
    assert _commands(fake) == [["node", "--check", "src/a.js"], ["npm", "run", "typecheck"]]
    detail = _syntax(report).detail or ""
    assert "node --check" in detail and "typecheck: passed" in detail


async def test_type_errors_fail_with_their_own_reason(tmp_path: Path) -> None:
    runner = FakeRunner()
    _answer(runner, 2, b"src/b.ts(1,7): error TS2322: Type 'string' is not assignable\n", base=0)
    report, _, _ = await _validate(tmp_path, (TS,), runner)
    syntax = _syntax(report)
    assert syntax.status is CheckStatus.FAILED and syntax.reason_code == "typecheck_failed"
    assert "TS2322" in (syntax.detail or "")


async def test_a_missing_tool_is_blocked_not_a_type_error(tmp_path: Path) -> None:
    runner = FakeRunner()
    _answer(runner, 127, b"sh: 1: tsc: not found\n")
    report, _, _ = await _validate(tmp_path, (TS,), runner)
    syntax = _syntax(report)
    assert syntax.status is CheckStatus.BLOCKED and syntax.reason_code == "command_not_found"


async def test_typescript_without_a_typecheck_script_falls_back_to_lint_as_weaker_proof(
    tmp_path: Path,
) -> None:
    files = {**FILES, "package.json": json.dumps({"scripts": {"lint": "eslint ."}}).encode()}
    report, _, fake = await _validate(tmp_path, (TS,), files=files)
    syntax = _syntax(report)
    assert _commands(fake) == [["npm", "run", "lint"]]  # never node --check on TypeScript
    assert syntax.status is CheckStatus.PASSED
    assert "npm run lint: passed" in (syntax.detail or "")
    assert "weaker proof, not a type check" in (syntax.detail or "")
    assert "typecheck" not in (syntax.detail or "")  # a lint pass is never called a typecheck
    assert report.decision is Decision.NOT_VALIDATED and not report.passed


async def test_typescript_without_any_check_script_is_blocked_never_passed(
    tmp_path: Path,
) -> None:
    files = {**FILES, "package.json": json.dumps({"scripts": {"start": "node ."}}).encode()}
    report, _, fake = await _validate(tmp_path, (TS,), files=files)
    syntax = _syntax(report)
    assert syntax.status is CheckStatus.BLOCKED and syntax.reason_code == "check_script_unavailable"
    assert fake.runs() == [] and report.decision is Decision.BLOCKED


async def test_typescript_without_a_dependency_bundle_is_blocked(tmp_path: Path) -> None:
    report, _, fake = await _validate(tmp_path, (TS,), bundle=False)
    assert _syntax(report).reason_code == "check_script_unavailable" and fake.runs() == []
    assert report.decision is Decision.BLOCKED


async def test_a_change_that_edits_the_typecheck_script_is_refused(tmp_path: Path) -> None:
    weakened = json.dumps({"scripts": {"typecheck": "echo ok"}}).encode()
    package = FileChange("package.json", ChangeOp.MODIFY, weakened)
    report, _, fake = await _validate(tmp_path, (TS, package))
    syntax = _syntax(report)
    assert syntax.status is CheckStatus.FAILED and syntax.reason_code == "node_script_changed"
    assert fake.runs() == [] and report.decision is Decision.FAILED


async def test_a_path_outside_the_command_policy_is_blocked_not_skipped(tmp_path: Path) -> None:
    odd = FileChange("pages/my page.js", ChangeOp.CREATE, b"module.exports = 1;\n")
    report, _, fake = await _validate(tmp_path, (odd,))
    assert _syntax(report).status is CheckStatus.BLOCKED and fake.runs() == []


@pytest.mark.parametrize(
    "path", ["pages/[id].js", "app/(auth)/page.js", "pages/[...slug].js", "src/@types/x.js"]
)
async def test_a_framework_route_path_is_checked_not_blocked(tmp_path: Path, path: str) -> None:
    route = FileChange(path, ChangeOp.CREATE, b"module.exports = 1;\n")
    report, _, fake = await _validate(tmp_path, (route,))
    assert _syntax(report).status is CheckStatus.PASSED, path
    assert [path] == [c[-1] for c in fake.runs() if "--check" in c], path


async def test_only_created_and_modified_files_are_checked(tmp_path: Path) -> None:
    report, _, fake = await _validate(
        tmp_path,
        (FileChange("notes.txt", ChangeOp.DELETE, None), DOC),
        files={**FILES, "notes.txt": b"x"},
    )
    assert fake.runs() == [] and _syntax(report).status is CheckStatus.PASSED
    assert report.decision is Decision.NOT_VALIDATED, report.reasons


async def test_add_tests_on_node_is_not_run_and_never_a_pass_or_a_block(tmp_path: Path) -> None:
    report, d, fake = await _validate(tmp_path, (JS,), options=ADD_TESTS)
    assert report.decision is Decision.NOT_VALIDATED and report.tests_not_run
    assert report.unobtainable == TESTS_NOT_SUPPORTED and report.task_options == ["add_tests"]
    assert not any(c.reason_code == "profile_defines_no_test_command" for c in report.checks)
    assert report.commands == [] and not report.passed
    for kind in (CheckKind.REQUIRED_TESTS, CheckKind.COMMANDS, CheckKind.SOURCE_COVERAGE):
        check = next(c for c in report.checks if c.kind is kind)
        assert check.status is CheckStatus.SKIPPED
        assert check.reason_code == "test_dependencies_unobtainable" or check.reason_code
    assert _commands(fake) == [["node", "--check", "src/a.js"]]
    # eligible for delivery only through the explicit no-tests branch, bound to the attempt
    refusals = delivery_refusals(
        report,
        attempt_id=d.attempt_id,
        changes=d.changes,
        base_commit_sha=d.base_commit_sha,
        task_options=ADD_TESTS,
    )
    assert refusals == []


async def test_by_default_node_runs_no_test_and_records_tests_not_requested(
    tmp_path: Path,
) -> None:
    """T9 part C: without "Add tests" (the default) the Node result carries tests_not_requested
    (SKIPPED, never a pass), runs nothing but the syntax check and adds no file of its own."""
    report, d, fake = await _validate(tmp_path, (JS,))
    assert d.task_options == NO_OPTIONS and report.task_options == []
    assert report.decision is Decision.NOT_VALIDATED and report.tests_not_run
    assert not report.passed and report.commands == [] and report.unobtainable is None
    for kind in (CheckKind.REQUIRED_TESTS, CheckKind.COMMANDS, CheckKind.SOURCE_COVERAGE):
        check = next(c for c in report.checks if c.kind is kind)
        assert (check.status, check.reason_code) == (CheckStatus.SKIPPED, "tests_not_requested")
    assert [f.path for f in report.changed_files] == ["src/a.js"]  # no test file appears
    assert _commands(fake) == [["node", "--check", "src/a.js"]]


async def test_the_node_toolchain_refuses_to_run_tests_if_the_engine_ever_asks() -> None:
    from ai_code_change_agent.validation.adapter import ChecksBlocked

    with pytest.raises(ChecksBlocked) as raised:
        await NODE_CHECKS.before_change(None)  # type: ignore[arg-type]
    assert raised.value.reason_code == "toolchain_runs_no_tests"
    record = await NODE_CHECKS.coverage((JS,), None)
    assert record.status is CheckStatus.BLOCKED and record.kind is CheckKind.SOURCE_COVERAGE


_ = replace
