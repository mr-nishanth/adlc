"""The single-agent harness profile: registered once under the SDK's provider key, so the implicit
general-purpose subagent (the `task` tool) is absent however often an agent is built."""

from pathlib import Path

import pytest

from adlc.agents.coding.agent import CodingAgent, register_single_agent_profile
from adlc.agents.coding.configuration import AgentPhase
from tests.unit.agents.test_coding_agent import (
    BEDROCK_MODELS,
    anthropic_model,
    bedrock_over_fake_transport,
    sandbox,
)


def test_an_unknown_provider_is_refused_with_a_clear_error() -> None:
    with pytest.raises(ValueError, match="no harness profile key for LLM provider 'other'"):
        register_single_agent_profile("other")


def test_bedrock_registers_under_the_sdk_provider_name(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    register_single_agent_profile("bedrock")
    chat, _sent = bedrock_over_fake_transport(monkeypatch, BEDROCK_MODELS[0], iter([]))
    graph = CodingAgent(chat).build(AgentPhase.PLANNING, sandbox(tmp_path, False))
    assert "task" not in set(graph.nodes["tools"].bound.tools_by_name)


def test_building_the_agent_twice_keeps_the_task_tool_out(tmp_path: Path) -> None:
    register_single_agent_profile("anthropic")
    agent = CodingAgent(anthropic_model())
    for _ in range(2):
        graph = agent.build(AgentPhase.PLANNING, sandbox(tmp_path, False))
        assert "task" not in set(graph.nodes["tools"].bound.tools_by_name)
