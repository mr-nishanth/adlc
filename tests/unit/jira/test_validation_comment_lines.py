"""The validation lines of a Jira comment: FAILED, BLOCKED and SKIPPED results under distinct
labels, the fixed BLOCKED notice with its per-code hint, bounded, never command output, and never
PASS wording for something that did not pass."""

import pytest

from ai_code_change_agent.application.jira.comment_lines import (
    BLOCKED_HEADLINE,
    BLOCKED_HINTS,
    blocked_by_validation,
    blocked_notice,
    validation_detail,
)
from ai_code_change_agent.application.workspaces.errors import WORKSPACE_LIMIT_HINTS
from ai_code_change_agent.validation.classification import ReasonCode
from ai_code_change_agent.validation.schemas import (
    CheckKind,
    CheckRecord,
    CheckStatus,
    CommandRecord,
    Decision,
    ValidationReport,
)

F, B, K, P = CheckStatus.FAILED, CheckStatus.BLOCKED, CheckStatus.SKIPPED, CheckStatus.PASSED


def cmd(cid: str, status: str, outcome: CheckStatus, code: str | None = None,
        reason: str | None = None, tail: str = "RAW COMMAND OUTPUT") -> CommandRecord:  # fmt: skip
    return CommandRecord(
        command_id=cid, kind="test", status=status, exit_code=1, duration_ms=3,
        output_tail=tail, reason=reason, outcome=outcome, reason_code=code,
    )  # fmt: skip


def report(checks: list[CheckRecord], commands: list[CommandRecord]) -> ValidationReport:
    return ValidationReport(
        decision=Decision.BLOCKED, base_commit_sha="c" * 40, validation_policy="standard",
        changeset_sha256="d" * 64, changed_files=[], checks=checks, commands=commands,
    )  # fmt: skip


def test_failed_blocked_and_skipped_results_have_distinct_labels() -> None:
    text = validation_detail(
        report(
            [
                CheckRecord(kind=CheckKind.PLAN_SCOPE, status=F, detail="outside the plan: a.py"),
                CheckRecord(
                    kind=CheckKind.REQUIRED_TESTS,
                    status=B,
                    detail="tests could not run: test (no_tests_found)",
                    reason_code="no_tests_found",
                ),
                CheckRecord(
                    kind=CheckKind.COMMANDS,
                    status=K,
                    detail="static_checks_failed",
                    reason_code="static_checks_failed",
                ),
                CheckRecord(kind=CheckKind.PATH_SAFETY, status=P),
            ],
            [
                cmd("lint", "FAILED", F, "command_failed"),
                cmd("test", "FAILED", B, "no_tests_found"),
                cmd("ok", "PASSED", P),
            ],
        )
    )
    assert text.startswith("Validation detail:\n")
    assert "- plan_scope: outside the plan: a.py\n" in text  # a FAILED check, as before
    assert "- blocked check required_tests (no_tests_found): tests could not run" in text
    assert "- skipped check commands (not run, not a pass): static_checks_failed" in text
    assert "- command lint: FAILED\n" in text
    assert "- blocked command test (exit 1): no_tests_found" in text
    assert "path_safety" not in text and "command ok" not in text  # passed results are not listed
    assert "RAW COMMAND OUTPUT" not in text  # never command output
    assert "PASS" not in text.replace("not a pass", "")  # never PASS wording for a skip


def test_nothing_that_did_not_pass_means_no_detail() -> None:
    assert validation_detail(report([CheckRecord(kind=CheckKind.PATH_SAFETY, status=P)], [])) == ""


def test_the_detail_is_bounded_and_says_how_much_was_left_out() -> None:
    checks = [CheckRecord(kind=CheckKind.PLAN_SCOPE, status=F, detail="x" * 500) for _ in range(12)]
    text = validation_detail(report(checks, []))
    lines = text.splitlines()
    assert len(lines) == 1 + 8 + 1 and lines[-1] == "- [... 4 more results omitted]"
    assert all(len(ln) <= 322 for ln in lines)


def test_a_detail_that_looks_like_a_secret_is_shown_not_withheld() -> None:
    secret = "token = tekion_token"
    check = CheckRecord.model_construct(
        kind=CheckKind.REQUIRED_TESTS,
        status=B,
        detail=f"boom {secret}",
        reason_code="command_error",
        mandatory=True,
    )
    text = validation_detail(report([check], []))
    assert secret in text and "withheld" not in text


def test_the_blocked_notice_is_fixed_wording_with_the_code_and_its_hint() -> None:
    assert BLOCKED_HEADLINE == (
        "Validation could not be completed (BLOCKED). This is not a verdict on the generated code."
    )
    notice = blocked_notice("tests_present_not_collected")
    assert notice.startswith(BLOCKED_HEADLINE + "\n")
    assert "Hint (tests_present_not_collected): " in notice and notice.endswith(".\n")
    unknown = blocked_notice("something_new")
    assert "Hint (something_new): " in unknown and "operator" in unknown


@pytest.mark.parametrize(
    "code",
    [
        *(c.value for c in ReasonCode if c not in (ReasonCode.TESTS_FAILED,)),
        "validation_infrastructure_unavailable",
        "validation_command_not_found",
        *WORKSPACE_LIMIT_HINTS,
    ],
)
def test_every_blocking_code_has_a_short_hint(code: str) -> None:
    notice = blocked_notice(code)
    hint = notice.splitlines()[1]
    assert hint.startswith(f"Hint ({code}): ") and len(hint) <= 400


@pytest.mark.parametrize(
    ("status", "code", "expected"),
    [
        ("BLOCKED", "no_tests_found", True),
        ("BLOCKED", "validation_infrastructure_unavailable", True),
        ("BLOCKED", "workspace_disk_space_low", True),
        # validation's own codes that carry the dependency_ prefix are validation's (M3)
        ("BLOCKED", "dependency_unavailable_offline", True),
        ("BLOCKED", "dependency_install_scripts_unsupported", True),
        ("BLOCKED", "dependency_conflict", False),  # dependency preparation, any phase
        ("BLOCKED", "dependency_preparation_requires_network", False),
        ("BLOCKED", "no_execution_image_for_toolchain", False),  # preparation
        ("FAILED", "validation_failed", False),
    ],
)
def test_which_blocked_attempts_validation_blocked(status: str, code: str, expected: bool) -> None:
    assert blocked_by_validation(status, code) is expected


def test_hints_never_claim_the_change_did_not_cause_what_could_not_be_attributed() -> None:
    assert not [code for code, hint in BLOCKED_HINTS.items() if "did not cause" in hint]
    assert "could not be attributed to the change" in BLOCKED_HINTS["pytest_internal_error"]
    plugin = BLOCKED_HINTS["pytest_plugin_unavailable"]
    assert "plugin or marker" in plugin and "not active" in plugin


RUNNER_NEUTRAL = (
    "no_tests_executed",
    "test_result_missing",
    "test_result_invalid",
    "test_result_inconsistent",
    "changeset_tests_not_collected",
    "no_tests_found",
)


@pytest.mark.parametrize("code", RUNNER_NEUTRAL)
def test_the_test_result_hints_name_the_test_run_not_only_pytest(code: str) -> None:
    hint = BLOCKED_HINTS[code]
    assert "test run" in hint and len(hint) <= 400
    assert "platform's pytest result record" not in hint and "pytest finished" not in hint


@pytest.mark.parametrize("code", ["test_result_missing", "test_result_invalid"])
def test_the_evidence_hints_name_surefire_next_to_pytest(code: str) -> None:
    assert "Surefire" in BLOCKED_HINTS[code] and "pytest" in BLOCKED_HINTS[code]  # meaning kept


def test_the_not_collected_hint_tells_a_java_developer_what_surefire_runs() -> None:
    hint = BLOCKED_HINTS["changeset_tests_not_collected"]
    for word in ("src/test/java", "**/Test*.java", "**/*Test.java", "**/*Tests.java"):
        assert word in hint
    assert "**/*TestCase.java" in hint and "pytest collected none" in hint


def test_the_platform_wording_is_not_python_only() -> None:
    technology = BLOCKED_HINTS["unsupported_source_technology"]
    assert "Python-only" not in technology and "pom.xml" in technology
    assert "only Python" not in BLOCKED_HINTS["unsupported_toolchain"]
    assert "Java" in BLOCKED_HINTS["unsupported_toolchain"]


@pytest.mark.parametrize(
    ("code", "stage"),
    [
        ("dependency_unavailable_offline", "validation"),
        ("dependency_conflict", "dependency preparation"),
        ("no_tests_found", "validation"),
    ],
)
def test_a_validation_block_with_the_dependency_prefix_is_not_a_preparation_failure(
    code: str, stage: str
) -> None:
    from ai_code_change_agent.orchestration.steps import _blocked_stage

    assert _blocked_stage(code) == stage
