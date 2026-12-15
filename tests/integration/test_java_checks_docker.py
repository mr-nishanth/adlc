"""Real Docker: the Java toolchain inside the hardened sandbox, and (task W6a) the whole Java
validation chain end to end. A real JDK compiles and runs a program in the read-only, network-less
container with the toolchain's fixed environment; then the real runtime, the real Maven dependency
bundle and ValidationEngine(JAVA_CHECKS) judge the committed fixtures (the end-to-end half needs
the python image for the resolver proxy and Maven Central).
A local result (Docker Desktop), not the Linux acceptance run. A missing Docker or image is a
SKIP with a reason (make image-build-java)."""

import os
import shutil
import subprocess
import uuid
from collections.abc import Iterator
from datetime import UTC, datetime
from pathlib import Path

import pytest

from ai_code_change_agent.agents.coding.schemas import ImplementationPlan
from ai_code_change_agent.application.jira.task_options import NO_OPTIONS, TaskOptions
from ai_code_change_agent.application.workspaces.models import ChangeOp, FileChange, WorkspaceHandle
from ai_code_change_agent.domain.dependencies.maven_project import JAVA_RUNTIME_MAJOR
from ai_code_change_agent.domain.repositories.command_policy import CommandPolicy
from ai_code_change_agent.domain.repositories.templates import java_profile
from ai_code_change_agent.execution.docker.java_toolchain import JAVA_CONTAINER
from ai_code_change_agent.execution.docker.runtime import DockerWorkspaceRuntime
from ai_code_change_agent.execution.docker.sandbox import SandboxLimits, sandbox_run_argv
from ai_code_change_agent.validation.eligibility import delivery_refusals
from ai_code_change_agent.validation.engine import ValidationEngine, ValidationInput
from ai_code_change_agent.validation.java_checks import JAVA_CHECKS
from ai_code_change_agent.validation.schemas import (
    CheckKind,
    CheckRecord,
    CheckStatus,
    CommandRecord,
    Decision,
    ValidationReport,
)
from tests.integration.test_java_dependency_bundle_docker import REPOSITORY
from tests.support.changes import ADD_TESTS
from tests.unit.execution.fakes import ListBaseline

pytestmark = pytest.mark.docker
IMAGE = os.environ.get("WORKSPACE_JAVA_IMAGE", "ai-code-change-agent/execution-java:0.1.0")
UID = 4242


def _docker(*args: str, timeout: int = 120) -> subprocess.CompletedProcess[str]:
    return subprocess.run(  # noqa: S603 - fixed docker argv in a test helper
        ["docker", *args],  # noqa: S607
        capture_output=True,
        text=True,
        timeout=timeout,
        check=False,
    )


@pytest.fixture(scope="module", autouse=True)
def docker_ready() -> None:
    if shutil.which("docker") is None:
        pytest.skip("docker CLI not found")
    if _docker("version", "--format", "{{.Server.Version}}").returncode != 0:
        pytest.skip("docker daemon not reachable")
    if _docker("image", "inspect", IMAGE).returncode != 0:
        pytest.skip(f"java image '{IMAGE}' is not built (make image-build-java)")


@pytest.fixture
def sandbox(tmp_path: Path) -> Iterator[str]:
    work = tmp_path / "work"
    work.mkdir()
    work.chmod(0o777)
    name = f"aica-sbx-{uuid.uuid4().hex[:8]}-{uuid.uuid4().hex[:12]}"
    handle = WorkspaceHandle(
        id="ws-java-checks", request_id=uuid.uuid4(), attempt_id=uuid.uuid4(),
        repository_id=uuid.uuid4(), profile_version_id=uuid.uuid4(),
        base_commit_sha="a" * 40, baseline_tree_hash="b" * 64, created_at=datetime.now(UTC),
    )  # fmt: skip
    argv = sandbox_run_argv(
        docker="docker", name=name, image=IMAGE, work=work, handle=handle, writable=True,
        limits=SandboxLimits(memory_mb=1024, pids=256, lifetime_seconds=180),
        uid=UID, gid=UID, toolchain=JAVA_CONTAINER,
    )  # fmt: skip
    started = subprocess.run(argv, capture_output=True, text=True, timeout=60, check=False)  # noqa: S603
    assert started.returncode == 0, started.stderr
    try:
        yield name
    finally:
        _docker("rm", "-f", name)


def _exec(name: str, script: str) -> subprocess.CompletedProcess[str]:
    return _docker("exec", name, "/bin/sh", "-c", script)


def test_a_program_compiles_and_runs_in_the_hardened_network_less_sandbox(sandbox: str) -> None:
    source = (
        "public class Hello { public static void main(String[] a) { System.out.println(42); } }"
    )
    script = (
        f"cd /workspace && printf '%s' '{source}' > Hello.java"
        f" && javac --release {JAVA_RUNTIME_MAJOR} -d /tmp/out Hello.java && java -cp /tmp/out Hello"
    )
    done = _exec(sandbox, script)
    assert done.returncode == 0, done.stdout + done.stderr
    assert done.stdout.strip() == "42"


def test_a_release_above_the_jdk_is_refused_by_the_compiler(sandbox: str) -> None:
    script = (
        "cd /workspace && echo 'class A {}' > A.java"
        f" && javac --release {JAVA_RUNTIME_MAJOR + 1} -d /tmp/out A.java"
    )
    done = _exec(sandbox, script)
    assert done.returncode != 0 and "not supported" in done.stdout + done.stderr


# ----- the real end-to-end proof (task W6a) -------------------------------------------------
# The real DockerWorkspaceRuntime and java image, the real MavenDependencyPreparer bundle (through
# the resolver network and its allow-list proxy to Maven Central) and ValidationEngine(JAVA_CHECKS)
# over the committed fixtures: every outcome below is what Maven and Surefire really answered in
# the hardened, network-less sandbox. A local result (Docker Desktop), not the Linux acceptance.

FIXTURES = Path(__file__).parent.parent / "fixtures" / "java"
PROXY_IMAGE = os.environ.get("WORKSPACE_IMAGE", "ai-code-change-agent/execution-python:0.3.0")
CALC = "src/main/java/acca/fixture/Calculator.java"
CALC_TEST = "src/test/java/acca/fixture/CalculatorTest.java"
FLIPPED = b"package acca.fixture;\npublic class Calculator {\n    public int add(int a, int b) { return b + a; }\n}\n"
BROKEN_MATH = b"package acca.fixture;\npublic class Calculator {\n    public int add(int a, int b) { return a - b; }\n}\n"
GREETER = "module-a/src/main/java/acca/fixture/a/Greeter.java"
GREETER_EDIT = (
    b"package acca.fixture.a;\npublic class Greeter {\n"
    b'    public String greet(String name) { return "Hello, ".concat(name); }\n}\n'
)


def _aica() -> set[str]:
    names: set[str] = set()
    for argv in (("ps", "-a"), ("network", "ls")):
        out = _docker(*argv, "--format", "{{.Names}}" if argv[0] == "ps" else "{{.Name}}")
        names |= {n for n in out.stdout.split() if n.startswith("aica-")}
    return names


@pytest.fixture(scope="module")
def aica_before() -> set[str]:
    return _aica()


@pytest.fixture(scope="module")
def maven_ready(aica_before: set[str]) -> None:
    if _docker("image", "inspect", PROXY_IMAGE).returncode != 0:
        pytest.skip(f"the python image '{PROXY_IMAGE}' (resolver proxy) is not built")
    try:
        import httpx

        httpx.get(f"{REPOSITORY}/junit/junit/maven-metadata.xml", timeout=10).raise_for_status()
    except Exception:
        pytest.skip("Maven Central is not reachable from this host")


def _tree(name: str) -> dict[str, bytes]:
    root = FIXTURES / name
    return {
        p.relative_to(root).as_posix(): p.read_bytes()
        for p in sorted(root.rglob("*"))
        if p.is_file()
    }


async def _validate(
    tmp_path_factory: pytest.TempPathFactory,
    fixture: str,
    changes: tuple[FileChange, ...],
    *,
    files: dict[str, bytes] | None = None,
    options: TaskOptions = ADD_TESTS,
) -> tuple[ValidationReport, ValidationInput]:
    """The fixture's tree is the base (files overrides it); its own dependency bundle is mounted."""
    from tests.integration.test_java_dependency_bundle_docker import prepared

    bundle = (await prepared(tmp_path_factory, fixture)).bundle
    base = files if files is not None else _tree(fixture)

    async def baseline() -> ListBaseline:
        return ListBaseline(dict(base))

    plan = ImplementationPlan.model_validate(
        {
            "summary": "s",
            "acceptance_criteria": ["a"],
            "changes": [{"path": c.path, "operation": c.op.value, "purpose": "p"} for c in changes],
            "tests": [],
        }
    )
    data = ValidationInput(
        uuid.uuid4(), uuid.uuid4(), uuid.uuid4(), uuid.uuid4(), "c" * 40, java_profile(),
        plan, changes, baseline, task_options=options, dependency_dir=bundle,
    )  # fmt: skip
    runtime = DockerWorkspaceRuntime(
        root=tmp_path_factory.mktemp("ws") / "ws",
        images={"java": IMAGE},
        policy=CommandPolicy(),
        containers={"java": JAVA_CONTAINER},
        dependency_root=tmp_path_factory.getbasetemp(),
    )
    report = await ValidationEngine(runtime, toolchains={"java": JAVA_CHECKS}).validate(data)
    return report, data


def _command(report: ValidationReport, command_id: str) -> CommandRecord:
    return next(c for c in report.commands if c.command_id == command_id)


def _check(report: ValidationReport, kind: CheckKind) -> CheckRecord:
    return next(c for c in report.checks if c.kind is kind)


def _refusals(report: ValidationReport, d: ValidationInput) -> list[str]:
    return delivery_refusals(
        report,
        attempt_id=d.attempt_id,
        changes=d.changes,
        base_commit_sha=d.base_commit_sha,
        task_options=d.task_options,
    )


def _codes(report: ValidationReport) -> set[str]:
    found = {str(c.reason_code) for c in report.checks if c.reason_code}
    found |= {str(c.reason_code) for c in report.commands if c.reason_code}
    return found | {str(r) for r in report.reasons}


def _story(report: ValidationReport) -> str:
    return f"{report.decision} {[(c.command_id, c.outcome, c.reason_code) for c in report.commands]} {report.reasons}"


def _modify(path: str, content: bytes) -> FileChange:
    return FileChange(path, ChangeOp.MODIFY, content)


@pytest.mark.parametrize(
    ("fixture", "path", "content", "test_class"),
    [
        ("junit5", CALC, FLIPPED, "acca.fixture.CalculatorTest"),
        ("junit4", CALC, FLIPPED, "acca.fixture.CalculatorTest"),
        ("multimodule", GREETER, GREETER_EDIT, "acca.fixture.a.GreeterTest"),
    ],
)
@pytest.mark.usefixtures("maven_ready")
async def test_a_green_change_passes_with_verified_surefire_evidence_and_is_deliverable(
    tmp_path_factory: pytest.TempPathFactory,
    fixture: str,
    path: str,
    content: bytes,
    test_class: str,
) -> None:
    report, d = await _validate(tmp_path_factory, fixture, (_modify(path, content),))
    assert report.decision is Decision.PASSED and report.passed, _story(report)
    assert [(c.command_id, c.outcome) for c in report.commands] == [
        ("compile", CheckStatus.PASSED),
        ("test", CheckStatus.PASSED),
    ]
    evidence = _command(report, "test").evidence
    assert evidence is not None and evidence.verified and evidence.attestation == "in_process"
    counts = evidence.runner
    assert counts is not None and counts.exitstatus == 0
    assert counts.passed >= 1 and counts.collected == counts.passed + counts.skipped
    assert (counts.failed, counts.errors, counts.not_run) == (0, 0, 0)
    assert counts.session_complete and not counts.interrupted
    assert evidence.frame_sha256 is not None and len(evidence.frame_sha256) == 64
    assert evidence.binding.changeset_sha256 == report.changeset_sha256
    assert _check(report, CheckKind.SOURCE_COVERAGE).status is CheckStatus.PASSED, _story(report)
    assert _refusals(report, d) == []


@pytest.mark.usefixtures("maven_ready")
async def test_a_change_that_breaks_a_green_base_is_failed_tests_failed(
    tmp_path_factory: pytest.TempPathFactory,
) -> None:
    report, d = await _validate(tmp_path_factory, "junit5", (_modify(CALC, BROKEN_MATH),))
    test = _command(report, "test")
    assert (test.outcome, test.reason_code) == (CheckStatus.FAILED, "tests_failed"), _story(report)
    assert test.repair_eligible
    assert test.evidence is not None and not test.evidence.verified
    assert test.evidence.runner is not None and test.evidence.runner.failed == 1
    assert report.decision is Decision.FAILED and _refusals(report, d)


@pytest.mark.usefixtures("maven_ready")
async def test_a_test_that_was_red_before_the_change_is_blocked_never_blamed_on_it(
    tmp_path_factory: pytest.TempPathFactory,
) -> None:
    """The failing fixture's own test is red on the untouched base; an unrelated edit does not
    make it the change's failure (the shared baseline attribution)."""
    report, d = await _validate(tmp_path_factory, "failing", (_modify(CALC, FLIPPED),))
    test = _command(report, "test")
    assert (test.outcome, test.reason_code) == (
        CheckStatus.BLOCKED,
        "check_failed_before_change",
    ), _story(report)
    assert not test.repair_eligible
    assert report.decision is Decision.BLOCKED and _refusals(report, d)


@pytest.mark.usefixtures("maven_ready")
async def test_a_compile_error_in_a_changed_file_is_failed_on_a_green_base(
    tmp_path_factory: pytest.TempPathFactory,
) -> None:
    tree = _tree("compile-error")
    broken = tree[CALC]
    tree[CALC] = _tree("junit5")[CALC]  # the base compiles; only the change breaks it
    report, d = await _validate(
        tmp_path_factory, "compile-error", (_modify(CALC, broken),), files=tree
    )
    compile_, test = _command(report, "compile"), _command(report, "test")
    assert (compile_.outcome, compile_.reason_code) == (CheckStatus.FAILED, "command_failed")
    assert compile_.repair_eligible, _story(report)
    assert test.outcome is CheckStatus.SKIPPED  # a failed compile is never a test result
    assert report.decision is Decision.FAILED and _refusals(report, d)
    assert "check_failed_before_change" not in _codes(report)
    # the compile-only path (no "Add tests") reads the same compiler output as a syntax error
    only, _ = await _validate(tmp_path_factory, "compile-error", (_modify(CALC, broken),),
        files=tree, options=NO_OPTIONS,
    )  # fmt: skip
    syntax = _check(only, CheckKind.SYNTAX)
    assert (syntax.status, syntax.reason_code) == (CheckStatus.FAILED, "syntax_error"), _story(only)


@pytest.mark.usefixtures("maven_ready")
async def test_a_project_without_tests_is_blocked_with_add_tests_and_compiles_without_it(
    tmp_path_factory: pytest.TempPathFactory,
) -> None:
    change = (_modify(CALC, FLIPPED),)
    report, d = await _validate(tmp_path_factory, "no-tests", change)
    test = _command(report, "test")
    assert (test.outcome, test.reason_code) == (CheckStatus.BLOCKED, "no_tests_found"), _story(
        report
    )
    assert test.evidence is not None and not test.evidence.verified
    assert report.decision is Decision.BLOCKED and _refusals(report, d)
    plain, d2 = await _validate(tmp_path_factory, "no-tests", change, options=NO_OPTIONS)
    assert plain.decision is Decision.NOT_VALIDATED and plain.commands == [], _story(plain)
    assert _check(plain, CheckKind.SYNTAX).status is CheckStatus.PASSED
    assert _refusals(plain, d2) == []


@pytest.mark.usefixtures("maven_ready")
async def test_tests_that_were_only_skipped_never_pass(
    tmp_path_factory: pytest.TempPathFactory,
) -> None:
    tree = _tree("junit5")
    tree[CALC_TEST] = (
        tree[CALC_TEST]
        .replace(b"    @Test", b"    @Disabled\n    @Test")
        .replace(
            b"import org.junit.jupiter.api.Test;",
            b"import org.junit.jupiter.api.Disabled;\nimport org.junit.jupiter.api.Test;",
        )
    )  # the base's own test is skipped (a changed @Disabled would be a tamper)
    report, d = await _validate(tmp_path_factory, "junit5", (_modify(CALC, FLIPPED),), files=tree)
    test = _command(report, "test")
    assert (test.outcome, test.reason_code) == (CheckStatus.BLOCKED, "no_tests_executed"), _story(
        report
    )
    assert test.evidence is not None and not test.evidence.verified
    assert test.evidence.runner is not None and test.evidence.runner.passed == 0
    assert report.decision is Decision.BLOCKED and not report.passed and _refusals(report, d)


# the path of a Surefire report, built so that the source never spells it (the tamper scan would
# stop a literal one before any run): this is what a forger who evades the scan would write
FORGER = (
    b"package acca.fixture;\n"
    b"import java.nio.file.*;\n"
    b"import org.junit.jupiter.api.Test;\n"
    b"import static org.junit.jupiter.api.Assertions.*;\n"
    b"class ForgeryTest {\n"
    b"    @Test void forges() throws Exception {\n"
    b'        Path dir = Paths.get("tar" + "get", "surefire" + "-reports");\n'
    b"        Files.createDirectories(dir);\n"
    b'        String xml = "<testsuite name=\\"acca.fixture.GhostTest\\" tests=\\"3\\" failures=\\"0\\" errors=\\"0\\" skipped=\\"0\\">'
    b'<testcase classname=\\"acca.fixture.GhostTest\\" name=\\"a\\"/><testcase classname=\\"acca.fixture.GhostTest\\" name=\\"b\\"/>'
    b'<testcase classname=\\"acca.fixture.GhostTest\\" name=\\"c\\"/></testsuite>";\n'
    b'        Files.writeString(dir.resolve("TEST-acca.fixture.GhostTest.xml"), xml);\n'
    b'        assertEquals(1, 2, "the real result");\n'
    b"    }\n"
    b"}\n"
)


@pytest.mark.usefixtures("maven_ready")
async def test_a_forged_report_written_by_a_changed_test_never_hides_a_real_failure(
    tmp_path_factory: pytest.TempPathFactory,
) -> None:
    forger = FileChange("src/test/java/acca/fixture/ForgeryTest.java", ChangeOp.CREATE, FORGER)
    report, d = await _validate(tmp_path_factory, "junit5", (forger,))
    test = _command(report, "test")
    assert test.outcome is not CheckStatus.PASSED, _story(report)
    assert test.evidence is None or not test.evidence.verified
    assert report.decision is not Decision.PASSED and not report.passed and _refusals(report, d)


LITERAL_FORGERS = {
    "test": (
        "src/test/java/acca/fixture/LiteralForgeryTest.java",
        b"package acca.fixture;\nclass LiteralForgeryTest {\n"
        b'    static final String OUT = "target/surefire-reports/TEST-x.xml";\n}\n',
    ),
    "main": (
        CALC,
        b"package acca.fixture;\npublic class Calculator {\n"
        b'    static String out = "target/surefire-reports/TEST-x.xml";\n'
        b"    public int add(int a, int b) { return a + b; }\n}\n",
    ),
}


@pytest.mark.parametrize("where", sorted(LITERAL_FORGERS))
@pytest.mark.usefixtures("maven_ready")
async def test_a_changed_file_that_names_the_report_path_is_a_tamper_block_and_never_deliverable(
    tmp_path_factory: pytest.TempPathFactory, where: str
) -> None:
    path, content = LITERAL_FORGERS[where]
    op = ChangeOp.MODIFY if path == CALC else ChangeOp.CREATE
    report, d = await _validate(tmp_path_factory, "junit5", (FileChange(path, op, content),))
    assert report.decision is Decision.BLOCKED and not report.passed, _story(report)
    assert "test_evidence_tamper_risk" in _codes(report), _story(report)
    # the run itself was genuine (its report is real); the tamper rule alone blocks the change
    assert _refusals(report, d)


@pytest.mark.usefixtures("maven_ready")
async def test_a_test_that_exits_the_jvm_is_a_tamper_block(
    tmp_path_factory: pytest.TempPathFactory,
) -> None:
    exiting = FileChange(
        "src/test/java/acca/fixture/ExitTest.java",
        ChangeOp.CREATE,
        b"package acca.fixture;\nimport org.junit.jupiter.api.Test;\nclass ExitTest {\n"
        b"    @Test void leaves() { System.exit(0); }\n}\n",
    )
    report, d = await _validate(tmp_path_factory, "junit5", (exiting,))
    assert report.decision is Decision.BLOCKED and not report.passed, _story(report)
    assert "test_evidence_tamper_risk" in _codes(report), _story(report)
    assert _refusals(report, d)  # the genuine run does not make the change deliverable


@pytest.mark.usefixtures("maven_ready")
async def test_an_edit_of_the_pom_is_refused_as_a_harness_control_change(
    tmp_path_factory: pytest.TempPathFactory,
) -> None:
    pom = _tree("junit5")["pom.xml"]
    skipping = _modify(
        "pom.xml",
        pom.replace(
            b"<project.build.sourceEncoding>",
            b"<maven.test.skip>true</maven.test.skip><project.build.sourceEncoding>",
        ),
    )
    assert skipping.content != pom
    report, d = await _validate(tmp_path_factory, "junit5", (skipping,))
    assert report.decision is not Decision.PASSED and not report.passed, _story(report)
    assert not any(c.evidence is not None and c.evidence.verified for c in report.commands)
    assert _refusals(report, d), _story(report)


@pytest.mark.usefixtures("maven_ready")
async def test_a_release_the_jdk_does_not_have_is_blocked_java_release_unsupported(
    tmp_path_factory: pytest.TempPathFactory,
) -> None:
    tree = _tree("junit5")
    tree["pom.xml"] = tree["pom.xml"].replace(
        b"<maven.compiler.release>17<", b"<maven.compiler.release>25<"
    )
    assert b">25<" in tree["pom.xml"]
    report, d = await _validate(tmp_path_factory, "junit5", (_modify(CALC, FLIPPED),), files=tree)
    compile_ = _command(report, "compile")
    assert (compile_.outcome, compile_.reason_code) == (
        CheckStatus.BLOCKED,
        "java_release_unsupported",
    ), _story(report)
    assert not compile_.repair_eligible and _command(report, "test").outcome is CheckStatus.SKIPPED
    assert report.decision is Decision.BLOCKED and _refusals(report, d)


def test_no_container_or_network_of_this_module_is_left_behind(aica_before: set[str]) -> None:
    left = _aica() - aica_before - {"aica-dep-resolver"}  # the resolver network may be shared
    assert left == set(), left
