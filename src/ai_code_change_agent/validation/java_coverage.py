"""Java source coverage: one mandatory check that a validated change's Java sources are really
exercised by the tests that passed (R10; the Python counterpart is validation/source_coverage.py,
which this module never calls).

Pure: the toolchain hands it the change and the `JavaEvidence` of the run: the test source files
(any module) that had a PASSED test in the Surefire reports of this run, and the text of the test
sources as the work tree held them BEFORE any command ran. Static linkage only, never executed: a
changed source counts as exercised when at least one passed test source file contains the class's
simple name (its file name) as a whole word, outside comments. It is not proof that the changed
lines ran: a test that merely names a class passes this check, and a class reached only through
reflection, a framework's string wiring or a service file is not seen (fail closed: such a change
can be BLOCKED although it is tested).

- A test file (Maven's `src/test/**`, `*Test.java`, `*Tests.java`, `*TestCase.java`, `*IT.java`,
  `Test*.java`) is left to the existing test rules.
- Docs and data (the lists shared with source_coverage), `src/main/resources/**`, and the Java files
  that declare no class (`package-info.java`, `module-info.java`: the compile judges them) need
  nothing more. A deleted Java source needs nothing more either: a test or source that still uses
  it no longer compiles, and `mvn test-compile` is the mandatory first command.
- A Java source (`.java`) created or modified must be named by a passed test. Else
  source_change_unvalidated.
- Anything else (`pom.xml`, another build or script file, Kotlin, JavaScript, an unknown extension)
  cannot be validated by this check: unsupported_source_technology, whatever the tests did. A
  `pom.xml` change is a test-harness control too (application/workspaces/paths.py): it reaches
  this check only when the approved plan names it.
"""

import re
from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field
from pathlib import PurePosixPath
from typing import Literal

from ai_code_change_agent.application.workspaces.models import ChangeOp, FileChange
from ai_code_change_agent.validation import source_coverage
from ai_code_change_agent.validation.classification import ReasonCode
from ai_code_change_agent.validation.schemas import CheckKind, CheckRecord, CheckStatus
from ai_code_change_agent.validation.task_options_rules import is_test_path

PathKind = Literal["test", "java", "exempt", "unsupported"]
JAVA_SUFFIX = ".java"
RESOURCES = re.compile(r"(?:.*/)?src/main/resources/.+")
DECLARES_NO_CLASS = frozenset({"package-info.java", "module-info.java"})
_COMMENTS = re.compile(r"/\*.*?\*/|//[^\n]*", re.DOTALL)


@dataclass(frozen=True)
class JavaEvidence:
    """What the passed test commands proved, for the source-coverage check: the fully qualified
    test classes with a passed test, the test source files they live in, and the text of the
    work tree's test sources read before any command ran (path -> text; a file that could not be
    read is absent, and a missing text is never a witness)."""

    passed_classes: frozenset[str]
    passed_test_files: frozenset[str]
    test_sources: Mapping[str, str] = field(default_factory=dict)


def classify(path: str) -> PathKind:
    p = PurePosixPath(path)
    if is_test_path(path):  # src/test/** (any module), *Test.java, Test*.java ... see is_test_path
        return "test"
    if p.suffix == JAVA_SUFFIX and p.name not in DECLARES_NO_CLASS:
        return "java"
    if (
        p.name in DECLARES_NO_CLASS
        or RESOURCES.fullmatch(path)
        or p.suffix.lower() in source_coverage.EXEMPT_SUFFIXES
        or p.name in source_coverage.EXEMPT_NAMES
    ):
        return "exempt"
    return "unsupported"


def sources(changes: Sequence[FileChange]) -> list[FileChange]:
    """The created or modified Java sources the check needs a witness for."""
    return [c for c in changes if c.op is not ChangeOp.DELETE and classify(c.path) == "java"]


def needs_test_sources(changes: Sequence[FileChange]) -> bool:
    """Whether the check reads the work tree's test sources: a Java source change and nothing
    unsupported."""
    return bool(sources(changes)) and not _paths(changes, "unsupported")


def _paths(changes: Sequence[FileChange], kind: PathKind) -> list[str]:
    return sorted({c.path for c in changes if classify(c.path) == kind})


def _listed(paths: Sequence[str]) -> str:
    more = len(paths) - source_coverage.LISTED_PATHS
    return ", ".join(paths[: source_coverage.LISTED_PATHS]) + (
        f" (+{more} more)" if more > 0 else ""
    )


def _record(status: CheckStatus, detail: str | None, code: str | None = None) -> CheckRecord:
    return CheckRecord(
        kind=CheckKind.SOURCE_COVERAGE, status=status, detail=detail, reason_code=code
    )


def mentions(text: str, name: str) -> bool:
    """Does `text`, comments removed, contain `name` as a whole identifier?"""
    code = _COMMENTS.sub(" ", text)
    return re.search(rf"(?<![\w$]){re.escape(name)}(?![\w$])", code) is not None


def evaluate(changes: Sequence[FileChange], evidence: JavaEvidence | None) -> CheckRecord:
    """The check. evidence None: the required tests did not pass (or did not run), so the linkage
    is not evaluated (SKIPPED, as for Python); unsupported technology is BLOCKED either way."""
    unsupported = _paths(changes, "unsupported")
    if unsupported:
        code = ReasonCode.UNSUPPORTED_SOURCE_TECHNOLOGY.value
        return _record(
            CheckStatus.BLOCKED, f"cannot be validated here: {_listed(unsupported)}", code
        )
    changed = sources(changes)
    if not changed:
        return _record(CheckStatus.PASSED, None)
    if evidence is None:
        return _record(CheckStatus.SKIPPED, "not evaluated: the required tests did not pass")
    witnesses = [
        evidence.test_sources[p]
        for p in sorted(evidence.passed_test_files)
        if p in evidence.test_sources
    ]
    unvalidated = sorted(
        {
            c.path
            for c in changed
            if not any(mentions(text, PurePosixPath(c.path).stem) for text in witnesses)
        }
    )
    if unvalidated:
        code = ReasonCode.SOURCE_CHANGE_UNVALIDATED.value
        return _record(
            CheckStatus.BLOCKED, f"no passing test mentions: {_listed(unvalidated)}", code
        )
    return _record(CheckStatus.PASSED, None)
