"""Symlinks, submodules and oversize blobs are metadata-only baseline entries: a run on such a
repository proceeds, and a plan or changeset that touches one of them is refused early."""

from pathlib import Path
from typing import Any

import pytest

from ai_code_change_agent.agents.coding.schemas import ImplementationPlan
from ai_code_change_agent.application.git_providers.baseline import (
    OPAQUE_PATH_TOUCHED,
    OpaqueEntry,
)
from ai_code_change_agent.domain.changes.models import ApprovalDecision, ApprovalGate
from ai_code_change_agent.domain.changes.states import AttemptStatus as S
from tests.support.workflow import GOOD, StubReader, make_rig

OPAQUE = (
    OpaqueEntry("link", "120000", "a" * 40, "symlink"),
    OpaqueEntry("vendor/lib", "160000", "b" * 40, "submodule"),
    OpaqueEntry("data/big.bin", "100644", "c" * 40, "oversize"),
)


def _plan(path: str) -> ImplementationPlan:
    return ImplementationPlan.model_validate(
        {
            "summary": "Return Goodbye",
            "acceptance_criteria": ["greet returns Goodbye"],
            "changes": [{"path": path, "operation": "modify", "purpose": "new greeting"}],
            "tests": [],
        }
    )


async def _run(
    tmp_path: Path, *, plan_path: str, edits: dict[str, bytes], tests: tuple[str, ...] = ()
) -> Any:
    rig = await make_rig(tmp_path, max_repairs=0, reader=StubReader(opaque=OPAQUE))
    rig.agent.plan_result = _plan(plan_path).model_copy(update={"tests": list(tests)})
    rig.agent.edits = [edits]
    await rig.runner.start(rig.attempt_id)
    att = await rig.deps.changes.get_attempt(rig.attempt_id)
    assert att.plan_sha256 is not None
    await rig.deps.changes.decide(
        att.id, ApprovalGate.PLAN, att.plan_sha256, ApprovalDecision.APPROVED, "cli:op"
    )
    await rig.runner.resume(rig.attempt_id)
    return rig, await rig.deps.changes.get_attempt(rig.attempt_id)


async def test_a_repository_with_opaque_entries_is_worked_on_and_reaches_final_approval(
    tmp_path: Path,
) -> None:
    rig, att = await _run(tmp_path, plan_path="app/greeting.py", edits={"app/greeting.py": GOOD})
    assert att.status is S.AWAITING_FINAL_APPROVAL and att.failure_code is None
    assert all(
        not (s.work / "link").exists() for s in rig.sandboxes.started
    )  # never in the sandbox


async def test_a_plan_test_path_under_an_opaque_entry_fails_before_any_agent_work(
    tmp_path: Path,
) -> None:
    _, att = await _run(
        tmp_path, plan_path="app/greeting.py", edits={"app/greeting.py": GOOD}, tests=("link/t.py",)
    )
    assert (att.status, att.failure_code) == (S.FAILED, OPAQUE_PATH_TOUCHED)


@pytest.mark.parametrize(
    "path", ["link", "link/x.py", "vendor/lib/x.py", "vendor/lib", "data/big.bin", "data"]
)
async def test_a_plan_touching_an_opaque_path_fails_before_any_agent_work(
    tmp_path: Path, path: str
) -> None:
    rig, att = await _run(tmp_path, plan_path=path, edits={"app/greeting.py": GOOD})
    assert (att.status, att.failure_code) == (S.FAILED, OPAQUE_PATH_TOUCHED)
    assert [s.writable for s in rig.sandboxes.started] == [False]  # no implementation run
    ((_, text),) = rig.reporter.reports
    assert OPAQUE_PATH_TOUCHED in text and "symlink, a submodule" in text
