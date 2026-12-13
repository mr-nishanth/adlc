"""T9: lazy baseline attribution of a failing repository script (typecheck, lint, build). A script
that passes after the change is PASSED with one run; one that fails is run once more on the
untouched base tree (the same workspace reset to the baseline, the same image, bundle and
sandbox): red there too is BLOCKED `check_failed_before_change` (the repository, not the change,
is red; never repaired), green there is FAILED as before, and a base run that cannot reach a
verdict is BLOCKED `check_baseline_unavailable`. Exit codes only: no output is parsed for it."""

import json
from pathlib import Path

import pytest

from ai_code_change_agent.application.jira.comment_lines import BLOCKED_HINTS, blocked_notice
from ai_code_change_agent.application.workspaces.errors import WorkspaceError
from ai_code_change_agent.application.workspaces.models import ChangeOp, FileChange
from ai_code_change_agent.execution.docker.process import ProcessResult
from ai_code_change_agent.execution.docker.runtime import DockerWorkspaceRuntime
from ai_code_change_agent.validation.schemas import CheckStatus, Decision
from tests.unit.execution.fakes import FakeRunner
from tests.unit.validation.test_node_checks import JS, TS, _commands, _syntax, _validate
from tests.unit.validation.test_node_checks_scripts import (
    ESBUILD_MISSING,
    JS_WITH_JSX,
    JSX,
    JSX_ERROR,
    _files,
    _lock,
)

MOUNT = ("type=bind,src=", ",dst=/workspace")
LINT_ERROR = b"src/view.jsx 3:1 error no-undef\n"


def _work(argv: list[str]) -> Path:
    """The host directory mounted as /workspace for this sandbox command."""
    (arg,) = [a for a in argv if a.startswith(MOUNT[0]) and a.endswith(MOUNT[1])]
    return Path(arg[len(MOUNT[0]) : -len(MOUNT[1])])


class Trees:
    """Answers every `npm run` by the tree it runs on: the change applied (`after`) or the
    untouched base (`base`, an exit code or a whole ProcessResult); records which tree each
    run saw. Everything else (node --check) passes unless `check` says otherwise."""

    def __init__(
        self,
        change: FileChange,
        after: int,
        base: int | ProcessResult,
        stderr: bytes = LINT_ERROR,
        check: ProcessResult | None = None,
    ) -> None:
        self.change, self.after, self.base, self.stderr, self.check = (
            change,
            after,
            base,
            stderr,
            check,
        )
        self.seen: list[str] = []
        self.runner = FakeRunner()
        self.runner.on_run = self.respond

    def respond(self, argv: list[str]) -> ProcessResult:
        if "npm" not in argv:
            return self.check or ProcessResult(0, b"ok", b"", False, False)
        target = _work(argv) / self.change.path
        applied = target.is_file() and target.read_bytes() == self.change.content
        self.seen.append("after" if applied else "base")
        answer = self.after if applied else self.base
        if isinstance(answer, ProcessResult):
            return answer
        return ProcessResult(answer, b"", self.stderr if answer else b"", False, False)


@pytest.mark.parametrize(
    ("change", "scripts", "name"),
    [
        (JSX, {"lint": "eslint ."}, "lint"),
        (JSX, {"build": "vite build"}, "build"),
        (TS, {"typecheck": "tsc"}, "typecheck"),
    ],
    ids=["lint", "build", "typecheck"],
)
async def test_a_script_already_red_on_the_base_is_blocked_not_failed(
    tmp_path: Path, change: FileChange, scripts: dict[str, str], name: str
) -> None:
    trees = Trees(change, after=1, base=1)
    report, _, fake = await _validate(tmp_path, (change,), trees.runner, files=_files(scripts))
    syntax = _syntax(report)
    assert syntax.status is CheckStatus.BLOCKED
    assert syntax.reason_code == "check_failed_before_change"
    assert f"npm run {name}" in (syntax.detail or "")
    assert "already failing before the change" in (syntax.detail or "")
    assert report.decision is Decision.BLOCKED and not report.passed
    assert trees.seen == ["after", "base"]  # once each: the base run saw the untouched tree
    assert _commands(fake) == [["npm", "run", name], ["npm", "run", name]]


@pytest.mark.parametrize(
    ("change", "scripts", "reason"),
    [
        (JSX, {"lint": "eslint ."}, "check_script_failed"),
        (TS, {"typecheck": "tsc"}, "typecheck_failed"),
    ],
    ids=["lint", "typecheck"],
)
async def test_a_script_green_on_the_base_and_red_after_is_failed_as_before(
    tmp_path: Path, change: FileChange, scripts: dict[str, str], reason: str
) -> None:
    trees = Trees(change, after=2, base=0)
    report, _, _ = await _validate(tmp_path, (change,), trees.runner, files=_files(scripts))
    syntax = _syntax(report)
    assert syntax.status is CheckStatus.FAILED and syntax.reason_code == reason
    assert "no-undef" in (syntax.detail or "")  # the after-change output, for the repair
    assert report.decision is Decision.FAILED
    assert trees.seen == ["after", "base"]


async def test_a_green_script_never_runs_on_the_base(tmp_path: Path) -> None:
    trees = Trees(JSX, after=0, base=1)  # the change fixed a red repository: PASSED
    report, _, _ = await _validate(tmp_path, (JSX,), trees.runner, files=_files({"lint": "x"}))
    assert _syntax(report).status is CheckStatus.PASSED
    assert trees.seen == ["after"]


@pytest.mark.parametrize(
    "base",
    [
        ProcessResult(None, b"", b"", False, True),  # the base run timed out
        ProcessResult(125, b"", b"docker: error", False, False),  # the container did not start
        ProcessResult(127, b"", b"sh: 1: eslint: not found\n", False, False),
    ],
    ids=["timeout", "docker", "tool-missing"],
)
async def test_a_base_run_without_a_verdict_is_blocked_never_passed_or_failed(
    tmp_path: Path, base: ProcessResult
) -> None:
    trees = Trees(JSX, after=1, base=base)
    report, _, _ = await _validate(tmp_path, (JSX,), trees.runner, files=_files({"lint": "x"}))
    syntax = _syntax(report)
    assert syntax.status is CheckStatus.BLOCKED
    assert syntax.reason_code == "check_baseline_unavailable"
    assert "npm run lint" in (syntax.detail or "") and report.decision is Decision.BLOCKED


async def test_a_base_tree_that_cannot_be_restored_is_blocked(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    async def broken(self: DockerWorkspaceRuntime, handle: object) -> None:
        raise WorkspaceError("workspace_state_invalid")

    monkeypatch.setattr(DockerWorkspaceRuntime, "reset_work", broken)
    trees = Trees(JSX, after=1, base=0)
    report, _, _ = await _validate(tmp_path, (JSX,), trees.runner, files=_files({"lint": "x"}))
    syntax = _syntax(report)
    assert (syntax.status, syntax.reason_code) == (
        CheckStatus.BLOCKED,
        "check_baseline_unavailable",
    )
    assert trees.seen == ["after"]


async def test_a_reset_that_leaves_the_tree_different_from_the_base_is_blocked_not_run(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    async def partial(self: DockerWorkspaceRuntime, handle: object) -> None:
        return None  # the after-change tree is left as it was (files of the change remain)

    monkeypatch.setattr(DockerWorkspaceRuntime, "reset_work", partial)
    trees = Trees(JSX, after=1, base=1)
    report, _, _ = await _validate(tmp_path, (JSX,), trees.runner, files=_files({"lint": "x"}))
    syntax = _syntax(report)
    assert (syntax.status, syntax.reason_code) == (
        CheckStatus.BLOCKED,
        "check_baseline_unavailable",
    )
    assert "restored" in (syntax.detail or "")
    assert trees.seen == ["after"]  # never run on a tree that is not the base
    assert report.decision is Decision.BLOCKED


async def test_an_os_error_while_restoring_the_base_is_blocked(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    async def broken(self: DockerWorkspaceRuntime, handle: object) -> None:
        raise PermissionError("denied")

    monkeypatch.setattr(DockerWorkspaceRuntime, "reset_work", broken)
    trees = Trees(JSX, after=1, base=0)
    report, _, _ = await _validate(tmp_path, (JSX,), trees.runner, files=_files({"lint": "x"}))
    syntax = _syntax(report)
    assert (syntax.status, syntax.reason_code) == (
        CheckStatus.BLOCKED,
        "check_baseline_unavailable",
    )
    assert trees.seen == ["after"]


async def test_an_after_change_timeout_is_not_a_baseline_case(tmp_path: Path) -> None:
    trees = Trees(JSX, after=0, base=1)
    trees.after = ProcessResult(None, b"", b"", False, True)  # type: ignore[assignment]
    report, _, _ = await _validate(tmp_path, (JSX,), trees.runner, files=_files({"lint": "x"}))
    syntax = _syntax(report)
    assert (syntax.status, syntax.reason_code) == (CheckStatus.BLOCKED, "command_timeout")
    assert trees.seen == ["after"]


async def test_an_edited_judge_stays_failed_and_no_base_run_launders_it(tmp_path: Path) -> None:
    weakened = FileChange(
        "package.json", ChangeOp.MODIFY, json.dumps({"scripts": {"lint": "true"}}).encode()
    )
    trees = Trees(JSX, after=1, base=1)
    report, _, fake = await _validate(
        tmp_path, (JSX, weakened), trees.runner, files=_files({"lint": "eslint ."})
    )
    assert _syntax(report).reason_code == "node_script_changed" and fake.runs() == []


async def test_the_install_script_rule_keeps_priority_over_the_base_run(tmp_path: Path) -> None:
    trees = Trees(TS, after=1, base=1, stderr=ESBUILD_MISSING)
    files = _files({"typecheck": "tsc"}, _lock("esbuild"))
    report, _, _ = await _validate(tmp_path, (TS,), trees.runner, files=files)
    assert _syntax(report).reason_code == "dependency_install_scripts_unsupported"
    assert trees.seen == ["after"]


async def test_mixed_javascript_and_typescript_attribute_the_script_stage_only(
    tmp_path: Path,
) -> None:
    trees = Trees(TS, after=2, base=2)
    report, _, fake = await _validate(
        tmp_path, (JS, TS), trees.runner, files=_files({"typecheck": "tsc"})
    )
    assert _syntax(report).reason_code == "check_failed_before_change"
    assert _commands(fake)[0] == ["node", "--check", "src/a.js"]  # parsed once, not re-run
    assert trees.seen == ["after", "base"]


async def test_jsx_in_js_stage_is_attributed_on_its_own_script(tmp_path: Path) -> None:
    """The typecheck stage (TypeScript) passes; the lint stage (JSX inside .js) fails after the
    change and passes on the base: FAILED for that stage, with one base run of lint only."""
    trees = Trees(JS_WITH_JSX, after=1, base=0)
    trees.check = ProcessResult(1, b"", JSX_ERROR, False, False)
    files = _files({"typecheck": "tsc", "lint": "eslint ."})

    def respond(argv: list[str]) -> ProcessResult:
        if argv[-3:] == ["npm", "run", "typecheck"]:
            return ProcessResult(0, b"ok", b"", False, False)
        return Trees.respond(trees, argv)

    trees.runner.on_run = respond
    report, _, fake = await _validate(tmp_path, (JS_WITH_JSX, TS), trees.runner, files=files)
    syntax = _syntax(report)
    assert (syntax.status, syntax.reason_code) == (CheckStatus.FAILED, "check_script_failed")
    assert [c for c in _commands(fake) if c[0] == "npm"] == [
        ["npm", "run", "typecheck"],
        ["npm", "run", "lint"],
        ["npm", "run", "lint"],
    ]
    assert trees.seen == ["after", "base"]


def test_the_jira_hint_says_the_check_was_already_failing() -> None:
    assert "already failing before the change" in BLOCKED_HINTS["check_failed_before_change"]
    assert "check_failed_before_change" in blocked_notice("check_failed_before_change")
    assert "operator" not in BLOCKED_HINTS["check_failed_before_change"]
    assert "before the change" in BLOCKED_HINTS["check_baseline_unavailable"]
