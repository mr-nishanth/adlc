"""Commit messages: the subject says what changed (the agent's one-line description, structurally
sanitised, or a deterministic one built from the changed files); the body holds verified
identifiers and hashes (branch names: domain/repositories/branch.py).

The subject is NOT secret-scanned (owner decision, 2026-12-14); it is only reduced to one safe
line. The Jira key prefix is always built here, never taken from the model."""

import re
import unicodedata
from collections.abc import Sequence

from ai_code_change_agent.application.delivery.errors import DeliveryError

MAX_SUBJECT = 72
SEPARATOR = " : "
_VERBS = {"create": "add", "modify": "update", "delete": "remove"}
# "Signed-off-by: x", "Co-authored-by: x", "Fixes: x": text that git reads as a trailer
_TRAILER = re.compile(r"^[A-Za-z][A-Za-z0-9]*(?:-[A-Za-z0-9]+)+\s*:")


def _one_line(text: str) -> str:
    """One line: control characters (newlines included) become spaces, whitespace collapses."""
    kept = "".join(" " if unicodedata.category(ch).startswith("C") else ch for ch in text)
    return re.sub(r"\s+", " ", kept).strip()


def _described(issue_key: str, suggested: str) -> str:
    """The agent's description with a repeated key or bracket prefix and a trailing period removed;
    empty when nothing usable is left (a trailer look-alike is refused)."""
    text = _one_line(suggested)
    while True:
        stripped = re.sub(
            rf"^(?:\[[^\]]{{0,40}}\]|{re.escape(issue_key)})\s*[:\-]?\s*", "", text, flags=re.I
        )
        if stripped == text:
            break
        text = stripped
    text = text.rstrip(" .")
    return "" if _TRAILER.match(text) else text


def _fallback(changes: Sequence[tuple[str, str]], room: int) -> str:
    """ "update a.py", "add a.py and 2 other files": from the changeset alone, so never generic."""
    ordered = sorted((_one_line(path), op) for path, op in changes)
    if not ordered:
        raise DeliveryError("commit_subject_unavailable")  # never a made-up description
    path, op = ordered[0]
    verb = _VERBS.get(op, "update")
    others = len(ordered) - 1
    tail = "" if not others else f" and {others} other file{'s' if others > 1 else ''}"
    for name in (path, path.rsplit("/", 1)[-1]):
        if len(f"{verb} {name}{tail}") <= room:
            return f"{verb} {name}{tail}"
    return f"{verb} {path.rsplit('/', 1)[-1]}{tail}"


def commit_subject(
    issue_key: str, suggested: str | None, changes: Sequence[tuple[str, str]]
) -> str:
    """ "<KEY> : <what changed>", one line of at most 72 characters (cut at a word boundary).
    `changes` are (path, operation) pairs: the fallback for an empty or unusable description."""
    prefix = f"{issue_key}{SEPARATOR}"
    room = MAX_SUBJECT - len(prefix)
    text = _described(issue_key, suggested or "") or _fallback(changes, room)
    if len(text) > room:
        cut = text[:room]
        text = (cut.rsplit(" ", 1)[0] if " " in cut and text[room] != " " else cut).rstrip(" .")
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
    suggested_subject: str | None = None,
    changes: Sequence[tuple[str, str]] = (),
) -> str:
    """The subject describes the change (`commit_subject`); the body carries the attempt and
    revision numbers and the hashes. A commit made without running tests says so (a revision
    cannot rewrite its pull request's body)."""
    revision = f"Review-Revision: {revision_number}\n" if revision_number else ""
    untested = "" if tests_run else "Tests: not run\n"
    return (
        f"{commit_subject(issue_key, suggested_subject, changes)}\n\n"
        f"Attempt: {attempt_number}\n"
        f"{revision}"
        f"Base-Commit: {base_commit_sha}\n"
        f"Plan-SHA256: {plan_sha256}\n"
        f"Changeset-SHA256: {changeset_sha256}\n"
        f"Validation-Report-SHA256: {validation_report_sha256}\n"
        f"{untested}"
    )
