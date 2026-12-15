"""R9: baseline attribution of a failing Maven command (and of the compile-only syntax check).

A command that passes after the change never runs on the base. One that fails with `tests_failed`
or `command_failed` is run once more on the untouched base tree through the shared
`failed_before_change`: red there too is BLOCKED `check_failed_before_change`, no verdict there
(or a base tree that cannot be restored) is `check_baseline_unavailable`, green there stays FAILED.
A failure whose output names a file the change added, modified or deleted is the change's own and
is never attributed, whatever the base does."""

from pathlib import Path

import pytest

from ai_code_change_agent.application.jira.comment_lines import BLOCKED_HINTS, blocked_notice
from ai_code_change_agent.application.jira.task_options import NO_OPTIONS
from ai_code_change_agent.application.workspaces.errors import WorkspaceError
from ai_code_change_agent.application.workspaces.models import ChangeOp, FileChange
from ai_code_change_agent.execution.docker.runtime import DockerWorkspaceRuntime
from ai_code_change_agent.validation.java_checks import names_changed_file
from ai_code_change_agent.validation.schemas import CheckStatus, Decision
from tests.unit.validation.test_java_checks import (
    COMPILE_ERROR,
    GOOD,
    MAIN,
    OK_LOG,
    Answer,
    Maven,
    command,
    syntax,
    validate,
)
from tests.unit.validation.test_surefire import case, suite

# a red repository: a test of a class the change did not touch fails
RED_REPORT = {
    "target/surefire-reports/TEST-acca.OtherTest.xml": suite(
        case("bad", "failure", classname="acca.OtherTest"), failures=1, name="acca.OtherTest"
    )
}
RED_OUT = b"[ERROR] Tests run: 1, Failures: 1 <<< FAILURE! -- in acca.OtherTest\n"
BROKEN_ELSEWHERE = b"[ERROR] /workspace/src/main/java/acca/Other.java:[2,1] cannot find symbol\n"


def red(code: int | None = 1) -> Answer:
    return Answer(code, RED_OUT, dict(RED_REPORT))


async def test_a_test_already_red_on_the_base_is_blocked_not_failed(tmp_path: Path) -> None:
    maven = Maven(MAIN, **{"after__test": red(), "base__test": red()})
    report, _, _ = await validate(tmp_path, (MAIN,), maven)
    test = command(report, "test")
    assert (test.outcome, test.reason_code) == (CheckStatus.BLOCKED, "check_failed_before_change")
    assert not test.repair_eligible and "mvn test" in test.output_tail
    assert "already failing before the change" in test.output_tail
    assert test.evidence is not None and test.evidence.verification == "rejected"
    assert report.decision is Decision.BLOCKED and not report.passed
    # compile once, the failing test once on the change and once on the base: nothing else
    assert maven.seen == ["test-compile@after", "test@after", "test@base"]


async def test_a_test_green_on_the_base_and_red_after_stays_failed(tmp_path: Path) -> None:
    maven = Maven(MAIN, **{"after__test": red(), "base__test": Answer(0, OK_LOG, dict(GOOD))})
    report, _, _ = await validate(tmp_path, (MAIN,), maven)
    test = command(report, "test")
    assert (test.outcome, test.reason_code, test.repair_eligible) == (
        CheckStatus.FAILED,
        "tests_failed",
        True,
    )
    assert report.decision is Decision.FAILED
    assert maven.seen == ["test-compile@after", "test@after", "test@base"]


async def test_a_base_run_without_a_verdict_is_baseline_unavailable(tmp_path: Path) -> None:
    base = Answer(None, b"", timed_out=True)
    maven = Maven(MAIN, **{"after__test": red(), "base__test": base})
    report, _, _ = await validate(tmp_path, (MAIN,), maven)
    test = command(report, "test")
    assert (test.outcome, test.reason_code) == (CheckStatus.BLOCKED, "check_baseline_unavailable")
    assert report.decision is Decision.BLOCKED


async def test_a_base_tree_that_cannot_be_restored_is_baseline_unavailable(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    async def broken(self: DockerWorkspaceRuntime, handle: object) -> None:
        raise WorkspaceError("workspace_error")

    monkeypatch.setattr(DockerWorkspaceRuntime, "reset_work", broken)
    maven = Maven(MAIN, **{"after__test": red()})
    report, _, _ = await validate(tmp_path, (MAIN,), maven)
    assert command(report, "test").reason_code == "check_baseline_unavailable"
    assert maven.seen == ["test-compile@after", "test@after"]  # never run on a tree we cannot trust


async def test_a_command_that_passes_never_runs_on_the_base(tmp_path: Path) -> None:
    maven = Maven(MAIN)
    report, _, _ = await validate(tmp_path, (MAIN,), maven)
    assert report.decision is Decision.PASSED
    assert not any(goal.endswith("@base") for goal in maven.seen)


async def test_a_compile_error_in_a_changed_file_is_never_attributed(tmp_path: Path) -> None:
    maven = Maven(
        MAIN,
        **{
            "after__test-compile": Answer(1, COMPILE_ERROR),
            "base__test-compile": Answer(1, COMPILE_ERROR),
        },
    )
    report, _, _ = await validate(tmp_path, (MAIN,), maven)
    compile_ = command(report, "compile")
    assert (compile_.outcome, compile_.reason_code, compile_.repair_eligible) == (
        CheckStatus.FAILED,
        "command_failed",
        True,
    )
    assert maven.seen == ["test-compile@after"]  # not even run on the base
    assert report.decision is Decision.FAILED


async def test_a_compile_error_elsewhere_that_the_base_has_too_is_blocked(tmp_path: Path) -> None:
    broken = Answer(1, BROKEN_ELSEWHERE)
    maven = Maven(MAIN, **{"after__test-compile": broken, "base__test-compile": broken})
    report, _, _ = await validate(tmp_path, (MAIN,), maven)
    compile_ = command(report, "compile")
    assert (compile_.outcome, compile_.reason_code) == (
        CheckStatus.BLOCKED,
        "check_failed_before_change",
    )
    assert command(report, "test").outcome is CheckStatus.SKIPPED
    assert report.decision is Decision.BLOCKED
    assert maven.seen == ["test-compile@after", "test-compile@base"]


async def test_a_compile_error_elsewhere_that_the_base_does_not_have_stays_failed(
    tmp_path: Path,
) -> None:
    maven = Maven(MAIN, **{"after__test-compile": Answer(1, BROKEN_ELSEWHERE)})
    report, _, _ = await validate(tmp_path, (MAIN,), maven)
    assert command(report, "compile").outcome is CheckStatus.FAILED
    assert report.decision is Decision.FAILED


@pytest.mark.parametrize(
    "output",
    [
        b"[ERROR] Tests run: 1, Failures: 1 <<< FAILURE! -- in acca.OtherTest\n"
        b"[ERROR]   at acca.Calculator.add(Calculator.java:5)\n",
        b"[ERROR] src/main/java/acca/Calculator.java:5 is wrong\n",
    ],
    ids=["stack-frame-of-a-changed-class", "path-of-a-changed-file"],
)
async def test_a_test_failure_naming_a_changed_file_is_never_attributed(
    tmp_path: Path, output: bytes
) -> None:
    after = Answer(1, output, dict(RED_REPORT))
    maven = Maven(MAIN, **{"after__test": after, "base__test": red()})
    report, _, _ = await validate(tmp_path, (MAIN,), maven)
    test = command(report, "test")
    assert (test.outcome, test.reason_code, test.repair_eligible) == (
        CheckStatus.FAILED,
        "tests_failed",
        True,
    )
    assert "test@base" not in maven.seen


async def test_a_failing_created_test_is_the_changes_own(tmp_path: Path) -> None:
    new = FileChange(
        "src/test/java/acca/NewTest.java", ChangeOp.CREATE, b"class NewTest { @Test void t() {} }\n"
    )
    after = Answer(
        1,
        b"[ERROR] Tests run: 1 -- in acca.NewTest\n",
        {
            "target/surefire-reports/TEST-acca.NewTest.xml": suite(
                case("t", "failure", classname="acca.NewTest"), failures=1, name="acca.NewTest"
            )
        },
    )
    maven = Maven(new, **{"after__test": after, "base__test": Answer(1, b"")})
    report, _, _ = await validate(tmp_path, (new,), maven)
    assert command(report, "test").outcome is CheckStatus.FAILED
    assert "test@base" not in maven.seen


# ----- the compile-only syntax check -------------------------------------------------------


async def test_the_syntax_check_blocks_when_the_base_does_not_compile_either(
    tmp_path: Path,
) -> None:
    broken = Answer(1, BROKEN_ELSEWHERE)
    maven = Maven(MAIN, **{"after__test-compile": broken, "base__test-compile": broken})
    report, _, _ = await validate(tmp_path, (MAIN,), maven, options=NO_OPTIONS)
    check = syntax(report)
    assert (check.status, check.reason_code) == (CheckStatus.BLOCKED, "check_failed_before_change")
    assert "mvn test-compile" in (check.detail or "")
    assert report.decision is Decision.BLOCKED


async def test_the_syntax_check_fails_when_the_base_compiles(tmp_path: Path) -> None:
    maven = Maven(MAIN, **{"after__test-compile": Answer(1, BROKEN_ELSEWHERE)})
    report, _, _ = await validate(tmp_path, (MAIN,), maven, options=NO_OPTIONS)
    assert (syntax(report).status, syntax(report).reason_code) == (
        CheckStatus.FAILED,
        "command_failed",
    )
    assert maven.seen == ["test-compile@after", "test-compile@base"]


async def test_the_syntax_check_never_attributes_an_error_in_a_changed_file(tmp_path: Path) -> None:
    maven = Maven(
        MAIN,
        **{
            "after__test-compile": Answer(1, COMPILE_ERROR),
            "base__test-compile": Answer(1, COMPILE_ERROR),
        },
    )
    report, _, _ = await validate(tmp_path, (MAIN,), maven, options=NO_OPTIONS)
    assert (syntax(report).status, syntax(report).reason_code) == (
        CheckStatus.FAILED,
        "syntax_error",
    )
    assert maven.seen == ["test-compile@after"]


async def test_the_syntax_check_reports_an_unavailable_base(tmp_path: Path) -> None:
    maven = Maven(
        MAIN,
        **{
            "after__test-compile": Answer(1, BROKEN_ELSEWHERE),
            "base__test-compile": Answer(None, b"", timed_out=True),
        },
    )
    report, _, _ = await validate(tmp_path, (MAIN,), maven, options=NO_OPTIONS)
    assert syntax(report).reason_code == "check_baseline_unavailable"


# ----- names_changed_file ------------------------------------------------------------------

SRC = FileChange("src/main/java/acca/util/Calculator.java", ChangeOp.MODIFY, b"x")
POM = FileChange("pom.xml", ChangeOp.MODIFY, b"x")
NEWTEST = FileChange("src/test/java/acca/util/NewTest.java", ChangeOp.CREATE, b"x")
GONE = FileChange("mod/src/test/java/acca/GoneTest.java", ChangeOp.DELETE)


@pytest.mark.parametrize(
    ("output", "changes", "expected"),
    [
        (
            "/workspace/src/main/java/acca/util/Calculator.java:[5,20] cannot find symbol",
            (SRC,),
            True,
        ),
        ("at acca.util.Calculator.add(Calculator.java:5)", (SRC,), True),
        ("[ERROR] Tests run: 1 -- in acca.util.Calculator$Inner", (SRC,), True),
        ("[ERROR] acca.util.CalculatorTest failed", (SRC,), False),  # another class
        ("acca.util.Calculators", (SRC,), False),  # a longer name
        ("xacca.util.Calculator", (SRC,), False),  # not at a name boundary
        ("[ERROR] The POM for a:b is invalid, pom.xml line 3", (POM,), True),
        ("[ERROR] boom in other.xml", (POM,), False),
        ("-- in acca.GoneTest", (GONE,), True),
        ("/workspace/mod/src/test/java/acca/GoneTest.java", (GONE,), True),
        ("anything", (), False),
        # Surefire progress lines name every class run, a new test class included (M1)
        ("[INFO] Running acca.util.NewTest", (NEWTEST,), False),
        (
            "[INFO] Tests run: 1, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.1 s"
            " -- in acca.util.NewTest",
            (NEWTEST,),
            False,
        ),
        (
            "[INFO] Running acca.util.NewTest\n[ERROR] Tests run: 1, Failures: 1, Errors: 0,"
            " Skipped: 0 <<< FAILURE! -- in acca.util.NewTest",
            (NEWTEST,),
            True,
        ),
        (
            "[INFO] Running acca.util.NewTest\n[INFO] Running acca.LegacyTest\n"
            "[ERROR] Failures:\n[ERROR]   LegacyTest.old:9 expected 1",
            (NEWTEST,),
            False,
        ),
    ],
)
def test_names_changed_file(output: str, changes: tuple[FileChange, ...], expected: bool) -> None:
    assert names_changed_file(output, changes) is expected


GREEN_SUREFIRE = """\
[INFO] -------------------------------------------------------
[INFO]  T E S T S
[INFO] -------------------------------------------------------
[INFO] Running acca.util.CalculatorTest
[INFO] Tests run: 3, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.062 s -- in acca.util.CalculatorTest
[INFO] Running acca.util.NewTest
[INFO] Tests run: 1, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.001 s -- in acca.util.NewTest
[INFO]
[INFO] Results:
[INFO]
[INFO] Tests run: 4, Failures: 0, Errors: 0, Skipped: 0
[INFO]
[INFO] BUILD SUCCESS
"""
RED_OTHER_SUREFIRE = """\
[INFO] Running acca.util.NewTest
[INFO] Tests run: 1, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.001 s -- in acca.util.NewTest
[INFO] Running acca.LegacyTest
[ERROR] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.05 s <<< FAILURE! -- in acca.LegacyTest
[ERROR] acca.LegacyTest.old -- Time elapsed: 0.01 s <<< FAILURE!
org.opentest4j.AssertionFailedError: expected: <1> but was: <2>
\tat acca.LegacyTest.old(LegacyTest.java:9)
[ERROR] Failures:
[ERROR]   LegacyTest.old:9 expected: <1> but was: <2>
[ERROR] Tests run: 2, Failures: 1, Errors: 0, Skipped: 0
"""


def test_real_surefire_output_names_a_new_test_class_only_by_a_failure_of_it() -> None:
    """Surefire 3.x prints a progress line for every class run (M1): green output names none."""
    assert names_changed_file(GREEN_SUREFIRE, (NEWTEST,)) is False
    assert names_changed_file(RED_OTHER_SUREFIRE, (NEWTEST,)) is False
    red_new = RED_OTHER_SUREFIRE.replace("LegacyTest", "util.NewTest")
    assert names_changed_file(red_new, (NEWTEST,)) is True


def test_the_new_reason_codes_have_a_hint() -> None:
    for code in ("dependency_unavailable_offline", "java_release_unsupported"):
        assert code in BLOCKED_HINTS
        assert blocked_notice(code).splitlines()[1].startswith(f"Hint ({code}): ")


@pytest.mark.parametrize(
    "line",
    [
        "[ERROR] error: release version 22 not supported",
        "[ERROR] error: invalid target release: 22",
        "[ERROR] error: invalid source release: 22",
        "[ERROR] error: Source option 7 is no longer supported. Use 8 or later.",
    ],
)
def test_every_release_word_of_preparation_is_a_release_word_of_validation(line: str) -> None:
    from ai_code_change_agent.execution.docker.maven_dependencies import classify_maven_failure
    from ai_code_change_agent.validation.java_checks import RELEASE_MARKERS

    assert RELEASE_MARKERS.search(line)
    assert classify_maven_failure(line.encode()) == (
        "dependency_java_unsupported",
        "release_unsupported",
    )
