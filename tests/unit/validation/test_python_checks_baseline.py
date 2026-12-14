"""Lazy baseline attribution of a failing Python test or profile command: a command that passes
after the change is PASSED with one run and never runs on the base; one that fails is run once more
on the untouched base tree (the work tree reset to the baseline, same image and sandbox): red there
too is BLOCKED `check_failed_before_change` (the repository, not the change, is red; never
repaired), green there stays FAILED, and a base run without a verdict, or a base tree that cannot
be confirmed, is BLOCKED `check_baseline_unavailable`. Exit codes only."""

import json
from pathlib import Path

import pytest

from ai_code_change_agent.application.workspaces.errors import WorkspaceError
from ai_code_change_agent.application.workspaces.models import FileChange
from ai_code_change_agent.execution.docker.process import ProcessResult
from ai_code_change_agent.execution.docker.runtime import DockerWorkspaceRuntime
from ai_code_change_agent.validation.engine import ValidationEngine
from ai_code_change_agent.validation.schemas import CheckStatus, Decision
from tests.support.result_frames import honest_response, launcher_module, payload
from tests.unit.execution.fakes import FakeRunner, make_runtime
from tests.unit.validation.test_engine_evidence import APP, NEW, data, test_record

MOUNT = ("type=bind,src=", ",dst=/workspace")
RED = ProcessResult(1, b"1 failed in 0.01s\n", b"", False, False)


class Trees:
    """Answers every test run by the tree it runs on: the change applied (`after`: green, or the
    failing frame of a captured run) or the untouched base (`base`, a whole ProcessResult)."""

    def __init__(self, base: ProcessResult, after_green: bool = False) -> None:
        self.base, self.after_green = base, after_green
        self.seen: list[str] = []
        self.runner = FakeRunner()
        self.runner.on_run = self.respond

    def respond(self, argv: list[str]) -> ProcessResult:
        mounts = [a for a in argv if a.startswith(MOUNT[0]) and a.endswith(MOUNT[1])]
        if not mounts:
            return self.runner.honest(argv)
        work = Path(mounts[0][len(MOUNT[0]) : -len(MOUNT[1])])
        applied = (work / APP.path).read_bytes() == APP.content
        self.seen.append("after" if applied else "base")
        if not applied:
            return self.base
        stdin = self.runner.stdins[-1]
        if self.after_green:
            return ProcessResult(0, honest_response(stdin), b"", False, False)
        nonce = json.loads((stdin or b"{}").split(b"\n")[0])["nonce"]
        body = launcher_module().encode_frame(
            nonce, payload(exit_code=1, exitstatus=1, outcomes={"passed": 0, "failed": 1})
        )
        return ProcessResult(1, b"F\n1 failed in 0.01s\n" + body, b"", False, False)


async def _validate(
    tmp_path: Path, trees: Trees, changes: tuple[FileChange, ...] = (APP, NEW)
) -> tuple[Decision, str | None]:
    runtime, _ = make_runtime(tmp_path, trees.runner)
    report = await ValidationEngine(runtime).validate(data(changes))
    return report.decision, test_record(report).reason_code


async def test_a_red_base_is_blocked_before_change_and_never_repaired(tmp_path: Path) -> None:
    trees = Trees(RED)
    runtime, _ = make_runtime(tmp_path, trees.runner)
    report = await ValidationEngine(runtime).validate(data((APP, NEW)))
    rec = test_record(report)
    assert report.decision is Decision.BLOCKED
    assert (rec.outcome, rec.reason_code, rec.repair_eligible) == (
        CheckStatus.BLOCKED,
        "check_failed_before_change",
        False,
    )
    assert "already failing before the change" in rec.output_tail
    assert trees.seen == ["after", "base"]  # one base run, after the failing one


async def test_a_green_base_keeps_the_failure_repairable(tmp_path: Path) -> None:
    trees = Trees(ProcessResult(0, b"1 passed\n", b"", False, False))
    runtime, _ = make_runtime(tmp_path, trees.runner)
    report = await ValidationEngine(runtime).validate(data((APP, NEW)))
    rec = test_record(report)
    assert report.decision is Decision.FAILED
    assert (rec.outcome, rec.reason_code, rec.repair_eligible) == (
        CheckStatus.FAILED,
        "tests_failed",
        True,
    )
    assert trees.seen == ["after", "base"]


async def test_a_green_run_after_the_change_never_runs_the_base(tmp_path: Path) -> None:
    trees = Trees(RED, after_green=True)
    decision, code = await _validate(tmp_path, trees)
    assert (decision, code) == (Decision.PASSED, None)
    assert trees.seen == ["after"]  # lazy: no base run for a pass, even on a red base


@pytest.mark.parametrize(
    "base",
    [
        ProcessResult(None, b"", b"", False, True),  # timed out
        ProcessResult(125, b"", b"docker: error", False, False),
    ],
    ids=["timeout", "sandbox-error"],
)
async def test_a_base_run_without_a_verdict_is_blocked_never_passed_or_failed(
    tmp_path: Path, base: ProcessResult
) -> None:
    decision, code = await _validate(tmp_path, Trees(base))
    assert decision is Decision.BLOCKED and code == "check_baseline_unavailable"


async def test_a_base_tree_that_cannot_be_restored_is_blocked_and_not_run(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    async def broken(self: DockerWorkspaceRuntime, handle: object) -> None:
        raise WorkspaceError("workspace_state_invalid")

    monkeypatch.setattr(DockerWorkspaceRuntime, "reset_work", broken)
    trees = Trees(ProcessResult(0, b"1 passed\n", b"", False, False))
    decision, code = await _validate(tmp_path, trees)
    assert decision is Decision.BLOCKED and code == "check_baseline_unavailable"
    assert trees.seen == ["after"]  # the base tree was never confirmed, so nothing ran there
