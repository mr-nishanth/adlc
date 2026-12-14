"""The audit record that attachments went into the model request: ids, types, sizes only."""

import base64
from dataclasses import replace
from pathlib import Path

from structlog.testing import capture_logs

from ai_code_change_agent.agents.coding.agent import CodingAgent
from ai_code_change_agent.agents.coding.configuration import StoryAttachment
from tests.support import attachment_files as files
from tests.support.models import ScriptedChatModel, call
from tests.support.workflow import PLAN
from tests.unit.agents.test_attachment_requests import _att, _Picky
from tests.unit.agents.test_coding_agent import STORY, sandbox

EVENT = "attachment_sent_to_model"


async def test_one_record_per_request_with_ids_types_and_sizes_but_no_bytes_or_names(
    tmp_path: Path,
) -> None:
    png_att = _att("1", "image/png", files.png(), "customer-secret-name.png")
    pdf_att = _att("2", "application/pdf", files.pdf(1), "payroll-secret.pdf")
    model = ScriptedChatModel(script=[call("ImplementationPlan", PLAN.model_dump(), 1)])
    model.profile = {"max_input_tokens": 128_000}
    story = replace(STORY, attachments=(png_att, pdf_att))
    with capture_logs() as logs:
        await CodingAgent(model).plan(story, sandbox(tmp_path, False), thread_id="t-1")
    (event,) = [e for e in logs if e["event"] == EVENT]
    assert event["count"] == 2 and event["attachment_ids"] == ["1", "2"]
    assert event["mime_types"] == ["application/pdf", "image/png"]
    assert event["total_bytes"] == png_att.size + pdf_att.size
    assert event["thread_id"] == "t-1"
    text = repr(logs)
    for att in (png_att, pdf_att):
        assert base64.b64encode(att.content).decode() not in text
        assert att.name not in text
    assert "secret" not in text


async def test_nothing_is_logged_when_the_story_has_no_attachments(tmp_path: Path) -> None:
    model = ScriptedChatModel(script=[call("ImplementationPlan", PLAN.model_dump(), 1)])
    with capture_logs() as logs:
        await CodingAgent(model).plan(
            replace(STORY, attachments=()), sandbox(tmp_path, False), thread_id="t"
        )
    assert not any(e["event"] == EVENT for e in logs)


async def test_after_a_probe_and_drop_retry_only_the_kept_attachments_are_logged(
    tmp_path: Path,
) -> None:
    good: StoryAttachment = _att("1", "image/png", files.png())
    bad: StoryAttachment = _att("2", "image/png", files.png(3, 3))

    async def record(dropped: tuple[StoryAttachment, ...]) -> None:
        return None

    model = _Picky(
        script=[call("ImplementationPlan", PLAN.model_dump(), 1)],
        bad=base64.b64encode(bad.content).decode(),
    )
    story = replace(STORY, attachments=(good, bad), on_attachments_rejected=record)
    with capture_logs() as logs:
        await CodingAgent(model).plan(story, sandbox(tmp_path, False), thread_id="t")
    events = [e for e in logs if e["event"] == EVENT]
    assert [e["attachment_ids"] for e in events] == [["1", "2"], ["1"]]
    assert [e["count"] for e in events] == [2, 1]
    assert events[1]["total_bytes"] == good.size
