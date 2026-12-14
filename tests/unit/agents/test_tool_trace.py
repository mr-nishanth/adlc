"""`agent_tool_traced`: one bounded, redacted log event per tool call; never content or output."""

from collections.abc import MutableMapping
from contextlib import suppress
from pathlib import Path
from types import SimpleNamespace
from typing import Any

import pytest
from langchain_core.messages import ToolMessage
from structlog.testing import capture_logs

from ai_code_change_agent.agents.coding.agent import (
    TOOL_CALL_LIMIT_CODE,
    AgentRunError,
    CodingAgent,
    ToolTrace,
    traced_args,
)
from ai_code_change_agent.agents.coding.configuration import CodingAgentConfig
from tests.unit.agents.test_agent_run_budgets import looping, note
from tests.unit.agents.test_coding_agent import STORY, sandbox

TOKEN = "ghp_" + "a1B2c3D4e5F6g7H8i9J0k1L2m3N4o5P6q7R8"


def request(name: str, args: dict[str, Any]) -> Any:
    return SimpleNamespace(tool_call={"name": name, "args": args, "id": "1"})


async def traced(
    name: str, args: dict[str, Any], result: Any = "out"
) -> list[MutableMapping[str, Any]]:
    async def handler(_request: Any) -> Any:
        if isinstance(result, Exception):
            raise result
        return result

    with capture_logs() as logs, suppress(Exception):
        await ToolTrace("t1").awrap_tool_call(request(name, args), handler)
    return [e for e in logs if e["event"] == "agent_tool_traced"]


async def test_a_call_logs_its_tool_thread_and_outcome_and_passes_through() -> None:
    sentinel = ToolMessage(content="SECRET OUTPUT", tool_call_id="1")

    async def handler(_request: Any) -> Any:
        return sentinel

    with capture_logs() as logs:
        got = await ToolTrace("t1").awrap_tool_call(request("ls", {"path": "/workspace"}), handler)
    assert got is sentinel
    (event,) = [e for e in logs if e["event"] == "agent_tool_traced"]
    assert (event["tool"], event["thread_id"], event["outcome"]) == ("ls", "t1", "ok")
    assert event["args"] == {"path": "/workspace"} and "SECRET OUTPUT" not in str(event)


async def test_an_error_result_or_a_raised_error_is_outcome_error() -> None:
    failed = ToolMessage(content="boom", tool_call_id="1", status="error")
    (a,) = await traced("read_file", {"file_path": "/x"}, failed)
    (b,) = await traced("read_file", {"file_path": "/x"}, RuntimeError("boom"))
    assert a["outcome"] == "error" and b["outcome"] == "error"


async def test_file_content_and_edit_text_are_never_logged() -> None:
    (w,) = await traced("write_file", {"file_path": "/a.py", "content": "PRIVATE BODY"})
    (e,) = await traced(
        "edit_file", {"file_path": "/a.py", "old_string": "OLD TEXT", "new_string": "NEW TEXT"}
    )
    assert w["args"] == {"file_path": "/a.py"} and e["args"] == {"file_path": "/a.py"}
    assert not any(t in str([w, e]) for t in ("PRIVATE BODY", "OLD TEXT", "NEW TEXT"))


async def test_a_command_is_redacted_and_cut_to_120_characters() -> None:
    command = f"curl -H 'Authorization: {TOKEN}' " + "x" * 300
    (event,) = await traced("execute", {"command": command})
    shown = event["args"]["command"]
    assert len(shown) <= 120 and TOKEN not in shown and "redacted" in shown.lower()


def test_search_arguments_are_bounded_and_unknown_tools_log_argument_names_only() -> None:
    assert traced_args("grep", {"pattern": "p" * 500, "path": "/src"})["pattern"] == "p" * 120
    assert traced_args("glob", {"pattern": "**/*.py"}) == {"pattern": "**/*.py"}
    assert traced_args("search_docs", {"query": "PRIVATE QUERY", "n": 3}) == {
        "arguments": "n,query"
    }
    assert traced_args("ls", "not a dict") == {}


async def test_a_real_run_logs_every_tool_call(tmp_path: Path) -> None:
    agent = CodingAgent(
        looping(), CodingAgentConfig(max_model_calls=50, max_tool_calls=3),
        tools=lambda _thread: [note],
    )  # fmt: skip
    with capture_logs() as logs, pytest.raises(AgentRunError, match=TOOL_CALL_LIMIT_CODE):
        await agent.plan(STORY, sandbox(tmp_path, False), thread_id="t9")
    events = [e for e in logs if e["event"] == "agent_tool_traced"]
    assert [e["tool"] for e in events] == ["note"] * 3
    assert {e["thread_id"] for e in events} == {"t9"} and {e["outcome"] for e in events} == {"ok"}
    assert all(e["args"] == {"arguments": "text"} for e in events)
