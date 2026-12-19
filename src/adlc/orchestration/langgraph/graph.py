"""The one parent LangGraph workflow.

prepare -> plan -> plan_gate (interrupt) -> implement -> validate -> [implement (repair) |
final_gate (interrupt)] -> deliver -> report -> cleanup. Any other outcome goes to cleanup.
"""

from typing import Any

from langgraph.checkpoint.base import BaseCheckpointSaver
from langgraph.graph import END, START, StateGraph
from langgraph.graph.state import CompiledStateGraph

from adlc.orchestration.langgraph.nodes import Nodes
from adlc.orchestration.langgraph.ports import WorkflowSteps
from adlc.orchestration.langgraph.routing import STOP, after, after_gate, after_validate
from adlc.orchestration.langgraph.state import WorkflowState


def build_graph(
    steps: WorkflowSteps, checkpointer: BaseCheckpointSaver[Any] | None = None
) -> CompiledStateGraph[Any, Any, Any, Any]:
    n = Nodes(steps)
    g = StateGraph(WorkflowState)
    for name in (
        "prepare",
        "plan",
        "plan_gate",
        "implement",
        "validate",
        "final_gate",
        "deliver",
        "report",
        "cleanup",
    ):
        g.add_node(name, getattr(n, name))
    g.add_edge(START, "prepare")
    g.add_conditional_edges("prepare", after("PLANNING", "plan"), ["plan", STOP])
    g.add_conditional_edges(
        "plan", after("AWAITING_PLAN_APPROVAL", "plan_gate"), ["plan_gate", STOP]
    )
    g.add_conditional_edges(
        "plan_gate",
        after_gate("plan_gate", "PLAN_APPROVED", "implement"),
        ["implement", "plan_gate", STOP],
    )
    g.add_conditional_edges("implement", after("VALIDATING", "validate"), ["validate", STOP])
    g.add_conditional_edges("validate", after_validate, ["implement", "final_gate", STOP])
    g.add_conditional_edges(
        "final_gate",
        after_gate("final_gate", "FINAL_APPROVED", "deliver"),
        ["deliver", "final_gate", STOP],
    )
    g.add_conditional_edges("deliver", after("REPORTING", "report"), ["report", STOP])
    g.add_edge("report", STOP)
    g.add_edge(STOP, END)
    return g.compile(checkpointer=checkpointer, name="code-change-workflow")
