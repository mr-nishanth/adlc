"""Java source coverage: a changed .java source counts only when a test that PASSED mentions its
class name; what is exempt, what is unsupported, and the engine wiring (never the Python walker)."""

from collections.abc import Mapping
from pathlib import Path

import pytest

from ai_code_change_agent.application.workspaces.models import ChangeOp, FileChange
from ai_code_change_agent.validation import source_coverage
from ai_code_change_agent.validation.java_checks import JAVA_CHECKS, JavaChecks
from ai_code_change_agent.validation.java_coverage import JavaEvidence, evaluate
from ai_code_change_agent.validation.schemas import (
    CheckKind,
    CheckRecord,
    CheckStatus,
    ValidationReport,
)
from tests.unit.validation.test_java_checks import (
    CALC_REPORT,
    FILES,
    MAIN,
    MAIN_PATH,
    TEST_PATH,
    Answer,
    Maven,
    validate,
)
from tests.unit.validation.test_surefire import case, suite

P, B, S = CheckStatus.PASSED, CheckStatus.BLOCKED, CheckStatus.SKIPPED
CALC_TEST = (
    b"package adlc;\nclass CalculatorTest { @Test void adds() { new Calculator().add(1, 2); } }\n"
)
OTHER = "src/main/java/adlc/Other.java"


def change(path: str, op: ChangeOp = ChangeOp.MODIFY, content: bytes = b"x\n") -> FileChange:
    return FileChange(path, op, None if op is ChangeOp.DELETE else content)


def evidence(
    sources: Mapping[str, bytes | str] | None = None, passed: tuple[str, ...] = (TEST_PATH,)
) -> JavaEvidence:
    texts = {p: (v if isinstance(v, str) else v.decode()) for p, v in (sources or {}).items()}
    return JavaEvidence(frozenset({"adlc.CalculatorTest"}), frozenset(passed), texts)


def judge(changes: list[FileChange], ev: JavaEvidence | None) -> CheckRecord:
    return evaluate(changes, ev)


# ----- the rule -------------------------------------------------------------------------------


def test_a_source_a_passed_test_names_is_covered() -> None:
    record = judge([change(MAIN_PATH)], evidence({TEST_PATH: CALC_TEST}))
    assert (record.kind, record.status, record.mandatory) == (CheckKind.SOURCE_COVERAGE, P, True)


def test_a_source_no_passed_test_names_is_blocked_unvalidated() -> None:
    record = judge([change(OTHER)], evidence({TEST_PATH: CALC_TEST}))
    assert (record.status, record.reason_code) == (B, "source_change_unvalidated")
    assert record.detail is not None and OTHER in record.detail


def test_a_name_inside_another_word_is_not_a_mention() -> None:
    text = "class CalculatorTest { void t() { new CalculatorFactory(); int Calculators; } }"
    record = judge([change(MAIN_PATH)], evidence({TEST_PATH: text}))
    assert record.status is B


@pytest.mark.parametrize(
    "text",
    [
        "// Calculator is tested elsewhere\nclass T {}",
        "/* Calculator\n   is tested */ class T {}",
        "class T { } // new Calculator()",
    ],
)
def test_a_name_only_in_a_comment_is_not_a_mention(text: str) -> None:
    assert judge([change(MAIN_PATH)], evidence({TEST_PATH: text})).status is B


@pytest.mark.parametrize(
    "text",
    ["Calculator c;", "new Calculator()", "Calculator.add(1)", "<Calculator>", "Calculator::add"],
)
def test_whole_word_mentions_count(text: str) -> None:
    assert judge([change(MAIN_PATH)], evidence({TEST_PATH: f"class T {{ {text} }}"})).status is P


def test_a_test_that_did_not_pass_is_not_a_witness() -> None:
    sources: dict[str, bytes | str] = {
        TEST_PATH: CALC_TEST,
        "src/test/java/adlc/OtherTest.java": "Calculator c;",
    }
    record = judge(
        [change(MAIN_PATH)], evidence(sources, passed=("src/test/java/adlc/OtherTest.java",))
    )
    assert record.status is P  # the passed one mentions it
    assert judge([change(MAIN_PATH)], evidence({TEST_PATH: CALC_TEST}, passed=())).status is B


def test_a_passed_test_file_whose_text_was_not_read_is_not_a_witness() -> None:
    assert judge([change(MAIN_PATH)], evidence({})).status is B


def test_a_test_in_another_module_counts() -> None:
    path = "mod/src/test/java/adlc/CalculatorTest.java"
    record = judge([change(MAIN_PATH)], evidence({path: CALC_TEST}, passed=(path,)))
    assert record.status is P


def test_no_evidence_means_not_evaluated_exactly_as_python() -> None:
    record = judge([change(MAIN_PATH)], None)
    python = source_coverage.evaluate([change("app/greeting.py")], None)
    assert (record.status, record.detail, record.reason_code) == (
        python.status,
        python.detail,
        python.reason_code,
    )
    assert record.status is S and record.kind is python.kind and record.mandatory is True


def test_several_sources_all_need_a_witness() -> None:
    record = judge([change(MAIN_PATH), change(OTHER)], evidence({TEST_PATH: CALC_TEST}))
    assert record.status is B and record.detail is not None and OTHER in record.detail
    assert MAIN_PATH not in record.detail


# ----- what needs nothing ------------------------------------------------------------------


@pytest.mark.parametrize(
    "path",
    [
        "src/test/java/adlc/CalculatorTest.java",
        "src/test/java/adlc/Helper.java",
        "src/test/resources/data.json",
        "src/main/resources/application.properties",
        "mod/src/main/resources/db/migration/V1__x.sql",
        "README.md",
        "docs/guide.rst",
        "data/rates.csv",
        "config/app.yaml",
        "LICENSE",
        "src/main/java/adlc/package-info.java",
        "src/main/java/module-info.java",
    ],
)
def test_test_files_resources_docs_and_data_need_no_witness(path: str) -> None:
    for op in (ChangeOp.CREATE, ChangeOp.MODIFY, ChangeOp.DELETE):
        assert judge([change(path, op)], evidence({})).status is P
        assert judge([change(path, op)], None).status is P


def test_a_deleted_java_source_is_exempt_like_a_deletion_is_for_the_compile_to_judge() -> None:
    assert judge([change(MAIN_PATH, ChangeOp.DELETE)], evidence({})).status is P
    assert judge([change(MAIN_PATH, ChangeOp.DELETE)], None).status is P


def test_the_exempt_lists_are_the_shared_ones() -> None:
    from ai_code_change_agent.validation import java_coverage

    assert not hasattr(java_coverage, "EXEMPT_SUFFIXES")  # no copy of the lists
    assert judge([change("a/b.csv"), change("c/NOTICE")], evidence({})).status is P


# ----- what cannot be validated -----------------------------------------------------------------


@pytest.mark.parametrize(
    "path",
    [
        "pom.xml",
        "mod/pom.xml",
        "mvnw",
        "src/main/kotlin/adlc/Main.kt",
        "scripts/build.sh",
        "src/main/webapp/app.js",
        "src/main/java/adlc/Calculator.groovy",
        "build.gradle",
        "src/main/java/adlc/Thing.scala",
    ],
)
def test_other_code_and_build_files_are_unsupported_whatever_the_tests_did(path: str) -> None:
    for ev in (None, evidence({TEST_PATH: CALC_TEST})):
        record = judge([change(MAIN_PATH), change(path)], ev)
        assert (record.status, record.reason_code) == (B, "unsupported_source_technology")
        assert record.detail is not None and path in record.detail


async def test_the_toolchain_delegates_to_the_pure_check() -> None:
    record = await JAVA_CHECKS.coverage((change(MAIN_PATH),), evidence({TEST_PATH: CALC_TEST}))
    assert record.status is P
    assert (await JavaChecks().coverage((change(MAIN_PATH),), None)).status is S
    assert (await JavaChecks().coverage((change("pom.xml"),), None)).status is B


# ----- through the engine and the work tree ---------------------------------------------------

LINKED = {**FILES, TEST_PATH: CALC_TEST}


def _coverage(report: ValidationReport) -> CheckRecord:
    return next(c for c in report.checks if c.kind is CheckKind.SOURCE_COVERAGE)


async def test_a_modified_source_named_by_a_passed_test_is_deliverable(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    def never(*_a: object, **_k: object) -> None:
        raise AssertionError("the Python import walker ran for a Java change")

    monkeypatch.setattr(source_coverage, "evaluate", never)
    report, _, _ = await validate(tmp_path, (MAIN,), files=LINKED, real_coverage=True)
    assert _coverage(report).status is P
    assert report.decision.value == "PASSED"


async def test_a_source_no_passed_test_names_blocks_the_report(tmp_path: Path) -> None:
    other = change(OTHER, content=b"package adlc;\npublic class Other { int x; }\n")
    report, _, _ = await validate(
        tmp_path, (other,), Maven(other), files=LINKED, real_coverage=True
    )
    record = _coverage(report)
    assert (record.status, record.reason_code) == (B, "source_change_unvalidated")
    assert report.decision.value == "BLOCKED"


async def test_a_test_that_mentions_the_class_but_failed_is_no_witness(tmp_path: Path) -> None:
    answer = Answer(1, b"[ERROR] x\n", {CALC_REPORT: suite(case("adds", "failure"), failures=1)})
    failing = Maven(MAIN, after__test=answer)
    report, _, _ = await validate(tmp_path, (MAIN,), failing, files=LINKED, real_coverage=True)
    assert _coverage(report).status is S  # not evaluated: the required tests did not pass
    assert report.decision.value == "FAILED"


async def test_a_pom_xml_the_plan_names_reaches_coverage_and_is_unsupported(tmp_path: Path) -> None:
    pom = change("pom.xml", content=b"<project><!-- v2 --></project>\n")
    report, _, _ = await validate(
        tmp_path, (pom,), Maven(pom), files=LINKED, real_coverage=True, name="listed"
    )
    record = _coverage(report)
    assert (record.status, record.reason_code) == (B, "unsupported_source_technology")
    assert report.decision.value == "BLOCKED"


@pytest.mark.parametrize(
    "path",
    [
        "src/main/java/adlc/Testimonial.java",
        "src/main/java/adlc/SpeedTest.java",
        "src/main/java/adlc/CalculatorTests.java",
        "src/main/java/adlc/test/Helper.java",
    ],
)
def test_a_production_class_with_a_test_like_name_still_needs_a_witness(path: str) -> None:
    assert judge([change(path)], evidence({TEST_PATH: CALC_TEST})).status is B
