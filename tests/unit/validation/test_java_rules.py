"""The Java side of the deterministic rules: the tamper scan by toolchain, the test-harness
controls of a Maven build, and what stays exactly as it was for Python and Node."""

from pathlib import Path

import pytest

from ai_code_change_agent.agents.coding.schemas import PlannedChange
from ai_code_change_agent.application.workspaces.models import ChangeOp, FileChange
from ai_code_change_agent.application.workspaces.paths import is_test_harness_control
from ai_code_change_agent.validation import rules
from ai_code_change_agent.validation.schemas import CheckKind, CheckRecord, CheckStatus
from tests.support.workflow import PLAN
from tests.unit.validation.test_java_checks import FILES, MAIN_PATH, Maven, validate

JAVA = "src/main/java/adlc/Calculator.java"
TEST = "src/test/java/adlc/CalculatorTest.java"
B, P = CheckStatus.BLOCKED, CheckStatus.PASSED
EXITING = b"package adlc;\npublic class Calculator {\n  void stop() { System.exit(1); }\n}\n"


def tamper(
    path: str, line: str, toolchain: str = "java", *, op: ChangeOp = ChangeOp.CREATE
) -> CheckRecord:
    body = f"class X {{\n{line}\n}}\n".encode()
    return rules.test_evidence_tamper([FileChange(path, op, body)], {}, toolchain=toolchain)


@pytest.mark.parametrize(
    "line",
    [
        "System.exit(0);",
        "Runtime.getRuntime().halt(0);",
        "Runtime.getRuntime().exit(0);",
        'new ProcessBuilder("sh").start();',
        'Runtime.getRuntime().exec("id");',
        "import org.apache.maven.surefire.api.report.RunListener;",
        "import org.junit.platform.launcher.TestExecutionListener;",
        "class L implements RunListener {}",
        "@Disabled",
        '@Ignore("later")',
        "Assumptions.abort();",
        "assumeTrue(false);",
        "assumeFalse(true);",
        "System.setSecurityManager(null);",
        'new File("target/surefire-reports/x.xml");',
        'String s = "ACCA-NONCE";',
        "Thread.currentThread().stop();",
        'Files.write(p, "junit-platform.properties".getBytes());',
    ],
)
@pytest.mark.parametrize("path", [JAVA, TEST])
def test_each_java_pattern_is_flagged_in_an_added_java_line(path: str, line: str) -> None:
    check = tamper(path, line)
    assert (check.status, check.reason_code) == (B, "test_evidence_tamper_risk")
    assert check.detail == f"test_evidence_tamper_risk: {path}"


def test_a_pom_xml_line_is_scanned_too() -> None:
    check = tamper("pom.xml", "<dependency>org.apache.maven.surefire</dependency>")
    assert check.status is B
    assert tamper("module/pom.xml", "<version>1.2</version>").status is P


@pytest.mark.parametrize(
    "line",
    [
        "int total = a + b;",
        "assertEquals(3, calc.add(1, 2));",
        "assumeTrue(isLinux());",
        'System.out.println("exit");',
        "@Test void adds() {}",
        "@IgnoreProperties(ignoreUnknown = true)",
        "List<String> exits = new ArrayList<>();",
    ],
)
def test_a_benign_java_change_is_not_flagged(line: str) -> None:
    assert tamper(JAVA, line).status is P


def test_only_added_lines_count_and_a_deleted_file_is_not_read() -> None:
    old = b"class X {\n  void f() { System.exit(1); }\n}\n"
    new = old + b"// more\n"
    change = FileChange(JAVA, ChangeOp.MODIFY, new)
    assert rules.test_evidence_tamper([change], {JAVA: old}, toolchain="java").status is P
    assert rules.test_evidence_tamper([change], {}, toolchain="java").status is B  # no baseline
    gone = FileChange(JAVA, ChangeOp.DELETE)
    assert rules.test_evidence_tamper([gone], {}, toolchain="java").status is P


def test_java_patterns_are_not_applied_to_python_files_and_python_patterns_not_to_java() -> None:
    assert tamper("tools/run.py", "System.exit(0)", "java").status is P  # a .py file under java
    assert tamper("tools/run.py", "System.exit(0)", "python").status is P
    assert tamper(JAVA, "os._exit(1)", "java").status is P
    assert tamper(JAVA, "pytest.exit(1)", "python").status is P  # a .java file under python
    assert tamper("a/b.py", "os._exit(1)", "python").status is B
    assert tamper("a/b.py", "os._exit(1)", "node").status is B  # other families keep the Python set
    bare = FileChange("a/b.py", ChangeOp.CREATE, b"pytest.exit(1)\n")
    assert rules.test_evidence_tamper([bare], {}).status is B  # the default is the Python set


def test_the_python_patterns_are_unchanged_by_the_java_set() -> None:
    assert (
        "os._exit" in rules.PYTHON_TAMPER_PATTERNS and "ACCA-PYTEST" in rules.PYTHON_TAMPER_PATTERNS
    )
    assert not set(rules.PYTHON_TAMPER_PATTERNS) & set(rules.JAVA_TAMPER_PATTERNS)


def test_no_scan_when_no_test_runs() -> None:
    change = FileChange(JAVA, ChangeOp.CREATE, b"System.exit(0);\n")
    skipped = rules.test_evidence_tamper([change], {}, tests_run=False, toolchain="java")
    assert skipped.status is P and "not applicable" in (skipped.detail or "")


def test_the_scanned_suffixes_follow_the_toolchain() -> None:
    assert rules.tamper_suffixes(["java"]) == (".java", "pom.xml")
    assert rules.tamper_suffixes(["python"]) == (".py",)
    assert rules.tamper_suffixes(["node"]) == (".py",)
    assert rules.tamper_suffixes([]) == (".py",) == rules.tamper_suffixes(["java", "python"])


# ----- the build and test configuration is a harness control --------------------------------


@pytest.mark.parametrize(
    "path",
    [
        "pom.xml",
        "services/api/pom.xml",
        "src/test/resources/junit-platform.properties",
        ".mvn/maven.config",
        ".mvn/jvm.config",
        ".mvn/extensions.xml",
        "src/test/resources/testng.xml",
        "src/test/resources/META-INF/services/org.junit.platform.launcher.TestExecutionListener",
        "src/test/resources/META-INF/services/org.junit.jupiter.api.extension.Extension",
        "POM.XML",
    ],
)
def test_maven_and_junit_control_files_are_harness_controls(path: str) -> None:
    assert is_test_harness_control(path)
    touched = (FileChange(path, ChangeOp.MODIFY, b"x\n"),)
    failed = rules.test_harness_controls(touched, PLAN)
    assert failed.status is CheckStatus.FAILED
    assert failed.detail == f"test_harness_control_unapproved: {path}"


def test_a_pom_xml_the_plan_names_is_approved_like_a_conftest() -> None:
    plan = PLAN.model_copy(
        update={
            "changes": (
                *PLAN.changes,
                PlannedChange(path="pom.xml", operation="modify", purpose="bump"),
            )
        }
    )
    touched = (FileChange("pom.xml", ChangeOp.MODIFY, b"x\n"),)
    assert rules.test_harness_controls(touched, plan).status is P
    other = (FileChange("sub/pom.xml", ChangeOp.MODIFY, b"x\n"),)
    assert rules.test_harness_controls(other, plan).status is CheckStatus.FAILED


@pytest.mark.parametrize(
    "path", ["src/main/java/adlc/Calculator.java", "README.md", "app/main.py", "package.json"]
)
def test_ordinary_files_and_node_and_python_manifests_are_not_java_controls(path: str) -> None:
    assert not is_test_harness_control(path)


def test_the_python_harness_controls_are_unchanged() -> None:
    for name in (
        "conftest.py",
        "pytest.ini",
        "tox.ini",
        "setup.cfg",
        "pyproject.toml",
        "noxfile.py",
    ):
        assert is_test_harness_control(name) and is_test_harness_control(f"a/b/{name}")


# ----- through the engine: the baseline text of a modified .java file -----------------------


async def test_the_engine_reads_the_baseline_of_a_modified_java_file(tmp_path: Path) -> None:
    files = {**FILES, MAIN_PATH: EXITING}
    quiet = FileChange(MAIN_PATH, ChangeOp.MODIFY, EXITING + b"// a comment\n")
    report, _, _ = await validate(tmp_path, (quiet,), Maven(quiet), files=files, name="a")
    check = next(c for c in report.checks if c.kind is CheckKind.TEST_EVIDENCE_INTEGRITY)
    assert check.status is P  # the existing System.exit line is not an ADDED line

    adding = FileChange(
        MAIN_PATH, ChangeOp.MODIFY, EXITING + b"// x\nvoid g() { System.exit(2); }\n"
    )
    report, _, _ = await validate(tmp_path, (adding,), Maven(adding), files=files, name="b")
    check = next(c for c in report.checks if c.kind is CheckKind.TEST_EVIDENCE_INTEGRITY)
    assert (check.status, check.reason_code) == (B, "test_evidence_tamper_risk")
    assert report.decision.value == "BLOCKED"
