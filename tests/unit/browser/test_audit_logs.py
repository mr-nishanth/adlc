"""Audit logs of the browser tools: which site, which image; never page text or image bytes."""

import base64
import hashlib
from typing import Any

from structlog.testing import capture_logs

from tests.support.attachment_files import png
from tests.unit.browser.test_agent_tools import FakePort, good_capture, make, make_open, run


def _tool_logs(logs: list[Any], outcome: str) -> list[Any]:
    return [e for e in logs if e["event"] == "agent_tool_call" and e["outcome"] == outcome]


async def test_every_successful_call_logs_the_story_site_host() -> None:
    port = FakePort({"snapshot": {"text": "SECRET PAGE TEXT", "truncated": False}})
    port.results["open"] = port.results["info"] = {
        "url": "http://intranet.corp:8080/app", "title": "Home", "status": 200,
    }  # fmt: skip
    tools, port = make(port)
    with capture_logs() as logs:
        await run(tools, "browser_open", url="http://intranet.corp:8080/app")
        await run(tools, "browser_snapshot")
    oks = _tool_logs(logs, "ok")
    assert [(e["tool"], e["host"]) for e in oks] == [
        ("browser_open", "intranet.corp"),
        ("browser_snapshot", "intranet.corp"),
    ]
    assert "SECRET PAGE TEXT" not in repr(logs)


async def test_a_screenshot_logs_which_image_went_to_the_model_and_where_it_was_kept() -> None:
    data = png()
    sha = hashlib.sha256(data).hexdigest()
    tools, _ = await make_open(FakePort({"capture": good_capture()}))
    with capture_logs() as logs:
        await tools["browser_screenshot"].ainvoke({"label": "home page SECRET LABEL TEXT"})
    (event,) = [e for e in logs if e.get("outcome") == "image_sent_to_model"]
    assert event["tool"] == "browser_screenshot" and event["image"] == 1
    assert event["sha256"] == sha[:16] and len(event["sha256"]) == 16
    assert event["host"] == "intranet.corp"
    assert event["artifact_id"] == "art_0123456789abcdef0123456789abcdef"
    assert event["saved"] is True
    text = repr(logs)
    assert base64.b64encode(data).decode() not in text and sha not in text
    assert "png_b64" not in text


async def test_an_identical_screenshot_is_not_logged_as_sent_twice() -> None:
    tools, _ = await make_open(FakePort({"capture": good_capture()}))
    with capture_logs() as logs:
        await tools["browser_screenshot"].ainvoke({"label": "a"})
        again = await tools["browser_screenshot"].ainvoke({"label": "b"})
    assert again.startswith("Unchanged: identical to screenshot 1")
    assert len([e for e in logs if e.get("outcome") == "image_sent_to_model"]) == 1


async def test_a_different_screenshot_is_logged_with_the_next_image_number() -> None:
    other = png(3, 3)
    second = good_capture(
        png_b64=base64.b64encode(other).decode("ascii"),
        sha256=hashlib.sha256(other).hexdigest(),
        saved=False,
        artifact_id=None,
    )

    class Two(FakePort):
        async def capture(self, label: str) -> dict[str, Any]:
            await super().capture(label)
            return dict(second if len(self.calls) > 1 else good_capture())

    tools, _ = await make_open(Two())
    with capture_logs() as logs:
        await tools["browser_screenshot"].ainvoke({"label": "a"})
        await tools["browser_screenshot"].ainvoke({"label": "b"})
    sent = [e for e in logs if e.get("outcome") == "image_sent_to_model"]
    assert [e["image"] for e in sent] == [1, 2]
    assert sent[1]["saved"] is False and sent[1]["sha256"] != sent[0]["sha256"]
