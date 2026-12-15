"""Surefire reports of a validated work tree: the Java run's own account of its tests.

`mvn test` writes one `TEST-<class>.xml` per test class under `<module>/target/surefire-reports`.
This module turns the reports a run produced into one frozen summary: the counts, which test
source files had which tests pass, and a digest of exactly the reports read. Pure: no I/O, the
caller lists and reads the files through the workspace runtime.

Trust: the reports are written by the process under test into the repository-writable tree, so they
are self-reported by the run, the same trust level as the in-process pytest plugin
(docs/SECURITY.md).
They are parsed defensively: a report that declares a DOCTYPE or an entity is refused (stdlib
expat never fetches external entities, but nested entity expansion is never read), the number of
files and the bytes of one file and of all of them are capped, and a report that is unreadable,
oversized, malformed or inconsistent with its own test cases makes the whole summary `invalid`,
which is never a pass. Nothing of a report except attribute values and test case names is used:
`<properties>`, output and stack traces are never read into a result.

A report counts only when this run wrote it: `fresh_reports` drops every report path that already
existed before the run with exactly the same bytes (a stale or committed report is never evidence).
"""

import hashlib
import re
from collections.abc import Iterable, Mapping
from dataclasses import dataclass, field
from typing import Literal
from xml.etree import ElementTree

from ai_code_change_agent.application.workspaces.models import TreeEntry

MAX_REPORT_FILES = 500
MAX_REPORT_BYTES = 1024 * 1024  # one file
MAX_REPORTS_TOTAL_BYTES = 16 * 1024 * 1024
# <module>/target/surefire-reports/TEST-<class>.xml, any module depth (a reactor has several)
REPORT_PATH = re.compile(r"(?:(?P<module>.*)/)?target/surefire-reports/TEST-[^/]+\.xml")
_DOCTYPE = (b"<!doctype", b"<!entity")
_COUNT = re.compile(r"\d{1,9}")
_CLASSNAME = re.compile(r"[^\W\d][\w$]*(?:\.[^\W\d][\w$]*)*")
TEST_SOURCE_ROOT = "src/test/java"


@dataclass(frozen=True)
class ClassCounts:
    """The tests of one test source file: how many ran (any outcome) and how many passed."""

    tests: int
    passed: int


@dataclass(frozen=True)
class SurefireSummary:
    """`none`: no fresh report; `parsed`: every fresh report read and consistent; `invalid`:
    something could not be trusted (`detail` is a fixed code), and no count is meaningful."""

    state: Literal["none", "parsed", "invalid"]
    detail: str | None = None
    tests: int = 0
    failures: int = 0
    errors: int = 0
    skipped: int = 0
    test_files: Mapping[str, ClassCounts] = field(default_factory=dict)  # by test source path
    passed_classes: frozenset[str] = frozenset()  # fully qualified, with a test that passed
    reports: int = 0
    frame_sha256: str | None = None  # sha256 over the sorted (path, sha256(bytes)) of the reports

    @property
    def passed(self) -> int:
        """Tests that ran and passed; a skipped test is never one."""
        return self.tests - self.failures - self.errors - self.skipped


def _invalid(detail: str) -> SurefireSummary:
    return SurefireSummary("invalid", detail)


def fresh_reports(before: Iterable[TreeEntry], after: Iterable[TreeEntry]) -> list[TreeEntry]:
    """The report files of `after` this run wrote: a path that held a report with the same bytes
    before the run is stale (committed or left by an earlier run) and is dropped."""
    old = {e.path: e.sha256 for e in before if REPORT_PATH.fullmatch(e.path)}
    return sorted(
        (e for e in after if REPORT_PATH.fullmatch(e.path) and old.get(e.path) != e.sha256),
        key=lambda e: e.path,
    )


def limit_exceeded(entries: list[TreeEntry]) -> str | None:
    """A fixed code when there are more reports, or bigger ones, than are read; else None."""
    if len(entries) > MAX_REPORT_FILES:
        return "too_many_reports"
    if any(e.size > MAX_REPORT_BYTES for e in entries):
        return "report_too_large"
    if sum(e.size for e in entries) > MAX_REPORTS_TOTAL_BYTES:
        return "reports_too_large"
    return None


def class_source_path(module: str | None, classname: str) -> str:
    """The source file of a test class by Maven's layout; a nested class maps to its outer file."""
    outer = classname.split("$", 1)[0]
    prefix = f"{module}/" if module else ""
    return f"{prefix}{TEST_SOURCE_ROOT}/{outer.replace('.', '/')}.java"


def _count(value: str | None) -> int | None:
    return int(value) if value is not None and _COUNT.fullmatch(value) else None


@dataclass
class _Totals:
    tests: int = 0
    failures: int = 0
    errors: int = 0
    skipped: int = 0
    files: dict[str, list[int]] = field(default_factory=dict)  # path -> [tests, passed]
    passed_classes: set[str] = field(default_factory=set)


def _read_suite(path: str, data: bytes, totals: _Totals) -> str | None:
    """Add one report to `totals`; a fixed code when it cannot be trusted."""
    if len(data) > MAX_REPORT_BYTES:
        return "report_too_large"
    if b"\x00" in data:  # a wide encoding would hide the markers below
        return "report_malformed"
    lowered = data.lower()
    if any(marker in lowered for marker in _DOCTYPE):
        return "report_doctype"
    try:
        root = ElementTree.fromstring(data)  # noqa: S314 - DOCTYPE and ENTITY refused above
    except ElementTree.ParseError:
        return "report_malformed"
    if root.tag != "testsuite":
        return "report_malformed"
    declared = [_count(root.get(a)) for a in ("tests", "failures", "errors", "skipped")]
    if None in declared:
        return "report_malformed"
    module = REPORT_PATH.fullmatch(path)
    module_dir = module.group("module") if module else None
    cases = root.findall("testcase")
    failures = errors = skipped = 0
    for case in cases:
        classname = case.get("classname") or root.get("name") or ""
        if not _CLASSNAME.fullmatch(classname):
            return "report_malformed"
        if case.find("failure") is not None:
            failures += 1
            outcome = "failed"
        elif case.find("error") is not None:
            errors += 1
            outcome = "failed"
        elif case.find("skipped") is not None:
            skipped += 1
            outcome = "skipped"
        else:
            outcome = "passed"
        counts = totals.files.setdefault(class_source_path(module_dir, classname), [0, 0])
        counts[0] += 1
        if outcome == "passed":
            counts[1] += 1
            totals.passed_classes.add(classname)
    if declared != [
        len(cases),
        failures,
        errors,
        skipped,
    ]:  # the attributes claim what is not there
        return "report_inconsistent"
    totals.tests += len(cases)
    totals.failures += failures
    totals.errors += errors
    totals.skipped += skipped
    return None


def summarise(files: Mapping[str, bytes]) -> SurefireSummary:
    """The summary of the fresh reports (path -> bytes). No report at all: `none`."""
    if not files:
        return SurefireSummary("none")
    if len(files) > MAX_REPORT_FILES:
        return _invalid("too_many_reports")
    if sum(len(d) for d in files.values()) > MAX_REPORTS_TOTAL_BYTES:
        return _invalid("reports_too_large")
    totals = _Totals()
    digest = hashlib.sha256()
    for path in sorted(files):
        if (problem := _read_suite(path, files[path], totals)) is not None:
            return _invalid(problem)
        digest.update(f"{path}\0{hashlib.sha256(files[path]).hexdigest()}\n".encode())
    return SurefireSummary(
        "parsed",
        None,
        totals.tests,
        totals.failures,
        totals.errors,
        totals.skipped,
        {p: ClassCounts(t, ok) for p, (t, ok) in totals.files.items()},
        frozenset(totals.passed_classes),
        len(files),
        digest.hexdigest(),
    )
