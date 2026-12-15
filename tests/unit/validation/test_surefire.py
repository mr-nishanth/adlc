"""The Surefire report reader: counts, passed classes, freshness, and the refusals (DOCTYPE, size,
count, malformed, inconsistent) that make a summary invalid, never a pass."""

import hashlib

import pytest

from ai_code_change_agent.application.workspaces.models import TreeEntry
from ai_code_change_agent.validation.surefire import (
    MAX_REPORT_BYTES,
    MAX_REPORT_FILES,
    MAX_REPORTS_TOTAL_BYTES,
    class_source_path,
    fresh_reports,
    limit_exceeded,
    summarise,
)

REPORT = "target/surefire-reports/TEST-adlc.CalculatorTest.xml"


def suite(*cases: str, tests: int | None = None, failures: int = 0, errors: int = 0,
          skipped: int = 0, name: str = "adlc.CalculatorTest") -> bytes:  # fmt: skip
    total = len(cases) if tests is None else tests
    body = "".join(cases)
    return (
        f'<?xml version="1.0" encoding="UTF-8"?><testsuite name="{name}" time="0.1" '
        f'tests="{total}" errors="{errors}" skipped="{skipped}" failures="{failures}">'
        f"<properties><property name='k' value='v'/></properties>{body}</testsuite>"
    ).encode()


def case(name: str, kind: str = "", classname: str = "adlc.CalculatorTest") -> str:
    inner = {"": "", "failure": '<failure message="m"/>', "error": '<error message="m"/>',
             "skipped": '<skipped message="m"/>'}[kind]  # fmt: skip
    return f'<testcase name="{name}" classname="{classname}" time="0.0">{inner}</testcase>'


def entry(path: str, data: bytes) -> TreeEntry:
    return TreeEntry(path, len(data), hashlib.sha256(data).hexdigest())


def test_a_clean_report_is_parsed_into_counts_and_a_passed_class() -> None:
    summary = summarise({REPORT: suite(case("a"), case("b"))})
    assert summary.state == "parsed" and summary.detail is None
    assert (summary.tests, summary.failures, summary.errors, summary.skipped) == (2, 0, 0, 0)
    assert summary.passed == 2 and summary.reports == 1
    assert summary.passed_classes == {"adlc.CalculatorTest"}
    assert summary.test_files["src/test/java/adlc/CalculatorTest.java"].passed == 2


def test_skipped_failed_and_errored_tests_are_never_passed() -> None:
    data = suite(
        case("ok"), case("s", "skipped"), case("f", "failure"), case("e", "error"),
        failures=1, errors=1, skipped=1,
    )  # fmt: skip
    summary = summarise({REPORT: data})
    assert (summary.tests, summary.failures, summary.errors, summary.skipped) == (4, 1, 1, 1)
    assert summary.passed == 1
    assert summary.test_files["src/test/java/adlc/CalculatorTest.java"].tests == 4


def test_an_all_skipped_report_has_no_passed_test_and_no_passed_class() -> None:
    summary = summarise({REPORT: suite(case("s", "skipped"), skipped=1)})
    assert summary.state == "parsed" and summary.passed == 0
    assert summary.passed_classes == frozenset()


def test_no_report_is_none_and_zero_tests_is_parsed_with_zero() -> None:
    assert summarise({}).state == "none"
    empty = summarise({REPORT: suite()})
    assert empty.state == "parsed" and empty.tests == 0


def test_a_multi_module_reactor_maps_each_class_to_its_module_source() -> None:
    files = {
        "a/target/surefire-reports/TEST-p.ATest.xml": suite(case("t", classname="p.ATest")),
        "b/c/target/surefire-reports/TEST-q.BTest.xml": suite(case("t", classname="q.BTest")),
    }
    summary = summarise(files)
    assert summary.reports == 2 and summary.tests == 2
    assert set(summary.test_files) == {
        "a/src/test/java/p/ATest.java",
        "b/c/src/test/java/q/BTest.java",
    }


def test_a_nested_class_maps_to_its_outer_source_file() -> None:
    assert class_source_path(None, "p.Outer$Inner") == "src/test/java/p/Outer.java"
    assert class_source_path("m", "p.Outer") == "m/src/test/java/p/Outer.java"


def test_the_digest_is_stable_and_depends_on_every_byte_and_path() -> None:
    one = summarise({REPORT: suite(case("a"))})
    again = summarise({REPORT: suite(case("a"))})
    other = summarise({REPORT: suite(case("b"))})
    moved = summarise({"m/" + REPORT: suite(case("a"))})
    assert one.frame_sha256 == again.frame_sha256
    assert len({one.frame_sha256, other.frame_sha256, moved.frame_sha256}) == 3


@pytest.mark.parametrize(
    "data",
    [
        b'<!DOCTYPE testsuite [<!ENTITY a "x">]>' + suite(case("a")),
        b"<!doctype testsuite>" + suite(case("a")),
        b'<!Entity a "x">' + suite(case("a")),
    ],
    ids=["doctype-entity", "lowercase-doctype", "entity-only"],
)
def test_a_doctype_or_entity_makes_the_summary_invalid(data: bytes) -> None:
    summary = summarise({REPORT: data})
    assert summary.state == "invalid" and summary.detail == "report_doctype"


@pytest.mark.parametrize(
    ("data", "detail"),
    [
        (b"not xml at all", "report_malformed"),
        (b"<testsuite", "report_malformed"),
        (b"<other tests='1'/>", "report_malformed"),
        (b"<testsuite tests='x' failures='0' errors='0' skipped='0'/>", "report_malformed"),
        (b"<testsuite tests='1' failures='0' errors='0'/>", "report_malformed"),
        ("<testsuite tests='0' failures='0' errors='0' skipped='0'/>".encode("utf-16"),
         "report_malformed"),
        (b"x" * (MAX_REPORT_BYTES + 1), "report_too_large"),
        (suite(case("a"), tests=5), "report_inconsistent"),
        (suite(case("a"), failures=1), "report_inconsistent"),
        (suite(case("f", "failure")), "report_inconsistent"),
        (suite(case("a", classname="not a class!")), "report_malformed"),
    ],
    ids=["text", "truncated", "wrong-root", "bad-count", "missing-count", "utf16", "oversized",
         "tests-claims-more", "failure-claimed", "failure-unclaimed", "bad-classname"],
)  # fmt: skip
def test_an_untrustworthy_report_makes_the_whole_summary_invalid(data: bytes, detail: str) -> None:
    good = "a/target/surefire-reports/TEST-p.ATest.xml"
    summary = summarise({good: suite(case("t", classname="p.ATest")), REPORT: data})
    assert summary.state == "invalid" and summary.detail == detail
    assert summary.tests == 0 and summary.frame_sha256 is None


def test_too_many_files_or_too_many_bytes_are_invalid() -> None:
    many = {
        f"m{i}/target/surefire-reports/TEST-p.T{i}.xml": b"" for i in range(MAX_REPORT_FILES + 1)
    }
    assert summarise(many).detail == "too_many_reports"
    big = {
        f"m{i}/target/surefire-reports/TEST-p.T{i}.xml": b"x" * MAX_REPORT_BYTES
        for i in range(MAX_REPORTS_TOTAL_BYTES // MAX_REPORT_BYTES + 1)
    }
    assert summarise(big).detail == "reports_too_large"


def test_limits_are_checked_from_the_listing_before_anything_is_read() -> None:
    ok = [entry(REPORT, suite(case("a")))]
    assert limit_exceeded(ok) is None
    assert limit_exceeded([TreeEntry(REPORT, MAX_REPORT_BYTES + 1, "0" * 64)]) == "report_too_large"
    assert limit_exceeded([ok[0]] * (MAX_REPORT_FILES + 1)) == "too_many_reports"
    sizes = [TreeEntry(f"m{i}/{REPORT}", MAX_REPORT_BYTES, "0" * 64) for i in range(17)]
    assert limit_exceeded(sizes) == "reports_too_large"


def test_a_report_that_existed_unchanged_before_the_run_is_stale() -> None:
    stale = entry(REPORT, suite(case("old")))
    rewritten = entry("b/" + REPORT, suite(case("new")))
    created = entry("c/" + REPORT, suite(case("new")))
    before = [stale, entry("b/" + REPORT, suite(case("older"))), entry("src/A.java", b"x")]
    after = [
        stale,
        rewritten,
        created,
        entry("src/A.java", b"x"),
        entry("target/other.xml", b"<a/>"),
    ]
    assert [e.path for e in fresh_reports(before, after)] == ["b/" + REPORT, "c/" + REPORT]


def test_only_surefire_report_files_are_considered() -> None:
    names = [
        "target/surefire-reports/TEST-a.B.xml",
        "target/surefire-reports/a.B.txt",
        "target/failsafe-reports/TEST-a.B.xml",
        "target/surefire-reports/sub/TEST-a.B.xml",
        "src/test/resources/target/surefire-reports/TEST-a.B.xml",
    ]
    fresh = fresh_reports([], [entry(n, b"<testsuite/>") for n in names])
    assert [e.path for e in fresh] == [
        "src/test/resources/target/surefire-reports/TEST-a.B.xml",
        "target/surefire-reports/TEST-a.B.xml",
    ]
