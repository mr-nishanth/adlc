"""Starting the workflow for one attempt (thread id = attempt id)."""

import uuid
from typing import Any

from langchain_core.runnables import RunnableConfig
from langgraph.graph.state import CompiledStateGraph

from adlc.orchestration.langgraph.ports import checked_thread_id


def _config(attempt_id: uuid.UUID) -> RunnableConfig:
    return {"configurable": {"thread_id": checked_thread_id(f"attempt:{attempt_id}")}}


class WorkflowRunner:
    def __init__(self, graph: CompiledStateGraph[Any, Any, Any, Any]) -> None:
        self._graph = graph

    async def start(self, attempt_id: uuid.UUID) -> dict[str, Any]:
        state = await self._graph.aget_state(_config(attempt_id))
        # An existing thread (finished, or half-run after a crash) continues from its checkpoint
        # with no input; an expired one starts afresh and every step short-circuits on the
        # attempt's persisted status.
        graph_input = None if state.values else {"attempt_id": str(attempt_id)}
        result: dict[str, Any] = await self._graph.ainvoke(
            graph_input, config=_config(attempt_id), durability="sync"
        )
        return result
