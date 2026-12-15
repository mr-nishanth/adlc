"""The Java validation toolchain through the real engine and workspace runtime (scripted docker, a
Maven that answers by goal and by the tree it sees): compile then test, the Surefire reports as the
only evidence of a test, the outcomes of Maven's own words, and the "Add tests" rule.

Source coverage has its own tests (test_java_coverage.py): `_Java` swaps in a coverage record (the
engine needs one) and keeps what the toolchain handed it; nothing here calls `JavaChecks.coverage`."""

import uuid
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import pytest

from ai_code_change_agent.agents.coding.schemas import ImplementationPlan
from ai_code_change_agent.application.jira.task_options import NO_OPTIONS, TaskOptions
from ai_code_change_agent.application.workspaces.models import ChangeOp, FileChange
from ai_code_change_agent.domain.repositories.command_policy import CommandPolicy
from ai_code_change_agent.domain.repositories.templates import java_profile
from ai_code_change_agent.execution.docker.java_toolchain import JAVA_CONTAINER
from ai_code_change_agent.execution.docker.process import ProcessResult
from ai_code_change_agent.execution.docker.runtime import DockerWorkspaceRuntime
from ai_code_change_agent.validation.eligibility import delivery_refusals
from ai_code_change_agent.validation.engine import ValidationEngine, ValidationInput
from ai_code_change_agent.validation.java_checks import JavaChecks
from ai_code_change_agent.validation.schemas import (
    CheckKind,
    CheckRecord,
    CheckStatus,
    CommandRecord,
    Decision,
    ValidationReport,
)
from tests.support.changes import ADD_TESTS
from tests.unit.execution.fakes import IMAGE, NOW, FakeRunner, ListBaseline
from tests.unit.validation.test_surefire import case, suite

MAIN_PATH = "src/main/java/acca/Calculator.java"
TEST_PATH = "src/test/java/acca/CalculatorTest.java"
NEW_TEST_PATH = "src/test/java/acca/NewTest.java"
CALC_REPORT = "target/surefire-reports/TEST-acca.CalculatorTest.xml"
NEW_REPORT = "target/surefire-reports/TEST-acca.NewTest.xml"
FILES = {
    "pom.xml": b"<project/>\n",
    MAIN_PATH: b"package acca;\npublic class Calculator { int add(int a, int b) { return a + b; } }\n",
    TEST_PATH: b"package acca;\nclass CalculatorTest { @Test void adds() {} }\n",
    "src/main/java/acca/Other.java": b"package acca;\npublic class Other {}\n",
    "README.md": b"# app\n",
}
MAIN = FileChange(
    MAIN_PATH,
    ChangeOp.MODIFY,
    b"package acca;\npublic class Calculator { int add(int a, int b) { return b + a; } }\n",
)
NEW_TEST = FileChange(
    NEW_TEST_PATH, ChangeOp.CREATE, b"package acca;\nclass NewTest { @Test void works() {} }\n"
)
EDIT_TEST = FileChange(
    TEST_PATH, ChangeOp.MODIFY, b"package acca;\nclass CalculatorTest { @Test void adds2() {} }\n"
)
DOC = FileChange("README.md", ChangeOp.MODIFY, b"# app 2\n")
GOOD = {CALC_REPORT: suite(case("adds"))}
OK_LOG = b"[INFO] BUILD SUCCESS\n"
JANSI = (
    b"[WARNING] Failed to load native library:libjansi.so. osinfo: Linux/arm64\n"
    b"java.lang.UnsatisfiedLinkError: /tmp/jansi-2.4.1-x.so: failed\n"
    b"\tat org.fusesource.jansi.internal.JansiLoader.initialize(JansiLoader.java:1)\n"
)
COMPILE_ERROR = (
    b"[ERROR] COMPILATION ERROR : \n"
    b"[ERROR] /workspace/src/main/java/acca/Calculator.java:[5,20] cannot find symbol\n"
    b"[ERROR] Failed to execute goal org.apache.maven.plugins:maven-compiler-plugin:3.15.0:compile"
    b" (default-compile) on project p: Compilation failure\n"
)
OFFLINE = (
    b"[ERROR] Failed to execute goal on project p: Could not resolve dependencies for project a:p:jar:1\n"
    b"[ERROR] \tCannot access central (https://repo.maven.apache.org/maven2) in offline mode and the "
    b"artifact org.apache.commons:commons-lang3:jar:3.17.0 has not been downloaded from it before.\n"
)
RELEASE = (
    b"[ERROR] Failed to execute goal org.apache.maven.plugins:maven-compiler-plugin:3.15.0:compile "
    b"(default-compile) on project p: Fatal error compiling: error: release version 25 not supported\n"
)
CRASH = (
    b"[ERROR] The forked VM terminated without properly saying goodbye. VM crash or System.exit called?\n"
    b"[ERROR] Crashed tests:\n[ERROR] acca.ExitTest\n"
)
MOUNT = ("type=bind,src=", ",dst=/workspace")


@dataclass
class Answer:
    exit_code: int | None = 0
    out: bytes = OK_LOG
    reports: dict[str, bytes] = field(default_factory=dict)
    timed_out: bool = False


class Maven:
    """A Maven that answers by goal (`test-compile`, `test`) and by tree: `after` (the change is
    applied) or `base` (untouched). A test run writes its reports into the mounted work tree."""

    def __init__(self, change: FileChange = MAIN, **answers: Answer) -> None:
        self.change = change
        self.answers = {
            "after.test-compile": Answer(),
            "after.test": Answer(reports=dict(GOOD)),
            "base.test-compile": Answer(),
            "base.test": Answer(reports=dict(GOOD)),
            **{k.replace("__", "."): v for k, v in answers.items()},
        }
        self.seen: list[str] = []
        self.runner = FakeRunner()
        self.runner.on_run = self.respond

    def respond(self, argv: list[str]) -> ProcessResult | Callable[..., Any]:
        mounts = [a for a in argv if a.startswith(MOUNT[0]) and a.endswith(MOUNT[1])]
        if not mounts or IMAGE not in argv:
            return self.runner.honest(argv)
        work = Path(mounts[0][len(MOUNT[0]) : -len(MOUNT[1])])
        goal = argv[argv.index(IMAGE) + 2]
        target = work / self.change.path
        if self.change.op is ChangeOp.DELETE:
            tree = "after" if not target.exists() else "base"
        else:
            tree = (
                "after"
                if target.is_file() and target.read_bytes() == self.change.content
                else "base"
            )
        self.seen.append(f"{goal}@{tree}")
        answer = self.answers[f"{tree}.{goal}"]
        for path, data in answer.reports.items():
            (work / path).parent.mkdir(parents=True, exist_ok=True)
            (work / path).write_bytes(data)
        return ProcessResult(answer.exit_code, answer.out, b"", False, answer.timed_out)


class _Java(JavaChecks):
    """Real checks; only the source-coverage record is a stand-in (W4b)."""

    evidence: object | None = None

    async def coverage(self, changes: Any, evidence: object | None) -> CheckRecord:
        type(self).evidence = evidence
        return CheckRecord(kind=CheckKind.SOURCE_COVERAGE, status=CheckStatus.PASSED)


def _plan(changes: tuple[FileChange, ...]) -> ImplementationPlan:
    return ImplementationPlan.model_validate(
        {
            "summary": "s",
            "acceptance_criteria": ["a"],
            "changes": [{"path": c.path, "operation": c.op.value, "purpose": "p"} for c in changes],
            "tests": [],
        }
    )


def _input(
    changes: tuple[FileChange, ...],
    files: dict[str, bytes] | None = None,
    options: TaskOptions = ADD_TESTS,
) -> ValidationInput:
    async def baseline() -> ListBaseline:
        return ListBaseline(dict(files or FILES))

    return ValidationInput(
        uuid.uuid4(), uuid.uuid4(), uuid.uuid4(), uuid.uuid4(), "c" * 40, java_profile(),
        _plan(changes), changes, baseline, task_options=options,
    )  # fmt: skip


def _runtime(root: Path, runner: FakeRunner) -> DockerWorkspaceRuntime:
    return DockerWorkspaceRuntime(
        root=root,
        images={"java": IMAGE},
        policy=CommandPolicy(),
        runner=runner,
        clock=lambda: NOW,
        uid=1000,
        gid=1000,
        containers={"java": JAVA_CONTAINER},
    )


async def validate(
    tmp_path: Path,
    changes: tuple[FileChange, ...],
    maven: Maven | None = None,
    *,
    files: dict[str, bytes] | None = None,
    options: TaskOptions = ADD_TESTS,
    name: str = "ws",
    real_coverage: bool = False,
) -> tuple[ValidationReport, ValidationInput, Maven]:
    """real_coverage: the real JavaChecks.coverage instead of the stand-in record."""
    fake = maven or Maven(changes[0])
    d = _input(changes, files, options)
    toolchain = JavaChecks() if real_coverage else _Java()
    engine = ValidationEngine(
        _runtime(tmp_path / name, fake.runner), toolchains={"java": toolchain}
    )
    return await engine.validate(d), d, fake


def command(report: ValidationReport, command_id: str) -> CommandRecord:
    return next(c for c in report.commands if c.command_id == command_id)


def syntax(report: ValidationReport) -> CheckRecord:
    return next(c for c in report.checks if c.kind is CheckKind.SYNTAX)


def refusals(report: ValidationReport, d: ValidationInput) -> list[str]:
    return delivery_refusals(
        report,
        attempt_id=d.attempt_id,
        changes=d.changes,
        base_commit_sha=d.base_commit_sha,
        task_options=d.task_options,
    )


# ----- compile ------------------------------------------------------------------------------


async def test_a_green_compile_and_test_pass_with_verified_evidence_and_are_deliverable(
    tmp_path: Path,
) -> None:
    report, d, maven = await validate(tmp_path, (MAIN,))
    assert report.decision is Decision.PASSED and report.passed
    assert [(c.command_id, c.kind, c.outcome) for c in report.commands] == [
        ("compile", "build", CheckStatus.PASSED),
        ("test", "test", CheckStatus.PASSED),
    ]
    assert maven.seen == ["test-compile@after", "test@after"]  # in profile order, once each
    assert refusals(report, d) == []


@pytest.mark.parametrize(
    ("answer", "outcome", "code"),
    [
        (Answer(1, COMPILE_ERROR), CheckStatus.FAILED, "command_failed"),
        (Answer(None, b"", timed_out=True), CheckStatus.FAILED, "command_timeout"),
        (Answer(1, OFFLINE), CheckStatus.BLOCKED, "dependency_unavailable_offline"),
        (Answer(1, RELEASE), CheckStatus.BLOCKED, "java_release_unsupported"),
        (
            Answer(1, b"[ERROR] invalid target release: 25\n"),
            CheckStatus.BLOCKED,
            "java_release_unsupported",
        ),
        (Answer(137, b""), CheckStatus.BLOCKED, "command_killed"),
    ],
    ids=["compile-error", "timeout", "offline", "release", "invalid-target", "killed"],
)
async def test_a_compile_that_does_not_pass_stops_the_run_and_is_not_a_test_result(
    tmp_path: Path, answer: Answer, outcome: CheckStatus, code: str
) -> None:
    maven = Maven(MAIN, **{"after__test-compile": answer})
    report, d, _ = await validate(tmp_path, (MAIN,), maven)
    compile_, test = command(report, "compile"), command(report, "test")
    assert (compile_.outcome, compile_.reason_code) == (outcome, code)
    assert compile_.repair_eligible is (outcome is CheckStatus.FAILED)
    assert test.outcome is CheckStatus.SKIPPED and test.status == "SKIPPED"
    assert test.exit_code is None and test.evidence is None and not test.repair_eligible
    assert not any(goal.startswith("test@after") for goal in maven.seen)  # never started
    expected = Decision.FAILED if outcome is CheckStatus.FAILED else Decision.BLOCKED
    assert report.decision is expected and not report.passed
    assert refusals(report, d)


async def test_jansi_noise_is_ignored_and_never_a_verdict(tmp_path: Path) -> None:
    maven = Maven(MAIN, **{"after__test-compile": Answer(0, JANSI + OK_LOG)})
    report, _, _ = await validate(tmp_path, (MAIN,), maven)
    assert report.decision is Decision.PASSED
    assert "jansi" not in command(report, "compile").output_tail.lower()
    noisy = Maven(MAIN, **{"after__test-compile": Answer(1, JANSI + COMPILE_ERROR)})
    report, _, _ = await validate(tmp_path, (MAIN,), noisy, name="ws2")
    assert command(report, "compile").reason_code == "command_failed"
    assert "jansi" not in command(report, "compile").output_tail.lower()


async def test_maven_words_outside_error_lines_never_move_a_result(tmp_path: Path) -> None:
    printed = (
        b"Cannot access central (https://x) in offline mode\nrelease version 9 not supported\n"
    )
    maven = Maven(
        MAIN, **{"after__test-compile": Answer(1, printed), "base__test-compile": Answer(0)}
    )
    report, _, _ = await validate(tmp_path, (MAIN,), maven)
    assert command(report, "compile").outcome is CheckStatus.FAILED
    assert command(report, "compile").reason_code == "command_failed"


# ----- test command and evidence ------------------------------------------------------------


async def test_a_test_pass_carries_verified_bound_evidence_from_the_reports(tmp_path: Path) -> None:
    mixed = suite(case("a"), case("b"), case("s", "skipped"), skipped=1)
    maven = Maven(MAIN, **{"after__test": Answer(reports={CALC_REPORT: mixed})})
    report, d, _ = await validate(tmp_path, (MAIN,), maven)
    ev = command(report, "test").evidence
    assert ev is not None and ev.verified and ev.attestation == "in_process"
    assert ev.runner is not None
    assert (ev.runner.exitstatus, ev.runner.collected, ev.runner.passed, ev.runner.skipped) == (
        0,
        3,
        2,
        1,
    )
    assert (ev.runner.failed, ev.runner.errors, ev.runner.not_run) == (0, 0, 0)
    assert ev.runner.session_complete and not ev.runner.interrupted
    assert ev.frame_sha256 is not None and len(ev.frame_sha256) == 64
    assert ev.binding.attempt_id == str(d.attempt_id) and ev.binding.command_id == "test"
    assert ev.binding.argv_sha256 and ev.binding.changeset_sha256 == report.changeset_sha256
    again, _, _ = await validate(
        tmp_path,
        (MAIN,),
        Maven(MAIN, **{"after__test": Answer(reports={CALC_REPORT: mixed})}),
        name="ws3",
    )
    assert command(again, "test").evidence.frame_sha256 == ev.frame_sha256  # type: ignore[union-attr]
    assert refusals(report, d) == []


async def test_a_failed_test_is_failed_with_its_counts_and_stays_failed_on_a_green_base(
    tmp_path: Path,
) -> None:
    reports = {CALC_REPORT: suite(case("adds"), case("bad", "failure"), failures=1)}
    maven = Maven(MAIN, **{"after__test": Answer(1, b"[ERROR] Tests failed\n", reports)})
    report, d, _ = await validate(tmp_path, (MAIN,), maven)
    test = command(report, "test")
    assert (test.outcome, test.reason_code, test.repair_eligible) == (
        CheckStatus.FAILED,
        "tests_failed",
        True,
    )
    assert test.evidence is not None and not test.evidence.verified
    assert test.evidence.verification == "not_evaluated"
    assert test.evidence.runner is not None and test.evidence.runner.failed == 1
    assert report.decision is Decision.FAILED and refusals(report, d)


@pytest.mark.parametrize(
    ("answer", "verification", "code"),
    [
        (Answer(0, OK_LOG), "missing", "no_tests_found"),
        (Answer(0, OK_LOG, {CALC_REPORT: suite()}), "rejected", "no_tests_found"),
        (
            Answer(0, OK_LOG, {CALC_REPORT: suite(case("s", "skipped"), skipped=1)}),
            "rejected",
            "no_tests_executed",
        ),
        (
            Answer(0, OK_LOG, {CALC_REPORT: suite(case("f", "failure"), failures=1)}),
            "rejected",
            "test_result_inconsistent",
        ),
    ],
    ids=["no-reports", "zero-tests", "all-skipped", "exit-0-with-failures"],
)
async def test_an_exit_0_without_an_executed_passing_test_is_never_a_pass_or_a_failure(
    tmp_path: Path, answer: Answer, verification: str, code: str
) -> None:
    report, d, _ = await validate(tmp_path, (MAIN,), Maven(MAIN, **{"after__test": answer}))
    test = command(report, "test")
    assert (test.outcome, test.reason_code, test.repair_eligible) == (
        CheckStatus.BLOCKED,
        code,
        False,
    )
    assert test.evidence is not None and test.evidence.verification == verification
    assert not test.evidence.verified
    assert report.decision is Decision.BLOCKED and refusals(report, d)


@pytest.mark.parametrize(
    ("data", "detail"),
    [
        (
            b'<!DOCTYPE testsuite [<!ENTITY a "x">]><testsuite tests="1" failures="0" errors="0" skipped="0"/>',
            "report_doctype",
        ),
        (b"x" * (1024 * 1024 + 1), "report_too_large"),
        (b"<testsuite", "report_malformed"),
        (suite(case("a"), tests=7), "report_inconsistent"),
    ],
    ids=["doctype", "oversized", "malformed", "forged-counts"],
)
async def test_a_forged_report_is_invalid_and_never_a_pass(
    tmp_path: Path, data: bytes, detail: str
) -> None:
    maven = Maven(MAIN, **{"after__test": Answer(0, OK_LOG, {CALC_REPORT: data})})
    report, d, _ = await validate(tmp_path, (MAIN,), maven)
    test = command(report, "test")
    assert (test.outcome, test.reason_code) == (CheckStatus.BLOCKED, "test_result_invalid")
    assert test.evidence is not None and test.evidence.verification == "invalid"
    assert test.evidence.detail == detail and test.evidence.runner is None
    assert test.evidence.frame_sha256 is None
    assert report.decision is Decision.BLOCKED and refusals(report, d)


async def test_a_report_from_a_previous_run_is_ignored(tmp_path: Path) -> None:
    stale = {**FILES, "target/surefire-reports/TEST-acca.CalculatorTest.xml": suite(case("adds"))}
    maven = Maven(MAIN, **{"after__test": Answer(0, OK_LOG, {})})  # this run writes nothing
    report, _, _ = await validate(tmp_path, (MAIN,), maven, files=stale)
    test = command(report, "test")
    assert (test.outcome, test.reason_code) == (CheckStatus.BLOCKED, "no_tests_found")
    assert test.evidence is not None and test.evidence.verification == "missing"


async def test_a_committed_report_rewritten_by_this_run_counts(tmp_path: Path) -> None:
    stale = {**FILES, CALC_REPORT: suite(case("old"))}
    report, _, _ = await validate(tmp_path, (MAIN,), Maven(MAIN), files=stale)
    assert command(report, "test").outcome is CheckStatus.PASSED


async def test_a_forked_jvm_crash_is_blocked_killed_not_a_test_failure(tmp_path: Path) -> None:
    maven = Maven(MAIN, **{"after__test": Answer(1, CRASH)})
    report, _, _ = await validate(tmp_path, (MAIN,), maven)
    test = command(report, "test")
    assert (test.outcome, test.reason_code, test.repair_eligible) == (
        CheckStatus.BLOCKED,
        "command_killed",
        False,
    )
    assert report.decision is Decision.BLOCKED


async def test_a_crash_whose_other_classes_failed_is_a_test_failure(tmp_path: Path) -> None:
    reports = {CALC_REPORT: suite(case("bad", "failure"), failures=1)}
    report, _, _ = await validate(
        tmp_path, (MAIN,), Maven(MAIN, **{"after__test": Answer(1, CRASH, reports)})
    )
    assert command(report, "test").reason_code == "tests_failed"


@pytest.mark.parametrize(
    ("answer", "outcome", "code"),
    [
        (Answer(1, OFFLINE), CheckStatus.BLOCKED, "dependency_unavailable_offline"),
        (Answer(1, b"[ERROR] something else\n"), CheckStatus.FAILED, "command_failed"),
        (Answer(None, b"", timed_out=True), CheckStatus.FAILED, "command_timeout"),
    ],
    ids=["offline-provider", "plain", "timeout"],
)
async def test_the_other_test_command_outcomes(
    tmp_path: Path, answer: Answer, outcome: CheckStatus, code: str
) -> None:
    maven = Maven(MAIN, **{"after__test": answer, "base__test": Answer(0, OK_LOG, dict(GOOD))})
    report, _, _ = await validate(tmp_path, (MAIN,), maven)
    test = command(report, "test")
    assert (test.outcome, test.reason_code) == (outcome, code)


# ----- the change's own tests ("Add tests") ------------------------------------------------


async def test_a_created_test_that_passed_satisfies_the_add_tests_rule(tmp_path: Path) -> None:
    reports = {
        CALC_REPORT: suite(case("adds")),
        NEW_REPORT: suite(case("works", classname="acca.NewTest"), name="acca.NewTest"),
    }
    maven = Maven(NEW_TEST, **{"after__test": Answer(reports=reports)})
    report, d, _ = await validate(tmp_path, (MAIN, NEW_TEST), maven)
    ev = command(report, "test").evidence
    assert ev is not None and ev.verified and ev.changeset_tests is not None
    tests = ev.changeset_tests
    assert (
        tests.attribution,
        tests.test_files_created,
        tests.introduced,
        tests.introduced_passed,
    ) == ("created_files", 1, 1, 1)
    assert report.decision is Decision.PASSED and refusals(report, d) == []


async def test_a_created_test_that_never_ran_is_blocked_not_executed(tmp_path: Path) -> None:
    # only the old class reported: the new test file is not among the passed tests
    maven = Maven(NEW_TEST, **{"after__test": Answer(reports=dict(GOOD))})
    report, d, _ = await validate(tmp_path, (MAIN, NEW_TEST), maven)
    test = command(report, "test")
    assert (test.outcome, test.reason_code) == (CheckStatus.BLOCKED, "changeset_tests_not_executed")
    assert test.evidence is not None and test.evidence.verification == "rejected"
    assert report.decision is Decision.BLOCKED and refusals(report, d)


async def test_a_created_test_that_fails_is_a_test_failure(tmp_path: Path) -> None:
    reports = {
        NEW_REPORT: suite(
            case("works", "failure", classname="acca.NewTest"), failures=1, name="acca.NewTest"
        )
    }
    maven = Maven(NEW_TEST, **{"after__test": Answer(1, b"[ERROR] Failures\n", reports)})
    report, _, _ = await validate(tmp_path, (NEW_TEST,), maven)
    assert command(report, "test").reason_code == "tests_failed"
    assert report.decision is Decision.FAILED


async def test_a_change_without_a_test_file_passes_on_the_existing_tests(tmp_path: Path) -> None:
    report, _, _ = await validate(tmp_path, (MAIN,))
    tests = command(report, "test").evidence.changeset_tests  # type: ignore[union-attr]
    assert tests is not None and tests.attribution == "not_required" and tests.introduced == 0


async def test_a_modified_test_file_is_attributed_by_its_own_reports(tmp_path: Path) -> None:
    maven = Maven(EDIT_TEST, **{"after__test": Answer(reports=dict(GOOD))})
    report, _, _ = await validate(tmp_path, (EDIT_TEST,), maven)
    tests = command(report, "test").evidence.changeset_tests  # type: ignore[union-attr]
    assert tests is not None and tests.attribution == "unavailable"
    assert (tests.test_files_modified, tests.introduced, tests.introduced_passed) == (1, 1, 1)
    assert report.decision is Decision.PASSED


async def test_a_created_helper_that_defines_no_test_does_not_apply_the_rule(
    tmp_path: Path,
) -> None:
    helper = FileChange("src/test/java/acca/Helper.java", ChangeOp.CREATE, b"class Helper {}\n")
    maven = Maven(helper, **{"after__test": Answer(reports=dict(GOOD))})
    report, _, _ = await validate(tmp_path, (helper,), maven)
    tests = command(report, "test").evidence.changeset_tests  # type: ignore[union-attr]
    assert tests is not None and tests.attribution == "not_required"
    assert report.decision is Decision.PASSED


async def test_the_toolchain_keeps_what_the_passed_tests_proved_for_coverage(
    tmp_path: Path,
) -> None:
    await validate(tmp_path, (MAIN,))
    evidence = _Java.evidence
    assert evidence is not None
    assert evidence.passed_classes == {"acca.CalculatorTest"}  # type: ignore[attr-defined]
    assert evidence.passed_test_files == {TEST_PATH}  # type: ignore[attr-defined]


@pytest.mark.parametrize(
    "answer",
    [Answer(0, OK_LOG), Answer(0, OK_LOG, {CALC_REPORT: suite()})],
    ids=["no-reports", "zero-tests"],
)
@pytest.mark.parametrize(
    "touched",
    [
        FileChange(
            "src/test/java/acca/CalculatorSpec.java",  # not a Surefire include: never selected
            ChangeOp.CREATE,
            b"package acca;\nclass CalculatorSpec { @Test void works() {} }\n",
        ),
        FileChange(  # a test by name, in the wrong tree
            "src/main/java/acca/CalculatorTest.java",
            ChangeOp.CREATE,
            b"package acca;\nclass X {}\n",
        ),
        EDIT_TEST,
    ],
    ids=["created-not-an-include", "created-in-the-wrong-tree", "modified"],
)
async def test_zero_tests_with_a_test_file_of_the_change_is_repairable_not_collected(
    tmp_path: Path, answer: Answer, touched: FileChange
) -> None:
    maven = Maven(touched, **{"after__test": answer})
    report, d, _ = await validate(tmp_path, (touched,), maven)
    test = command(report, "test")
    assert (test.outcome, test.reason_code, test.repair_eligible) == (
        CheckStatus.FAILED,
        "changeset_tests_not_collected",
        True,
    )
    assert test.evidence is not None and not test.evidence.verified
    assert report.decision is Decision.FAILED and refusals(report, d)


async def test_zero_tests_without_a_test_file_in_the_change_stays_the_no_tests_result(
    tmp_path: Path,
) -> None:
    deleted = FileChange(TEST_PATH, ChangeOp.DELETE)
    for name, change in (("main", MAIN), ("deleted-test", deleted), ("doc", DOC)):
        maven = Maven(change, after__test=Answer(0, OK_LOG))
        report, _, _ = await validate(tmp_path, (change,), maven, name=name)
        test = command(report, "test")
        assert (test.outcome, test.reason_code, test.repair_eligible) == (
            CheckStatus.BLOCKED,
            "no_tests_found",
            False,
        )


async def test_zero_tests_with_a_harness_control_change_is_repairable_not_collected(
    tmp_path: Path,
) -> None:
    pom = FileChange("pom.xml", ChangeOp.MODIFY, b"<project><!-- skip --></project>\n")
    maven = Maven(pom, after__test=Answer(0, OK_LOG))
    report, _, _ = await validate(tmp_path, (pom,), maven)
    test = command(report, "test")
    assert (test.outcome, test.reason_code) == (CheckStatus.FAILED, "changeset_tests_not_collected")


# ----- a change whose Story did not ask for tests: the compile only ------------------------


async def test_without_add_tests_only_the_compile_runs_and_passes(tmp_path: Path) -> None:
    report, d, maven = await validate(tmp_path, (MAIN,), options=NO_OPTIONS)
    check = syntax(report)
    assert check.status is CheckStatus.PASSED and check.mandatory
    assert maven.seen == ["test-compile@after"]  # no test ran
    assert report.commands == []
    assert refusals(report, d) == []


@pytest.mark.parametrize(
    ("answer", "status", "code"),
    [
        (Answer(1, COMPILE_ERROR), CheckStatus.FAILED, "syntax_error"),
        (Answer(1, b"[ERROR] boom\n"), CheckStatus.FAILED, "command_failed"),
        (Answer(1, OFFLINE), CheckStatus.BLOCKED, "dependency_unavailable_offline"),
        (Answer(1, RELEASE), CheckStatus.BLOCKED, "java_release_unsupported"),
        (Answer(None, b"", timed_out=True), CheckStatus.BLOCKED, "command_timeout"),
        (Answer(137, b""), CheckStatus.BLOCKED, "command_killed"),
    ],
    ids=["compile-error", "plain-failure", "offline", "release", "timeout", "killed"],
)
async def test_the_syntax_check_outcomes(
    tmp_path: Path, answer: Answer, status: CheckStatus, code: str
) -> None:
    maven = Maven(MAIN, **{"after__test-compile": answer, "base__test-compile": Answer(0)})
    report, _, _ = await validate(tmp_path, (MAIN,), maven, options=NO_OPTIONS)
    check = syntax(report)
    assert (check.status, check.reason_code) == (status, code)
    assert report.decision is (
        Decision.FAILED if status is CheckStatus.FAILED else Decision.BLOCKED
    )


async def test_a_deleted_only_change_still_runs_the_compile(tmp_path: Path) -> None:
    gone = FileChange("src/main/java/acca/Other.java", ChangeOp.DELETE)
    report, _, maven = await validate(tmp_path, (gone,), Maven(gone), options=NO_OPTIONS)
    assert syntax(report).status is CheckStatus.PASSED
    assert maven.seen == ["test-compile@after"]


async def test_a_documentation_only_change_compiles_too(tmp_path: Path) -> None:
    report, _, maven = await validate(tmp_path, (DOC,), Maven(DOC), options=NO_OPTIONS)
    assert syntax(report).status is CheckStatus.PASSED and maven.seen == ["test-compile@after"]
