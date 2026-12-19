"""The approval gates interrupt at most once per node execution, the decision is always re-read
from the domain, and WorkflowRunner continues a thread from where it stopped (real graph, in-memory
checkpointer, scripted steps)."""

import uuid
from types import SimpleNamespace
from typing import Any, cast

import pytest
from langgraph.checkpoint.memory import MemorySaver
from langgraph.types import Command

from adlc.orchestration.langgraph import nodes
from adlc.orchestration.langgraph.graph import build_graph
from adlc.orchestration.langgraph.ports import GateState, StepResult
from adlc.orchestration.langgraph.runner import CheckpointExpiredError, WorkflowRunner


class ScriptedSteps:
    """Every step succeeds and returns the next status; a gate returns what `decisions` holds."""

    def __init__(self) -> None:
        self.decisions = {"PLAN": GateState.PENDING, "FINAL": GateState.PENDING}
        self.calls: list[str] = []
        self.crash_in: str | None = None

    def _step(self, name: str, status: str) -> StepResult:
        self.calls.append(name)
        if self.crash_in == name:
            self.crash_in = None
            raise RuntimeError("worker crashed")
        return StepResult(status)

    async def prepare(self, attempt_id: uuid.UUID) -> StepResult:
        return self._step("prepare", "PLANNING")

    async def plan(self, attempt_id: uuid.UUID) -> StepResult:
        return self._step("plan", "AWAITING_PLAN_APPROVAL")

    async def gate(self, attempt_id: uuid.UUID, gate: str) -> GateState:
        self.calls.append(f"gate:{gate}")
        return self.decisions[gate]

    async def implement(self, attempt_id: uuid.UUID, feedback: str | None) -> StepResult:
        return self._step("implement", "VALIDATING")

    async def validate(self, attempt_id: uuid.UUID) -> StepResult:
        return self._step("validate", "AWAITING_FINAL_APPROVAL")

    async def deliver(self, attempt_id: uuid.UUID) -> StepResult:
        return self._step("deliver", "REPORTING")

    async def report(self, attempt_id: uuid.UUID) -> StepResult:
        return self._step("report", "DONE")

    async def cleanup(self, attempt_id: uuid.UUID) -> None:
        self.calls.append("cleanup")


def rig() -> tuple[ScriptedSteps, WorkflowRunner, uuid.UUID]:
    steps = ScriptedSteps()
    return steps, WorkflowRunner(build_graph(steps, MemorySaver())), uuid.uuid4()


def approve_everything(steps: ScriptedSteps) -> None:
    steps.decisions = {"PLAN": GateState.APPROVED, "FINAL": GateState.APPROVED}


async def test_a_pending_gate_interrupts_once_and_the_thread_waits() -> None:
    steps, runner, attempt = rig()
    await runner.start(attempt)
    assert await runner.waiting_for(attempt) == "PLAN"
    assert steps.calls == ["prepare", "plan", "gate:PLAN"]


async def test_an_approved_gate_resumes_the_workflow_to_the_end() -> None:
    steps, runner, attempt = rig()
    await runner.start(attempt)
    approve_everything(steps)
    result = await runner.resume(attempt)
    assert result["status"] == "DONE" and await runner.waiting_for(attempt) is None
    assert steps.calls.count("implement") == 1 and steps.calls[-3:] == [
        "deliver",
        "report",
        "cleanup",
    ]


@pytest.mark.parametrize("gate", ["PLAN", "FINAL"])
async def test_a_rejected_or_expired_gate_ends_in_cleanup_without_the_next_step(gate: str) -> None:
    # an expired attempt is terminal, and steps.gate reports a terminal attempt as REJECTED
    steps, runner, attempt = rig()
    await runner.start(attempt)
    if gate == "FINAL":
        steps.decisions["PLAN"] = GateState.APPROVED
        await runner.resume(attempt)
    steps.decisions[gate] = GateState.REJECTED
    result = await runner.resume(attempt)
    assert result["status"] == "REJECTED" and steps.calls[-1] == "cleanup"
    assert "deliver" not in steps.calls and (gate == "FINAL") == ("implement" in steps.calls)


async def test_a_stale_resume_value_does_not_approve_a_still_pending_gate() -> None:
    steps, runner, attempt = rig()
    await runner.start(attempt)
    await runner.resume(attempt)  # woken up, but nobody approved
    await runner.resume(attempt)  # and again: a duplicate wake-up
    assert await runner.waiting_for(attempt) == "PLAN"
    assert "implement" not in steps.calls


async def test_a_duplicate_resume_after_completion_runs_nothing_again() -> None:
    steps, runner, attempt = rig()
    await runner.start(attempt)
    approve_everything(steps)
    await runner.resume(attempt)
    calls = list(steps.calls)
    await runner.resume(attempt)
    assert steps.calls == calls


async def test_a_crash_inside_a_node_continues_from_that_node_not_from_the_start() -> None:
    steps, runner, attempt = rig()
    approve_everything(steps)
    steps.crash_in = "implement"
    with pytest.raises(RuntimeError):
        await runner.start(attempt)
    result = await runner.start(attempt)  # the next claim of the job
    assert result["status"] == "DONE"
    assert steps.calls.count("prepare") == 1 and steps.calls.count("implement") == 2


async def test_start_on_a_waiting_thread_rereads_the_gate_and_never_replans() -> None:
    steps, runner, attempt = rig()
    await runner.start(attempt)
    await runner.start(attempt)  # still pending: waits again
    assert await runner.waiting_for(attempt) == "PLAN" and steps.calls.count("plan") == 1
    approve_everything(steps)
    assert (await runner.start(attempt))["status"] == "DONE"
    assert steps.calls.count("plan") == 1


async def test_start_on_a_finished_thread_runs_nothing_again() -> None:
    steps, runner, attempt = rig()
    approve_everything(steps)
    await runner.start(attempt)
    calls = list(steps.calls)
    result: dict[str, Any] = await runner.start(attempt)
    assert result["status"] == "DONE" and steps.calls == calls


async def test_resume_on_a_thread_without_a_checkpoint_raises_checkpoint_expired() -> None:
    steps, runner, attempt = rig()
    with pytest.raises(CheckpointExpiredError):
        await runner.resume(attempt)
    assert steps.calls == []


async def test_the_gate_node_calls_interrupt_once_and_reports_pending(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    asked: list[Any] = []

    def interrupt(value: Any) -> None:
        asked.append(value)
        if len(asked) > 1:
            raise AssertionError("interrupt() called twice in one node execution")

    monkeypatch.setattr(nodes, "interrupt", interrupt)
    steps = ScriptedSteps()
    out = await nodes.Nodes(steps).plan_gate({"attempt_id": str(uuid.uuid4())})
    assert out == {"status": "PLAN_PENDING"} and len(asked) == 1


class RecordingGraph:
    """What the runner sends to the graph: the input and the keyword arguments of each call."""

    def __init__(self, values: dict[str, Any], waiting: bool) -> None:
        self._values, self._waiting = values, waiting
        self.invoked: list[tuple[Any, dict[str, Any]]] = []

    async def aget_state(self, config: Any) -> Any:
        interrupts = [SimpleNamespace(value={"awaiting": "PLAN"})] if self._waiting else []
        return SimpleNamespace(values=self._values, tasks=[SimpleNamespace(interrupts=interrupts)])

    async def ainvoke(self, value: Any, config: Any, **kwargs: Any) -> dict[str, Any]:
        self.invoked.append((value, kwargs))
        return {}


async def test_start_on_an_existing_thread_continues_it_with_no_input_and_sync_durability() -> None:
    graph = RecordingGraph({"attempt_id": "x"}, waiting=True)
    await WorkflowRunner(cast(Any, graph)).start(uuid.uuid4())
    assert graph.invoked == [(None, {"durability": "sync"})]


async def test_resume_sends_the_wake_up_only_to_a_thread_that_is_waiting() -> None:
    waiting = RecordingGraph({"attempt_id": "x"}, waiting=True)
    await WorkflowRunner(cast(Any, waiting)).resume(uuid.uuid4())
    assert waiting.invoked[0][0] == Command(resume=True)
    half_run = RecordingGraph({"attempt_id": "x"}, waiting=False)
    await WorkflowRunner(cast(Any, half_run)).resume(uuid.uuid4())
    assert half_run.invoked == [(None, {"durability": "sync"})]


async def test_a_new_thread_starts_with_the_attempt_id_and_sync_durability() -> None:
    graph = RecordingGraph({}, waiting=False)
    attempt = uuid.uuid4()
    await WorkflowRunner(cast(Any, graph)).start(attempt)
    assert graph.invoked == [({"attempt_id": str(attempt)}, {"durability": "sync"})]
