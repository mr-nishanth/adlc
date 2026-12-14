"""Audit logs of the browser session's life: started (hosts) and closed (duration, outcome)."""

from contextlib import asynccontextmanager
from dataclasses import replace
from typing import Any

import pytest
from structlog.testing import capture_logs

from ai_code_change_agent.agents.coding.configuration import StoryBrowserTarget, StoryContext
from ai_code_change_agent.orchestration.browser import browser_for_phase
from tests.unit.browser.test_workflow_browser import FakeProvider

STORY = StoryContext("S-1", "s", None, (), "r", "c" * 40)
TARGETS = (
    StoryBrowserTarget("http://b.corp:8080/x?token=SECRET"),
    StoryBrowserTarget("http://a.corp/"),
    StoryBrowserTarget("http://a.corp/other"),
)


def _events(logs: list[Any]) -> list[str]:
    return [e["event"] for e in logs if e["event"].startswith("browser_session_")]


async def test_a_finished_run_logs_started_with_sorted_hosts_then_closed() -> None:
    with capture_logs() as logs:
        async with browser_for_phase(FakeProvider(), replace(STORY, browser_targets=TARGETS)):
            pass
    assert _events(logs) == ["browser_session_started", "browser_session_closed"]
    started, closed = logs
    assert started["hosts"] == ["a.corp", "b.corp"]
    assert closed["agent_finished"] is True
    assert isinstance(closed["duration_ms"], int) and closed["duration_ms"] >= 0
    assert "SECRET" not in repr(logs)


async def test_an_agent_failure_is_logged_as_not_finished_and_still_propagates() -> None:
    with capture_logs() as logs, pytest.raises(ValueError, match="agent failed"):
        async with browser_for_phase(FakeProvider(), replace(STORY, browser_targets=TARGETS)):
            raise ValueError("agent failed")
    assert _events(logs) == ["browser_session_started", "browser_session_closed"]
    assert logs[-1]["agent_finished"] is False


async def test_a_cleanup_failure_after_the_agent_finished_is_still_closed_and_finished() -> None:
    class Flaky(FakeProvider):
        @asynccontextmanager
        async def open(self, evidence: Any = None, *, targets: Any = ()) -> Any:
            async with super().open(evidence, targets=targets) as port:
                yield port
            raise RuntimeError("docker rm failed")

    with capture_logs() as logs:
        async with browser_for_phase(Flaky(), replace(STORY, browser_targets=TARGETS)):
            pass
    assert _events(logs) == [
        "browser_session_started",
        "browser_session_cleanup_failed",
        "browser_session_closed",
    ]
    assert logs[-1]["agent_finished"] is True


async def test_nothing_is_logged_without_a_provider_or_targets() -> None:
    with capture_logs() as logs:
        async with browser_for_phase(None, replace(STORY, browser_targets=TARGETS)) as (_, port):
            assert port is None
        async with browser_for_phase(FakeProvider(), STORY) as (_, port):
            assert port is None
    assert _events(logs) == []


async def test_a_session_that_cannot_start_logs_neither_started_nor_closed() -> None:
    with capture_logs() as logs:
        async with browser_for_phase(
            FakeProvider(fail=RuntimeError("no docker")), replace(STORY, browser_targets=TARGETS)
        ) as (_, port):
            assert port is None
    assert _events(logs) == ["browser_session_unavailable"]
