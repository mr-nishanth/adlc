"""The Java validation toolchain (Maven): compile, test, Surefire evidence and baseline attribution.

For a Story asking for tests the profile's commands run in order: `mvn test-compile` (BUILD) then
`mvn test` (TEST). A compile that does not pass stops the run: the test command is recorded
SKIPPED and never started, so a red compile can never read as a test result. Without "Add tests"
only the compile runs (`syntax_check`): test-compile covers main and test sources.

Test evidence (R8): nothing is captured through a launcher. After `mvn test` the Surefire reports
THIS run wrote (validation/surefire.py) are read from the work tree through the runtime and become
the existing `ResultEvidence`: counts from the reports, attestation "in_process" (reported by the
run itself, the trust level of the pytest plugin: docs/SECURITY.md), the digest of exactly the
reports read, and the change's own tests (`ChangesetTests`). A test command PASSES only when it
exited 0, every report parsed, no test failed or errored and at least one test executed and passed;
a skipped test is counted as skipped and never as passed, an all-skipped run is not a pass, and a
run that exited 0 with no executed test is the no-tests reason (BLOCKED, never a pass or a
failure). The "Add tests" rule (a story that asks for tests passes only when a test of the change
passed) is the shared `changeset_requirement`, applied once after every command ran.

Outcomes are read from the exit code, the Surefire reports and Maven's own `[ERROR]` lines; the
harmless Jansi native-library noise is ignored. Offline-missing dependencies and an unsupported
`--release` are the environment's (BLOCKED), a compile error or a failed test is the change's
(FAILED, repairable), a forked JVM crash is BLOCKED `command_killed`.

Baseline attribution (R9, validation/baseline_attribution.py): a required command that failed with
`tests_failed` or `command_failed` is run once more on the untouched base tree; red there too is
BLOCKED `check_failed_before_change`, no verdict there is `check_baseline_unavailable`, green there
keeps FAILED. A failure whose output names a file the change added, modified or deleted is never
attributed: that is the change's.
"""

import asyncio
import hashlib
import re
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from datetime import UTC, datetime
from typing import Literal

from ai_code_change_agent.application.artifacts.redaction import storable_text
from ai_code_change_agent.application.workspaces.errors import CommandBlockedError, WorkspaceError
from ai_code_change_agent.application.workspaces.models import (
    ApprovedCommand,
    ChangeOp,
    CommandResult,
    CommandStatus,
    FileChange,
    TreeManifest,
)
from ai_code_change_agent.application.workspaces.paths import is_test_harness_control
from ai_code_change_agent.application.workspaces.policy import authorise_command
from ai_code_change_agent.domain.repositories.command_policy import CommandKind
from ai_code_change_agent.validation.adapter import ChecksContext, ChecksRun
from ai_code_change_agent.validation.baseline_attribution import failed_before_change
from ai_code_change_agent.validation.classification import (
    _ANSI,
    Classification,
    ReasonCode,
    classify,
    error_code,
)
from ai_code_change_agent.validation.git_inspector import changeset_sha256
from ai_code_change_agent.validation.java_coverage import JavaEvidence, evaluate, needs_test_sources
from ai_code_change_agent.validation.schemas import (
    OUTPUT_TAIL_MAX,
    ChangesetTests,
    CheckKind,
    CheckRecord,
    CheckStatus,
    CommandRecord,
    EvidenceBinding,
    ResultEvidence,
    RunnerCounts,
)
from ai_code_change_agent.validation.source_coverage import (
    MAX_FILE_BYTES,
    MAX_TREE_BYTES,
    MAX_TREE_FILES,
)
from ai_code_change_agent.validation.surefire import (
    SurefireSummary,
    fresh_reports,
    limit_exceeded,
    summarise,
)
from ai_code_change_agent.validation.task_options_rules import JAVA_TEST_PLACE, is_test_path
from ai_code_change_agent.validation.test_evidence import Verdict, changeset_requirement
from ai_code_change_agent.validation.test_runner import VALIDATION_KINDS, _binding, _not_executed

_P, _F, _B = CheckStatus.PASSED, CheckStatus.FAILED, CheckStatus.BLOCKED
_R = ReasonCode

# Failures a red repository can cause on its own: tests and commands. Never a timeout, a killed
# JVM or an environment outcome (those have no verdict to compare), and never a failure that names
# a file of the change (names_changed_file).
ATTRIBUTABLE = frozenset({_R.TESTS_FAILED.value, _R.COMMAND_FAILED.value})
SYNTAX_COMMAND_KIND = CommandKind.BUILD

# Maven's own words (docs: .work/JAVA-SPIKE.md section 5, Maven 3.9, compiler 3.15, surefire 3.5),
# read only from `[ERROR]` lines so that a test's own printing cannot move a result.
_ERROR_LINE = "[ERROR]"
OFFLINE_MARKERS = re.compile(
    r"Could not resolve dependencies"
    r"|Cannot access \S+ \(\S+\) in offline mode"
    r"|The following artifacts could not be resolved"
)
# the same words as the release rows of execution/docker/maven_dependencies.py (pinned by a test)
RELEASE_MARKERS = re.compile(
    r"release version \S+ not supported|invalid target release|invalid source release"
    r"|is no longer supported"
)
COMPILE_MARKERS = re.compile(r"COMPILATION ERROR|Compilation failure")
CRASH_MARKERS = re.compile(
    r"The forked VM terminated without properly saying goodbye|Crashed tests:|System\.exit called"
)
# Jansi cannot load its native library in a noexec /tmp: stderr noise, never a verdict
JANSI_NOISE = re.compile(r"jansi|Failed to load native library", re.IGNORECASE)
# A test class of the change: a file under src/test/java (any module) that defines a test
TEST_SOURCE = re.compile(JAVA_TEST_PLACE + r"java/.+\.java")
DEFINES_TEST = re.compile(
    rb"@(?:Test|ParameterizedTest|RepeatedTest|TestFactory|TestTemplate)\b|\bextends\s+TestCase\b"
)
JAVA_SOURCE = re.compile(r"(?:.*/)?src/(?:main|test)/java/(?P<name>.+)\.java")


def clean_output(raw: str) -> str:
    """Command output without colour sequences and without the Jansi native-library noise."""
    return "\n".join(
        line for line in _ANSI.sub("", raw).splitlines() if not JANSI_NOISE.search(line)
    )


def error_text(output: str) -> str:
    """The lines Maven itself marks as errors."""
    return "\n".join(line for line in output.splitlines() if line.startswith(_ERROR_LINE))


# Surefire names every class it runs, passing or not, so a new test class is always in the output:
# only a class that failed can attribute a failure.
_PROGRESS_LINE = re.compile(r"^\[\w+\] (?:Running \S+|Tests run: \d+, Failures: 0, Errors: 0, .*)$")


def _without_progress(output: str) -> str:
    return "\n".join(line for line in output.splitlines() if not _PROGRESS_LINE.match(line.strip()))


def names_changed_file(output: str, changes: Sequence[FileChange]) -> bool:
    """Does the failure output name a file the change added, modified or deleted: by its path, or
    for a Java source by its fully qualified class name (a stack frame, a Surefire result line)?
    Such a failure is the change's own and is never attributed to the base tree. Surefire's
    `Running <class>` and all-green `Tests run` lines are ignored: they name every class run."""
    output = _without_progress(output)
    for change in changes:
        names = [re.escape(change.path)]
        source = JAVA_SOURCE.fullmatch(change.path)
        if source is not None:
            names.append(re.escape(source.group("name").replace("/", ".")))
        if re.search(rf"(?<![\w$.-])(?:{'|'.join(names)})(?!\w)", output):
            return True
    return False


def is_java_test_path(path: str) -> bool:
    return TEST_SOURCE.fullmatch(path) is not None


@dataclass(frozen=True)
class _Focus:
    """The test source files the change created (only those that define a test), modified and
    deleted."""

    created: frozenset[str]
    modified: frozenset[str]
    deleted: frozenset[str]
    # the change created or modified a Java test file (by Maven's place, src/test of any
    # module) or a test-harness control: tests the change put there should have run
    touches_tests: bool = False

    @classmethod
    def of(cls, changes: Sequence[FileChange]) -> "_Focus":
        def paths(op: ChangeOp) -> frozenset[str]:
            return frozenset(
                c.path
                for c in changes
                if c.op is op
                and is_java_test_path(c.path)
                and (
                    op is not ChangeOp.CREATE or bool(c.content and DEFINES_TEST.search(c.content))
                )
            )

        touches = any(
            c.op is not ChangeOp.DELETE
            and (
                (c.path.endswith(".java") and is_test_path(c.path))
                or is_test_harness_control(c.path)
            )
            for c in changes
        )
        return cls(paths(ChangeOp.CREATE), paths(ChangeOp.MODIFY), paths(ChangeOp.DELETE), touches)


@dataclass(frozen=True)
class _Before:
    """Nothing is computed on the baseline tree: Maven has no baseline collection to take."""


def _text(result: CommandResult) -> str:
    return clean_output((result.stdout + b"\n" + result.stderr).decode("utf-8", errors="replace"))


def _environment(output: str) -> Classification | None:
    """BLOCKED when Maven says the offline repository or the JDK cannot serve the build."""
    errors = error_text(output)
    if OFFLINE_MARKERS.search(errors):
        return Classification(_B, _R.DEPENDENCY_UNAVAILABLE_OFFLINE)
    if RELEASE_MARKERS.search(errors):
        return Classification(_B, _R.JAVA_RELEASE_UNSUPPORTED)
    return None


def _refine_command(base: Classification, output: str) -> Classification:
    """An ordinary non-zero exit of a compile (or other plain) command, read from Maven's words."""
    if base != Classification(_F, _R.COMMAND_FAILED):
        return base
    return _environment(output) or base


def _ordinary_failure(base: Classification) -> bool:
    return base == Classification(_F, _R.COMMAND_FAILED)


def _counts(exit_code: int | None, summary: SurefireSummary) -> RunnerCounts:
    return RunnerCounts(
        exitstatus=exit_code,
        collected=summary.tests,
        passed=summary.passed,
        failed=summary.failures,
        errors=summary.errors,
        skipped=summary.skipped,
        xfailed=0,
        xpassed=0,
        not_run=0,
        deselected=0,
        session_complete=True,  # every report was read and parsed
        interrupted=False,
    )


def _changeset_tests(
    summary: SurefireSummary, focus: _Focus
) -> tuple[ChangesetTests, bool, frozenset[str]]:
    """(the change's own tests, whether the "Add tests" requirement applies through this command,
    the created test files with a passed test). No baseline is collected for Maven: a change that
    modifies or deletes a test file attributes every test of its created and modified files to it
    ("unavailable", the same fallback as pytest without a baseline collection)."""
    total = passed = 0
    created_passed: set[str] = set()
    for path in sorted(focus.created | focus.modified):
        counts = summary.test_files.get(path)
        if counts is None:
            continue
        total += counts.tests
        passed += counts.passed
        if path in focus.created and counts.passed:
            created_passed.add(path)
    if focus.modified or focus.deleted:
        mode: Literal["baseline", "created_files", "unavailable", "not_required"] = "unavailable"
    elif focus.created:
        mode = "created_files"
    else:
        mode = "not_required"
    tests = ChangesetTests(
        attribution=mode,
        test_files_created=len(focus.created),
        test_files_modified=len(focus.modified),
        test_files_deleted=len(focus.deleted),
        introduced=total,
        introduced_passed=passed,
        removed=0,
    )
    required = bool(focus.created) or total > 0 or (mode == "unavailable" and bool(focus.modified))
    return tests, required, frozenset(created_passed)


def _verdict(summary: SurefireSummary, focus: _Focus) -> Verdict:
    """The verification of a test command that exited 0, from its Surefire reports."""
    if summary.state == "invalid":
        return Verdict(_B, _R.TEST_RESULT_INVALID.value, "invalid", detail=summary.detail)
    if summary.state == "none" or summary.tests == 0:
        # nothing ran. Tests the change itself added or edited that Surefire did not pick up
        # (its default includes: **/Test*.java, **/*Test.java, **/*Tests.java, **/*TestCase.java
        # under src/test/java) are the change's to fix, exactly like pytest collecting none of
        # them; with no such file it is the repository's: no tests to run (BLOCKED)
        verification: Literal["missing", "rejected"] = (
            "missing" if summary.state == "none" else "rejected"
        )
        if focus.touches_tests:
            return Verdict(_F, _R.CHANGESET_TESTS_NOT_COLLECTED.value, verification)
        return Verdict(_B, _R.NO_TESTS_FOUND.value, verification)
    if summary.failures or summary.errors:  # exit 0 with failures: the run contradicts itself
        return Verdict(_B, _R.TEST_RESULT_INCONSISTENT.value, "rejected")
    if summary.passed < 1:  # every test was skipped
        return Verdict(_B, _R.NO_TESTS_EXECUTED.value, "rejected")
    tests, required, created_passed = _changeset_tests(summary, focus)
    return Verdict(_P, None, "verified", tests, required=required, created_passed=created_passed)


def _failed_test(summary: SurefireSummary, output: str) -> Classification:
    """The outcome of a test command that exited non-zero in an ordinary way."""
    if summary.state == "parsed" and (summary.failures or summary.errors):
        return Classification(_F, _R.TESTS_FAILED)
    errors = error_text(output)
    if CRASH_MARKERS.search(errors):
        return Classification(_B, _R.COMMAND_KILLED)
    return _environment(output) or Classification(_F, _R.COMMAND_FAILED)


def _evidence(
    result: CommandResult,
    summary: SurefireSummary | None,
    verdict: Verdict | None,
    binding: EvidenceBinding,
) -> ResultEvidence:
    parsed = summary is not None and summary.state == "parsed"
    return ResultEvidence(
        exit_code=result.exit_code,
        process_status=result.status.value,
        timed_out=result.status is CommandStatus.TIMED_OUT,
        output_truncated=result.output_truncated,
        runner=_counts(result.exit_code, summary) if summary is not None and parsed else None,
        verification=verdict.verification if verdict is not None else "not_evaluated",
        reason_code=verdict.reason_code if verdict is not None else None,
        detail=verdict.detail if verdict is not None else None,
        attestation="in_process" if parsed else None,
        frame_sha256=summary.frame_sha256 if summary is not None and parsed else None,
        binding=binding,
        changeset_tests=verdict.changeset_tests if verdict is not None else None,
    )


async def _read_reports(ctx: ChecksContext, before: TreeManifest) -> SurefireSummary:
    """The Surefire reports this run wrote: listed from the work tree after the run, minus the
    paths that held the same bytes before it (the engine's rebuilt manifest: the runtime offers no
    way to delete files, so staleness is decided by comparing the two listings). A tree that
    cannot be listed or a report that cannot be read is invalid, never a pass."""
    try:
        after = await ctx.runtime.manifest(ctx.handle, "work")
        entries = fresh_reports(before.entries, after.entries)
        if (problem := limit_exceeded(entries)) is not None:
            return SurefireSummary("invalid", problem)
        files = {
            e.path: await ctx.runtime.read_file(ctx.handle, e.path, tree="work", max_bytes=e.size)
            for e in entries
        }
    except (WorkspaceError, OSError):
        return SurefireSummary("invalid", "reports_unreadable")
    for entry in entries:  # the listing and the read must agree: a file changed in between is not
        if hashlib.sha256(files[entry.path]).hexdigest() != entry.sha256:
            return SurefireSummary("invalid", "report_changed")
    return summarise(files)


async def _test_sources(ctx: ChecksContext, rebuilt: TreeManifest) -> Mapping[str, str]:
    """The text of the work tree's test sources (Maven's src/test/java, any module), read before
    any command runs so that nothing a test writes can name a class for it. Read only when the
    change has a Java source to link. Bounded like the Python tree (source_coverage): a file over
    the limit, or one beyond the count or byte budget, or one that cannot be read, is left out: it
    is never a witness."""
    if not needs_test_sources(ctx.data.changes):
        return {}
    texts: dict[str, str] = {}
    total = 0
    paths = sorted(p for p in rebuilt.paths if p.endswith(".java") and TEST_SOURCE.fullmatch(p))
    for path in paths[:MAX_TREE_FILES]:
        try:
            data = await ctx.runtime.read_file(
                ctx.handle, path, tree="work", max_bytes=MAX_FILE_BYTES
            )
        except WorkspaceError:
            continue
        total += len(data)
        if total > MAX_TREE_BYTES:
            break
        texts[path] = data.decode("utf-8", errors="replace")
    return texts


def _record(
    approved: ApprovedCommand,
    result: CommandResult,
    output: str,
    outcome: Classification,
    evidence: ResultEvidence | None,
) -> CommandRecord:
    return CommandRecord(
        command_id=approved.command_id,
        kind=approved.kind.value,
        status=result.status.value,
        exit_code=result.exit_code,
        duration_ms=result.duration_ms,
        output_tail=storable_text(output, OUTPUT_TAIL_MAX),
        reason=result.reason,
        outcome=outcome.outcome,
        reason_code=outcome.reason_code if isinstance(outcome.reason_code, str | None) else None,
        repair_eligible=outcome.outcome is _F,
        evidence=evidence,
        output_truncated=result.output_truncated,
    )


def _blocked(command_id: str, kind: str, code: str) -> CommandRecord:
    return CommandRecord(
        command_id=command_id,
        kind=kind,
        status="BLOCKED",
        exit_code=None,
        duration_ms=0,
        output_tail=code,
        reason=code,
        outcome=_B,
        reason_code=code,
        repair_eligible=False,
    )


def _skipped(command_id: str, kind: str, because: CommandRecord) -> CommandRecord:
    """A command that was not started because a build command before it did not pass."""
    code = because.reason_code or _R.COMMAND_BLOCKED.value
    return CommandRecord(
        command_id=command_id,
        kind=kind,
        status="SKIPPED",
        exit_code=None,
        duration_ms=0,
        output_tail=f"not run: {because.command_id} did not pass",
        reason=None,
        outcome=CheckStatus.SKIPPED,
        reason_code=code,
        repair_eligible=False,
    )


@dataclass
class _Run:
    """What one run_checks call accumulates."""

    records: list[CommandRecord]
    verdicts: list[tuple[int, Verdict]]
    own: set[str]  # command ids whose failure output names a file of the change
    summaries: list[SurefireSummary]
    test_sources: Mapping[str, str]  # the work tree's test sources, read before any command


class JavaChecks:
    """`ValidationToolchain` for Maven repositories."""

    async def before_change(self, ctx: ChecksContext) -> object:
        return _Before()

    async def run_checks(
        self, ctx: ChecksContext, rebuilt: TreeManifest, before: object
    ) -> ChecksRun:
        data = ctx.data
        changes = data.changes
        focus = _Focus.of(changes)
        changeset = changeset_sha256(tuple(changes))
        run = _Run([], [], set(), [], await _test_sources(ctx, rebuilt))
        ordered = sorted(
            (c for c in data.profile.commands if c.kind in VALIDATION_KINDS),
            key=lambda c: VALIDATION_KINDS.index(c.kind),
        )
        for spec in ordered:
            try:
                approved = authorise_command(data.profile, ctx.policy, spec.id)
            except CommandBlockedError as exc:
                run.records.append(_blocked(spec.id, spec.kind.value, error_code(exc)))
                continue
            builds = [r for r in run.records if r.kind == CommandKind.BUILD.value]
            unmet = next((r for r in builds if r.outcome is not _P), None)
            if approved.kind is CommandKind.TEST and unmet is not None:
                run.records.append(_skipped(approved.command_id, approved.kind.value, unmet))
                continue
            await self._run_one(ctx, rebuilt, approved, focus, changeset, run)
        self._judge_changeset_tests(run)
        evidence = self._evidence(run)
        records = await self._attributed(ctx, run)
        return ChecksRun(records, evidence)

    async def _run_one(
        self,
        ctx: ChecksContext,
        rebuilt: TreeManifest,
        approved: ApprovedCommand,
        focus: _Focus,
        changeset: str,
        run: _Run,
    ) -> None:
        changes = ctx.data.changes
        started = datetime.now(UTC)
        result = await ctx.runtime.run_command(ctx.handle, approved)
        ended = datetime.now(UTC)
        output = _text(result)
        base = classify(result.status.value, result.exit_code, result.reason, output, approved.argv)
        base = Classification(base.outcome, base.reason_code)
        if approved.kind is not CommandKind.TEST:
            record = _record(approved, result, output, _refine_command(base, output), None)
        else:
            record = await self._test_record(
                ctx,
                rebuilt,
                approved,
                result,
                output,
                base,
                focus,
                changeset,
                (started, ended),
                run,
            )
        if record.outcome is _F and names_changed_file(output, changes):
            run.own.add(record.command_id)
        run.records.append(record)

    async def _test_record(
        self,
        ctx: ChecksContext,
        rebuilt: TreeManifest,
        approved: ApprovedCommand,
        result: CommandResult,
        output: str,
        base: Classification,
        focus: _Focus,
        changeset: str,
        window: tuple[datetime, datetime],
        run: _Run,
    ) -> CommandRecord:
        passed_run = result.status is CommandStatus.PASSED
        read = passed_run or _ordinary_failure(base)
        summary = await _read_reports(ctx, rebuilt) if read else None
        verdict: Verdict | None = None
        outcome = base
        if passed_run and summary is not None:
            verdict = _verdict(summary, focus)
            assert verdict.outcome is not None  # noqa: S101 - set for an exit 0
            outcome = Classification(verdict.outcome, verdict.reason_code)
        elif summary is not None:
            outcome = _failed_test(summary, output)
        if summary is not None:
            run.summaries.append(summary)
        binding = _binding(
            ctx.handle, approved, changeset, window[0], window[1], result.execution_id
        )
        record = _record(
            approved, result, output, outcome, _evidence(result, summary, verdict, binding)
        )
        if verdict is not None and verdict.verification == "verified":
            run.verdicts.append((len(run.records), verdict))
        return record

    @staticmethod
    def _judge_changeset_tests(run: _Run) -> None:
        """The "Add tests" rule, judged once over every required test command (shared with
        pytest): when the change's requirement applies, at least one of its tests must have
        passed in some command; else the passing commands are BLOCKED
        `changeset_tests_not_executed`."""
        required = [r for r in run.records if r.kind == CommandKind.TEST.value and r.required]
        if all(r.outcome is _P for r in required) and not changeset_requirement(
            [v for _, v in run.verdicts]
        ):
            for index, _ in run.verdicts:
                run.records[index] = _not_executed(run.records[index])

    @staticmethod
    def _evidence(run: _Run) -> JavaEvidence | None:
        classes: set[str] = set()
        files: set[str] = set()
        for index, _ in run.verdicts:
            record = run.records[index]
            ev = record.evidence
            if record.outcome is _P and ev is not None and ev.verified:
                for summary in run.summaries:
                    classes |= summary.passed_classes
                    files |= {p for p, c in summary.test_files.items() if c.passed}
        return (
            JavaEvidence(frozenset(classes), frozenset(files), run.test_sources)
            if classes
            else None
        )

    @staticmethod
    async def _attributed(ctx: ChecksContext, run: _Run) -> list[CommandRecord]:
        """Every required command that failed for an attributable reason and whose output does not
        name a file of the change, run once on the untouched base tree (the work tree is reset:
        this runs after every command and every report read)."""
        out = list(run.records)
        for index, record in enumerate(run.records):
            if not (
                record.required
                and record.outcome is _F
                and record.reason_code in ATTRIBUTABLE
                and record.command_id not in run.own
            ):
                continue
            try:
                command = authorise_command(ctx.data.profile, ctx.policy, record.command_id)
            except CommandBlockedError:  # cannot be run again: the failure stands
                continue
            block = await failed_before_change(ctx, command, " ".join(command.argv))
            if block is None:
                continue
            evidence = record.evidence
            out[index] = record.model_copy(
                update={
                    "outcome": _B,
                    "reason_code": block.reason_code,
                    "repair_eligible": False,
                    "output_tail": f"{block.detail}\n{record.output_tail}"[:OUTPUT_TAIL_MAX],
                    "evidence": None
                    if evidence is None
                    else evidence.model_copy(
                        update={"verification": "rejected", "reason_code": block.reason_code}
                    ),
                }
            )
        return out

    async def syntax_check(self, ctx: ChecksContext) -> CheckRecord:
        """Compile main and test sources (the profile's BUILD command, `mvn test-compile`):
        nothing of the repository's tests runs. A compile error is FAILED (repairable) unless the
        base tree fails the same way; the environment's outcomes (offline, release, timeout, a
        tool or sandbox failure) are BLOCKED."""
        spec = next((c for c in ctx.data.profile.commands if c.kind is SYNTAX_COMMAND_KIND), None)
        if spec is None:
            return _syntax(_B, "the profile has no compile command", _R.SYNTAX_CHECK_INCOMPLETE)
        try:
            command = authorise_command(ctx.data.profile, ctx.policy, spec.id)
        except CommandBlockedError as exc:
            return _syntax(_B, "the compile command is not allowed", error_code(exc))
        result = await ctx.runtime.run_command(ctx.handle, command)
        if result.status is CommandStatus.PASSED:
            return CheckRecord(
                kind=CheckKind.SYNTAX,
                status=_P,
                detail=f"{' '.join(command.argv)}: main and test sources compiled",
            )
        output = _text(result)
        base = classify(result.status.value, result.exit_code, result.reason, output, command.argv)
        outcome = _refine_command(Classification(base.outcome, base.reason_code), output)
        if outcome == Classification(_F, _R.COMMAND_FAILED):
            if not names_changed_file(output, ctx.data.changes):
                block = await failed_before_change(ctx, command, " ".join(command.argv))
                if block is not None:
                    return _syntax(_B, block.detail, block.reason_code)
            code = (
                _R.SYNTAX_ERROR if COMPILE_MARKERS.search(error_text(output)) else _R.COMMAND_FAILED
            )
            return _syntax(_F, output.strip() or "the changed files do not compile", code)
        reason = result.reason or str(outcome.reason_code or _R.SYNTAX_CHECK_INCOMPLETE.value)
        return _syntax(_B, "the changed files could not be compiled", reason)

    async def coverage(
        self, changes: tuple[FileChange, ...], evidence: object | None
    ) -> CheckRecord:
        """Is every changed Java source named by a passed test (validation/java_coverage.py)?
        Never the Python import walker (validation/source_coverage.py)."""
        assert evidence is None or isinstance(evidence, JavaEvidence)  # noqa: S101
        return await asyncio.to_thread(evaluate, changes, evidence)  # off the loop


def _syntax(status: CheckStatus, detail: str, reason: str | ReasonCode) -> CheckRecord:
    code = reason.value if isinstance(reason, ReasonCode) else reason
    return CheckRecord(kind=CheckKind.SYNTAX, status=status, detail=detail, reason_code=code)


JAVA_CHECKS = JavaChecks()
