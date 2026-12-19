"""Starting and resuming the workflow for one attempt (thread id = attempt id)."""

import uuid
from typing import Any

from langchain_core.runnables import RunnableConfig
from langgraph.graph.state import CompiledStateGraph
from langgraph.types import Command

from adlc.orchestration.langgraph.ports import checked_thread_id


class CheckpointExpiredError(Exception):
    """The attempt's workflow thread has no checkpoint: it expired (CHECKPOINT_TTL_DAYS) while
    the attempt waited at an approval gate, so there is nothing to resume."""

    code = "checkpoint_expired"


def _config(attempt_id: uuid.UUID) -> RunnableConfig:
    return {"configurable": {"thread_id": checked_thread_id(f"attempt:{attempt_id}")}}


class WorkflowRunner:
    def __init__(self, graph: CompiledStateGraph[Any, Any, Any, Any]) -> None:
        self._graph = graph

    async def start(self, attempt_id: uuid.UUID) -> dict[str, Any]:
        state = await self._graph.aget_state(_config(attempt_id))
        # An existing thread (finished, half-run after a crash, or waiting at a gate) continues
        # from its checkpoint with no input; a gate node reads its decision again when entered.
        graph_input = None if state.values else {"attempt_id": str(attempt_id)}
        result: dict[str, Any] = await self._graph.ainvoke(
            graph_input, config=_config(attempt_id), durability="sync"
        )
        return result

    async def resume(self, attempt_id: uuid.UUID) -> dict[str, Any]:
        state = await self._graph.aget_state(_config(attempt_id))
        if not state.values:  # resuming an empty thread would fail in an undefined way
            raise CheckpointExpiredError
        # The wake-up value only answers a pending interrupt; a thread that is not waiting
        # (a crash between nodes) just continues.
        wake_up: Command[Any] | None = None
        if await self.waiting_for(attempt_id) is not None:
            wake_up = Command(resume=True)
        result: dict[str, Any] = await self._graph.ainvoke(
            wake_up, config=_config(attempt_id), durability="sync"
        )
        return result

    async def waiting_for(self, attempt_id: uuid.UUID) -> str | None:
        state = await self._graph.aget_state(_config(attempt_id))
        for task in state.tasks:
            for it in task.interrupts:
                value = it.value
                if isinstance(value, dict) and "awaiting" in value:
                    return str(value["awaiting"])
        return None
