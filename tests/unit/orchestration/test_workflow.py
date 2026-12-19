"""The parent LangGraph workflow end to end on test doubles: two automatic policy gates,
independent validation, bounded repair, delivery and reporting."""

import uuid
from typing import Any

import pytest
from langgraph.checkpoint.memory import MemorySaver

from adlc.domain.changes.states import AttemptStatus
from adlc.domain.repositories.profile import RepositoryProfile
from adlc.orchestration.langgraph.graph import build_graph
from adlc.orchestration.langgraph.ports import GateState, StepResult
from adlc.orchestration.langgraph.runner import WorkflowRunner
from adlc.orchestration.steps import CodeChangeSteps, dependency_preparation
from tests.support.changes import python_profile
from tests.support.workflow import make_rig

S = AttemptStatus
PY = frozenset({"python"})


async def status(rig: Any) -> AttemptStatus:
    return AttemptStatus((await rig.deps.changes.get_attempt(rig.attempt_id)).status)


async def test_story_to_draft_pull_request_with_two_automatic_gates(tmp_path: Any) -> None:
    rig = await make_rig(tmp_path)
    await rig.runner.start(rig.attempt_id)
    assert await status(rig) is S.COMPLETED
    att = await rig.deps.changes.get_attempt(rig.attempt_id)
    assert att.manifest_sha256
    (request,) = rig.publisher.requests
    assert [(c.path, c.op.value) for c in request.changes] == [("app/greeting.py", "modify")]
    assert request.base_commit_sha == "c" * 40 and request.pull_request is not None
    assert request.pull_request.draft and request.branch.startswith("aica/shop-1-a1-")
    assert rig.reporter.reports and "pull/7" in rig.reporter.reports[0][1]
    assert [s.writable for s in rig.sandboxes.started] == [False, True]
    assert rig.sandboxes.stopped == 2
    runs = [c for c in rig.commands if len(c) > 1 and c[1] == "run"]
    assert {c[-1] for c in runs} >= {"-q", "app"}  # test and lint ran in a fresh workspace


async def test_a_validation_failure_is_repaired_once_with_feedback(tmp_path: Any) -> None:
    rig = await make_rig(tmp_path)
    rig.agent.edits = [
        {"app/greeting.py": b"x = 1\n", "app/extra.py": b"y = 2\n"},
        {"app/greeting.py": b"def greet():\n    return 'Goodbye'\n"},
    ]
    await rig.runner.start(rig.attempt_id)
    att = await rig.deps.changes.get_attempt(rig.attempt_id)
    assert att.status is S.COMPLETED and att.repair_count == 1
    assert rig.agent.feedback[0] is None and "plan_scope" in str(rig.agent.feedback[1])


async def test_validation_failure_without_budget_fails_the_attempt(tmp_path: Any) -> None:
    rig = await make_rig(tmp_path, max_repairs=0)
    rig.agent.edits = [{"app/greeting.py": b"x = 1\n", ".github/workflows/ci.yml": b"x"}]
    await rig.runner.start(rig.attempt_id)
    att = await rig.deps.changes.get_attempt(rig.attempt_id)
    assert att.status is S.FAILED and att.failure_code == "validation_failed"
    assert rig.publisher.requests == []


async def test_a_gate_entered_without_its_artifact_is_rejected_and_records_nothing(
    tmp_path: Any,
) -> None:
    rig = await make_rig(tmp_path)  # the attempt has not planned: nothing exists to approve
    assert await CodeChangeSteps(rig.deps).gate(rig.attempt_id, "PLAN") is GateState.REJECTED
    assert await rig.deps.changes.approvals(rig.attempt_id) == []


async def test_a_profile_without_the_python_toolchain_blocks_the_attempt(tmp_path: Any) -> None:
    # a stack with no execution toolchain: valid, but declares no commands
    unfamiliar = python_profile(
        languages=["Zig"],
        frameworks=["Zigweb"],
        toolchains=[],
        capabilities=[],
        commands=[],
        validation_policy="strict",
    )
    rig = await make_rig(tmp_path, profile=unfamiliar)
    await rig.runner.start(rig.attempt_id)
    att = await rig.deps.changes.get_attempt(rig.attempt_id)
    assert att.status is S.BLOCKED and att.failure_code == "no_execution_image_for_toolchain"
    assert rig.sandboxes.started == [] and att.base_commit_sha is None


def test_dependencies_that_need_network_are_reported_not_enabled() -> None:
    base = python_profile()
    assert dependency_preparation(RepositoryProfile.model_validate(base), PY) is None
    networked = dict(
        base,
        commands=[
            *base["commands"],
            {
                "id": "deps",
                "kind": "install",
                "toolchain": "python",
                "argv": ["pip", "install", "-r", "requirements.txt"],
                "network": "package_registry",
            },
        ],
    )
    assert dependency_preparation(RepositoryProfile.model_validate(networked), PY) == (
        "dependency_preparation_requires_network"
    )


class ScriptedSteps:
    def __init__(self, outcomes: dict[str, list[StepResult]]) -> None:
        self.outcomes = outcomes
        self.calls: list[str] = []
        self.gates: dict[str, GateState] = {"PLAN": GateState.APPROVED, "FINAL": GateState.APPROVED}
        self.crash_in: str | None = None  # a step name that raises, as a dying worker would

    def _next(self, name: str) -> StepResult:
        self.calls.append(name)
        if name == self.crash_in:
            raise RuntimeError("worker died")
        return self.outcomes[name].pop(0)

    async def prepare(self, attempt_id: uuid.UUID) -> StepResult:
        return self._next("prepare")

    async def plan(self, attempt_id: uuid.UUID) -> StepResult:
        return self._next("plan")

    async def gate(self, attempt_id: uuid.UUID, gate: str) -> GateState:
        self.calls.append(f"gate:{gate}")
        return self.gates[gate]

    async def implement(self, attempt_id: uuid.UUID, feedback: str | None) -> StepResult:
        return self._next("implement")

    async def validate(self, attempt_id: uuid.UUID) -> StepResult:
        return self._next("validate")

    async def deliver(self, attempt_id: uuid.UUID) -> StepResult:
        return self._next("deliver")

    async def report(self, attempt_id: uuid.UUID) -> StepResult:
        return self._next("report")

    async def cleanup(self, attempt_id: uuid.UUID) -> None:
        self.calls.append("cleanup")


def happy() -> dict[str, list[StepResult]]:
    return {
        "prepare": [StepResult("PLANNING")],
        "plan": [StepResult("AWAITING_PLAN_APPROVAL")],
        "implement": [StepResult("VALIDATING")],
        "validate": [StepResult("AWAITING_FINAL_APPROVAL")],
        "deliver": [StepResult("REPORTING")],
        "report": [StepResult("COMPLETED")],
    }


async def test_the_graph_routes_on_persisted_status_only() -> None:
    steps = ScriptedSteps(happy())
    out = await WorkflowRunner(build_graph(steps, MemorySaver())).start(uuid.uuid4())
    assert steps.calls == [
        "prepare",
        "plan",
        "gate:PLAN",
        "implement",
        "validate",
        "gate:FINAL",
        "deliver",
        "report",
        "cleanup",
    ]
    assert out["status"] == "COMPLETED"


@pytest.mark.parametrize("stop_at", ["prepare", "plan", "implement", "validate", "deliver"])
async def test_any_other_outcome_goes_to_cleanup(stop_at: str) -> None:
    outcomes = happy()
    outcomes[stop_at] = [StepResult("FAILED", failure_code="x")]
    steps = ScriptedSteps(outcomes)
    out = await WorkflowRunner(build_graph(steps, MemorySaver())).start(uuid.uuid4())
    assert steps.calls[-1] == "cleanup" and out["failure_code"] == "x"
    assert stop_at in steps.calls and "report" not in steps.calls


async def test_a_half_run_workflow_continues_in_a_new_process_from_the_checkpoint() -> None:
    saver = MemorySaver()
    steps = ScriptedSteps(happy())
    steps.crash_in = "implement"
    attempt = uuid.uuid4()
    with pytest.raises(RuntimeError, match="worker died"):
        await WorkflowRunner(build_graph(steps, saver)).start(attempt)
    assert steps.calls == ["prepare", "plan", "gate:PLAN", "implement"]
    steps.crash_in = None
    restarted = WorkflowRunner(build_graph(steps, saver))  # e.g. after a worker restart
    await restarted.start(attempt)  # start on an existing thread continues, never re-runs
    assert steps.calls.count("prepare") == 1 and steps.calls[-1] == "cleanup"


async def test_start_on_a_finished_thread_runs_nothing_again() -> None:
    saver = MemorySaver()
    steps = ScriptedSteps(happy())
    attempt = uuid.uuid4()
    await WorkflowRunner(build_graph(steps, saver)).start(attempt)
    calls = list(steps.calls)
    await WorkflowRunner(build_graph(steps, saver)).start(attempt)
    assert steps.calls == calls


async def test_validation_can_route_back_to_implementation() -> None:
    outcomes = happy()
    outcomes["implement"] = [StepResult("VALIDATING"), StepResult("VALIDATING")]
    outcomes["validate"] = [
        StepResult("IMPLEMENTING", feedback="fix"),
        StepResult("AWAITING_FINAL_APPROVAL"),
    ]
    steps = ScriptedSteps(outcomes)
    await WorkflowRunner(build_graph(steps, MemorySaver())).start(uuid.uuid4())
    assert steps.calls.count("implement") == 2 and steps.calls[-1] == "cleanup"


async def test_each_agent_run_is_indexed_under_its_attempt(tmp_path: Any) -> None:
    rig = await make_rig(tmp_path)
    await rig.runner.start(rig.attempt_id)
    planning, implementation = rig.agent.threads
    assert planning.startswith(f"attempt:{rig.attempt_id}:planning:")
    assert implementation.startswith(f"attempt:{rig.attempt_id}:implementation:0:")
    assert await rig.deps.changes.agent_threads(rig.attempt_id) == [planning, implementation]


async def test_a_thread_index_failure_never_fails_the_phase(
    tmp_path: Any, monkeypatch: pytest.MonkeyPatch
) -> None:
    rig = await make_rig(tmp_path)

    async def unavailable(*_: Any) -> None:
        raise RuntimeError("index unavailable")

    monkeypatch.setattr(rig.deps.changes, "record_agent_thread", unavailable)
    await rig.runner.start(rig.attempt_id)
    assert await status(rig) is S.COMPLETED
    assert len(rig.agent.threads) == 2
    assert await rig.deps.changes.agent_threads(rig.attempt_id) == []
