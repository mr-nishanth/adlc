"""The commit subject says what changed: "<KEY> : <what>", the agent's own validated text, one
safe line. Nothing is ever made up here."""

from typing import Any

import pytest
from pydantic import ValidationError

from ai_code_change_agent.agents.coding.schemas import ImplementationReport
from ai_code_change_agent.application.delivery.errors import DeliveryError
from ai_code_change_agent.application.delivery.naming import commit_message, commit_subject
from ai_code_change_agent.application.delivery.pull_request import pull_request_title

KEY = "ADLC-22"
GENERIC = [
    *("update code", "implement Jira issue", "update", "changes", "-", "x", "fix issue", ""),
    # key or bracket prefix hiding generic text, and key echoes
    *("ADLC-22 : update code", "[auth] update code", "KAN-1 update code", "update code for KAN-1"),
    # vague verb and noun pairs
    *("various fixes", "fix bugs", "address review comments", "implement feature"),
    *("work in progress", "minor updates", "made changes", "update logic", "fix problem"),
    *("apply changes", "update implementation", "KAN-1 : fix bugs"),
]
SPECIFIC = [
    "changed auth",
    "changed method name from load_ro to load_arc_ro",
    "rename load_ro to load_arc_ro",
    "add retry to publisher",
    *("fix bug in parser", "handle empty list", "fix null check in load_user", "add tests"),
    *("bump retry limit to 5", "use utf-8 decoding"),
]


@pytest.mark.parametrize("text", SPECIFIC)
def test_the_reports_subject_is_used_verbatim(text: str) -> None:
    assert commit_subject(KEY, text) == f"{KEY} : {text}"


@pytest.mark.parametrize("text", GENERIC)
def test_generic_text_is_never_a_subject(text: str) -> None:
    with pytest.raises(DeliveryError, match="commit_subject_unavailable"):
        commit_subject(KEY, text)


@pytest.mark.parametrize("text", GENERIC)
def test_the_schema_rejects_generic_text_with_a_message_that_says_what_to_do(text: str) -> None:
    with pytest.raises(ValidationError, match=r"must name what changed.*load_arc_ro"):
        ImplementationReport.model_validate(
            {"outcome": "implemented", "summary": "done", "commit_subject": text}
        )


@pytest.mark.parametrize("text", SPECIFIC)
def test_the_schema_accepts_specific_text(text: str) -> None:
    report = ImplementationReport.model_validate(
        {"outcome": "implemented", "summary": "done", "commit_subject": text}
    )
    assert report.commit_subject == text


@pytest.mark.parametrize("outcome", ["implemented", "partially_implemented"])
def test_a_report_that_commits_requires_a_commit_subject(outcome: str) -> None:
    with pytest.raises(ValidationError, match="must name what changed"):
        ImplementationReport.model_validate({"outcome": outcome, "summary": "done"})


def test_a_blocked_report_needs_no_commit_subject() -> None:
    report = ImplementationReport.model_validate({"outcome": "blocked", "summary": "no file"})
    assert report.commit_subject == ""


@pytest.mark.parametrize("text", [*GENERIC, *SPECIFIC])
def test_the_schema_and_delivery_decide_alike(text: str) -> None:
    """One rule: whatever the schema lets through, commit_subject builds; and the reverse."""
    try:
        ImplementationReport.model_validate(
            {"outcome": "implemented", "summary": "done", "commit_subject": text}
        )
        schema_ok = True
    except ValidationError:
        schema_ok = False
    try:
        commit_subject(KEY, text)
        delivery_ok = True
    except DeliveryError:
        delivery_ok = False
    assert schema_ok == delivery_ok == (text in SPECIFIC)


@pytest.mark.parametrize(
    "hostile",
    [
        "fix bug\n\nSigned-off-by: Eve <e@x.invalid>",
        "fix\r\nCo-authored-by: Eve <e@x.invalid>\x00\x1b[31m",
        "line one\nline two",
    ],
)
def test_newlines_and_control_characters_never_reach_the_subject(hostile: str) -> None:
    subject = commit_subject(KEY, hostile)
    assert "\n" not in subject and "\r" not in subject and "\x00" not in subject
    assert "\x1b" not in subject and subject.startswith("ADLC-22 : ")


def test_a_trailer_lookalike_stays_inside_the_one_line_subject() -> None:
    message = commit_message(
        issue_key=KEY, attempt_number=1, base_commit_sha="c" * 40, plan_sha256="a" * 64,
        changeset_sha256="b" * 64, validation_report_sha256="d" * 64,
        suggested_subject="changed x\n\nSigned-off-by: Eve",
    )  # fmt: skip
    lines = message.split("\n")
    assert lines[0].startswith("ADLC-22 : changed x Signed-off-by") and lines[1] == ""
    assert not any(line.startswith("Signed-off-by") for line in lines)  # never a trailer line


def test_the_subject_is_at_most_72_characters_cut_at_a_word() -> None:
    subject = commit_subject(KEY, "rename " + "alpha " * 30)
    assert len(subject) <= 72 and subject.startswith("ADLC-22 : rename alpha")
    assert not subject.endswith(" ") and not subject.endswith("alph")
    assert len(commit_subject(KEY, "x" * 200)) == 72  # no space: a hard cut


@pytest.mark.parametrize(
    "echoed", ["ADLC-22 : renamed x", "[ADLC-22] renamed x", "adlc-22: renamed x"]
)
def test_a_key_prefix_repeated_by_the_model_is_stripped(echoed: str) -> None:
    assert commit_subject(KEY, echoed) == "ADLC-22 : renamed x"


def test_a_key_or_bracket_prefix_is_stripped_whole_not_partly() -> None:
    assert commit_subject(KEY, "ADLC-221 fix overflow") == "ADLC-22 : fix overflow"
    assert (
        commit_subject("KAN-1", "[auth] KAN-12: handled in loader") == "KAN-1 : handled in loader"
    )
    assert commit_subject(KEY, "ADLC-22x fix overflow") == "ADLC-22 : ADLC-22x fix overflow"


def test_a_key_echo_hiding_generic_text_is_an_error() -> None:
    with pytest.raises(DeliveryError, match="commit_subject_unavailable"):
        commit_subject(KEY, "ADLC-22 : update code")


def test_a_trailing_period_is_dropped() -> None:
    assert commit_subject(KEY, "renamed x.") == "ADLC-22 : renamed x"


_GENERIC = ("implement Jira issue", "ADLC change", "(attempt", "review revision")


@pytest.mark.parametrize(
    ("key", "attempt", "revision", "suggested", "expected"),
    [
        ("SHOP-1", 1, None, "renamed x", "renamed x"),  # first attempt
        ("SHOP-1", 2, None, "changed auth", "changed auth"),  # retry
        ("SHOP-1", 3, 1, "fixed load_user per review", "fixed load_user per review"),  # revision
        ("API-7", 1, None, "add svc/api.py", "add svc/api.py"),  # multi-repo: own key
        ("SDK-9", 1, None, "added client call", "added client call"),
    ],
)
def test_every_delivery_path_uses_the_agents_text(
    key: str, attempt: int, revision: int | None, suggested: str, expected: str
) -> None:
    message = commit_message(
        issue_key=key, attempt_number=attempt, base_commit_sha="c" * 40, plan_sha256="a" * 64,
        changeset_sha256="b" * 64, validation_report_sha256="d" * 64,
        revision_number=revision, suggested_subject=suggested,
    )  # fmt: skip
    subject = message.split("\n")[0]
    title = pull_request_title(key, message)
    assert title == subject == f"{key} : {expected}"
    assert not any(g in subject for g in _GENERIC)


def _message(**more: Any) -> str:
    return commit_message(
        issue_key=KEY, attempt_number=2, base_commit_sha="c" * 40, plan_sha256="a" * 64,
        changeset_sha256="b" * 64, validation_report_sha256="d" * 64,
        suggested_subject="renamed x", **more,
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
