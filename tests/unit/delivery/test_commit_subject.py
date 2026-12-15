"""The commit subject says what changed: "<KEY> : <what>", built here, one safe line."""

from typing import Any

import pytest
from pydantic import ValidationError

from ai_code_change_agent.agents.coding.schemas import ImplementationReport
from ai_code_change_agent.application.delivery.errors import DeliveryError
from ai_code_change_agent.application.delivery.naming import commit_message, commit_subject
from ai_code_change_agent.application.delivery.pull_request import pull_request_title

KEY = "ADLC-22"
ONE = [("app/greeting.py", "modify")]


def test_the_reports_subject_is_used() -> None:
    text = "changed method name from load_ro to load_arc_ro"
    assert commit_subject(KEY, text, ONE) == f"{KEY} : {text}"


def test_a_missing_subject_falls_back_to_the_changed_file() -> None:
    assert commit_subject(KEY, None, ONE) == "ADLC-22 : update app/greeting.py"
    assert commit_subject(KEY, "", [("a.py", "create")]) == "ADLC-22 : add a.py"
    assert commit_subject(KEY, "  ", [("a.py", "delete")]) == "ADLC-22 : remove a.py"


def test_several_files_fall_back_to_the_first_and_a_count() -> None:
    changes = [("b.py", "modify"), ("a.py", "modify"), ("c.py", "create")]
    assert commit_subject(KEY, None, changes) == "ADLC-22 : update a.py and 2 other files"
    assert commit_subject(KEY, None, changes[:2]) == "ADLC-22 : update a.py and 1 other file"


def test_a_long_path_falls_back_to_the_file_name() -> None:
    subject = commit_subject(KEY, None, [("src/" + "d/" * 30 + "greeting.py", "modify")])
    assert subject == "ADLC-22 : update greeting.py" and len(subject) <= 72


@pytest.mark.parametrize(
    "hostile",
    [
        "fix bug\n\nSigned-off-by: Eve <e@x.invalid>",
        "fix\r\nCo-authored-by: Eve <e@x.invalid>\x00\x1b[31m",
        "line one\nline two",
    ],
)
def test_newlines_and_control_characters_never_reach_the_subject(hostile: str) -> None:
    subject = commit_subject(KEY, hostile, ONE)
    assert "\n" not in subject and "\r" not in subject and "\x00" not in subject
    assert "\x1b" not in subject and subject.startswith("ADLC-22 : ")


def test_a_trailer_lookalike_is_refused_for_the_fallback() -> None:
    assert commit_subject(KEY, "Signed-off-by: Eve", ONE) == "ADLC-22 : update app/greeting.py"
    message = commit_message(
        issue_key=KEY, attempt_number=1, base_commit_sha="c" * 40, plan_sha256="a" * 64,
        changeset_sha256="b" * 64, validation_report_sha256="d" * 64,
        suggested_subject="x\n\nSigned-off-by: Eve", changes=ONE,
    )  # fmt: skip
    lines = message.split("\n")
    assert lines[0].startswith("ADLC-22 : x Signed-off-by") and lines[1] == ""
    assert not any(line.startswith("Signed-off-by") for line in lines)  # never a trailer line
    assert message.split("\n")[1] == ""  # the subject is one line


def test_the_subject_is_at_most_72_characters_cut_at_a_word() -> None:
    subject = commit_subject(KEY, "rename " + "alpha " * 30, ONE)
    assert len(subject) <= 72 and subject.startswith("ADLC-22 : rename alpha")
    assert not subject.endswith(" ") and not subject.endswith("alph")
    assert len(commit_subject(KEY, "x" * 200, ONE)) == 72  # no space: a hard cut


@pytest.mark.parametrize(
    "echoed", ["ADLC-22 : renamed x", "[ADLC-22] renamed x", "adlc-22: renamed x"]
)
def test_a_key_prefix_repeated_by_the_model_is_stripped(echoed: str) -> None:
    assert commit_subject(KEY, echoed, ONE) == "ADLC-22 : renamed x"


def test_a_trailing_period_is_dropped() -> None:
    assert commit_subject(KEY, "renamed x.", ONE) == "ADLC-22 : renamed x"


_GENERIC = ("implement Jira issue", "AI Code Change Agent change", "(attempt", "review revision")


@pytest.mark.parametrize(
    ("key", "attempt", "revision", "suggested", "changes", "expected"),
    [
        ("SHOP-1", 1, None, "renamed x", [("a.py", "modify")], "renamed x"),  # first attempt
        ("SHOP-1", 2, None, None, [("a.py", "modify")], "a.py"),  # retry, fallback
        ("SHOP-1", 3, 1, "fixed y per review", [("a.py", "modify")], "fixed y"),  # revision
        ("SHOP-1", 3, 1, "", [("a.py", "create"), ("b.py", "delete")], "a.py"),  # revision
        ("API-7", 1, None, None, [("svc/api.py", "create")], "svc/api.py"),  # multi-repo: own key
        ("SDK-9", 1, None, "added client call", [("sdk/c.py", "modify")], "added client"),
    ],
)
def test_no_delivery_path_yields_generic_text(
    key: str,
    attempt: int,
    revision: int | None,
    suggested: str | None,
    changes: list[tuple[str, str]],
    expected: str,
) -> None:
    message = commit_message(
        issue_key=key, attempt_number=attempt, base_commit_sha="c" * 40, plan_sha256="a" * 64,
        changeset_sha256="b" * 64, validation_report_sha256="d" * 64,
        revision_number=revision, suggested_subject=suggested, changes=changes,
    )  # fmt: skip
    subject = message.split("\n")[0]
    title = pull_request_title(key, message)
    assert title == subject and subject.startswith(f"{key} : ")
    for text in (subject, title):
        assert expected in text and not any(g in text for g in _GENERIC)


def test_no_description_and_no_changes_is_an_error_not_generic_text() -> None:
    with pytest.raises(DeliveryError):
        commit_subject(KEY, None, [])


def _message(**more: Any) -> str:
    return commit_message(
        issue_key=KEY, attempt_number=2, base_commit_sha="c" * 40, plan_sha256="a" * 64,
        changeset_sha256="b" * 64, validation_report_sha256="d" * 64,
        suggested_subject="renamed x", changes=ONE, **more,
    )  # fmt: skip


def test_attempt_and_revision_numbers_are_in_the_body_not_the_subject() -> None:
    message = _message(revision_number=3)
    subject, _, body = message.partition("\n")
    assert subject == "ADLC-22 : renamed x"
    assert "Attempt: 2\n" in body and "Review-Revision: 3\n" in body
    assert "Base-Commit: " + "c" * 40 in body and "Plan-SHA256: " in body
    assert "Review-Revision" not in _message()


def test_the_pull_request_title_is_the_commit_subject() -> None:
    message = _message()
    assert pull_request_title(KEY, message) == message.split("\n")[0]
    with pytest.raises(DeliveryError):
        pull_request_title(KEY, "OTHER-1 : x\n")
    with pytest.raises(DeliveryError):
        pull_request_title("bad key", "bad key : x\n")


def test_the_report_requires_a_commit_subject() -> None:
    with pytest.raises(ValidationError):
        ImplementationReport.model_validate({"outcome": "implemented", "summary": "done"})
    ok = ImplementationReport.model_validate(
        {"outcome": "implemented", "summary": "done", "commit_subject": "renamed x"}
    )
    assert ok.commit_subject == "renamed x"
