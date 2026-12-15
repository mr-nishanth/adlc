"""Commit messages: the subject says what changed (the agent's own validated one-line description,
structurally sanitised, never a made-up text); the body holds verified identifiers and hashes
(branch names: domain/repositories/branch.py).

The subject is NOT secret-scanned (owner decision, 2026-12-14); it is only reduced to one safe
line. The Jira key prefix is always built here, never taken from the model."""

import re
import unicodedata

from ai_code_change_agent.application.delivery.errors import (
    COMMIT_SUBJECT_UNAVAILABLE,
    DeliveryError,
)

MAX_SUBJECT = 72
SEPARATOR = " : "
# Words that say nothing about what changed ("update code", "fix bugs", "address review
# comments", "made changes"): filler, change verbs and their vague objects. A description is
# specific only when another word of at least two characters remains.
GENERIC_WORDS = frozenset(
    {
        *("a", "an", "and", "as", "for", "in", "it", "of", "on", "the", "this", "that", "to"),
        *("some", "various", "minor", "small", "new", "per", "wip", "misc", "stuff", "things"),
        *("add", "added", "remove", "removed", "update", "updated", "change", "changed"),
        *("changes", "fix", "fixed", "implement", "implemented", "modify", "modified"),
        *("improve", "improvements", "refactor", "cleanup", "work", "make", "made", "apply"),
        *("applied", "address", "addressed", "fixes", "updates", "tweaks", "edits", "progress"),
        *("issue", "jira", "code", "file", "files", "task", "story", "ticket"),
        *("bug", "bugs", "problem", "problems", "review", "comments", "feedback", "logic"),
        *("feature", "features", "implementation", "general", "adjustments", "misc"),
    }
)
NOT_SPECIFIC = (
    "commit_subject must name what changed (function/class/file/behaviour), e.g. 'changed "
    "method name from load_ro to load_arc_ro'; generic text like 'update code' is rejected"
)


_KEY = re.compile(r"[a-z][a-z0-9_]+-\d+", re.I)  # a Jira-key-shaped token: ADLC-22


def is_specific(text: str) -> bool:
    """Whether a description names something once sanitised exactly as the commit subject is
    (`described`): a word of 2+ characters that is neither generic nor a Jira key. The one rule
    for the report schema (the agent retries) and for delivery."""
    words = re.findall(r"[a-z0-9_]+(?:[.\-][a-z0-9_]+)*", described(text).casefold())
    return any(
        len(word) >= 2 and word not in GENERIC_WORDS and not _KEY.fullmatch(word) for word in words
    )


def _one_line(text: str) -> str:
    """One line: control characters (newlines included) become spaces, whitespace collapses."""
    kept = "".join(" " if unicodedata.category(ch).startswith("C") else ch for ch in text)
    return re.sub(r"\s+", " ", kept).strip()


def described(suggested: str) -> str:
    """The agent's description as one line, with leading `[...]` and Jira-key prefixes (the
    platform builds the key prefix itself) and a trailing period removed."""
    text = _one_line(suggested)
    while True:
        stripped = re.sub(
            r"^(?:\[[^\]]{0,40}\]|[a-z][a-z0-9_]+-\d+(?![a-z0-9]))\s*[:\-]?\s*",
            "",
            text,
            flags=re.I,
        )
        if stripped == text:
            break
        text = stripped
    return text.rstrip(" .")


def commit_subject(issue_key: str, suggested: str) -> str:
    """ "<KEY> : <what changed>", one line of at most 72 characters (cut at a word boundary).
    A description that is empty or generic once sanitised is an error, never replaced by text
    made up here."""
    text = described(suggested)
    prefix = f"{issue_key}{SEPARATOR}"
    room = MAX_SUBJECT - len(prefix)
    if len(text) > room:
        cut = text[:room]
        text = (cut.rsplit(" ", 1)[0] if " " in cut and text[room] != " " else cut).rstrip(" .")
    if not is_specific(text):
        raise DeliveryError(COMMIT_SUBJECT_UNAVAILABLE)
    return prefix + text


def commit_message(
    *,
    issue_key: str,
    attempt_number: int,
    base_commit_sha: str,
    plan_sha256: str,
    changeset_sha256: str,
    validation_report_sha256: str,
    revision_number: int | None = None,
    tests_run: bool = True,
    suggested_subject: str,
) -> str:
    """The subject describes the change (`commit_subject`); the body carries the attempt and
    revision numbers and the hashes. A commit made without running tests says so (a revision
    cannot rewrite its pull request's body)."""
    revision = f"Review-Revision: {revision_number}\n" if revision_number else ""
    untested = "" if tests_run else "Tests: not run\n"
    return (
        f"{commit_subject(issue_key, suggested_subject)}\n\n"
        f"Attempt: {attempt_number}\n"
        f"{revision}"
        f"Base-Commit: {base_commit_sha}\n"
        f"Plan-SHA256: {plan_sha256}\n"
        f"Changeset-SHA256: {changeset_sha256}\n"
        f"Validation-Report-SHA256: {validation_report_sha256}\n"
        f"{untested}"
    )
