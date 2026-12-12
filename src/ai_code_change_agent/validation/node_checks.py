"""The Node validation toolchain (JavaScript and TypeScript, one npm project).

Node tests are never run (no launcher exists, so a Node run can never carry verified evidence): a
Story that asks for tests is delivered with them NOT RUN, exactly like a Story that did not ask,
and the engine then calls only `syntax_check`. That check is the whole Node judgment:

- JavaScript (`.js`, `.mjs`, `.cjs`): `node --check <file>`, one invocation per file, parse only.
  node cannot parse anything else (it rejects TypeScript and JSX, valid or not), so no other
  extension is ever given to it.
- TypeScript (`.ts`, `.tsx`, `.mts`, `.cts`): only the repository's own `typecheck` script, run as
  `npm run typecheck` in the sandbox on the rebuilt tree with the read-only dependency bundle. No
  such script (or no bundle), or a change that edits it, is never a pass.
- `.jsx` is parsed by neither: BLOCKED (nothing proves it).
- lint and build are not run: with no test, no command record can be PASSED in a NOT_VALIDATED
  report (validation/eligibility.py), and their scripts never judge a changed file on their own.

The syntax record names each stage, so the outcomes stay distinct: reason codes `syntax_error` (node
--check), `typecheck_failed` (type errors) and `typecheck_unavailable` / `syntax_check_incomplete`
(BLOCKED). `before_change` and `run_checks` refuse (fail closed) if the engine ever reaches them.
"""

import json
from collections.abc import Sequence
from typing import Literal

from ai_code_change_agent.application.workspaces.errors import WorkspaceError
from ai_code_change_agent.application.workspaces.models import (
    ApprovedCommand,
    ChangeOp,
    CommandResult,
    CommandStatus,
    FileChange,
    TreeManifest,
)
from ai_code_change_agent.domain.repositories.command_policy import CommandKind
from ai_code_change_agent.validation.adapter import ChecksBlocked, ChecksContext, ChecksRun
from ai_code_change_agent.validation.classification import ReasonCode
from ai_code_change_agent.validation.schemas import CheckKind, CheckRecord, CheckStatus

JS_EXTENSIONS = (".js", ".mjs", ".cjs")  # the only files `node --check` is ever given
TS_EXTENSIONS = (".ts", ".tsx", ".mts", ".cts")  # judged by the repository's typecheck script only
UNCHECKABLE_EXTENSIONS = (".jsx",)  # neither node nor a typecheck proves these
SYNTAX_TIMEOUT_SECONDS = 60
TYPECHECK_TIMEOUT_SECONDS = 600
MAX_PACKAGE_JSON_BYTES = 1024 * 1024
TYPECHECK_SCRIPT = "typecheck"


def _blocked(reason: str, detail: str) -> CheckRecord:
    return CheckRecord(
        kind=CheckKind.SYNTAX, status=CheckStatus.BLOCKED, detail=detail, reason_code=reason
    )


def _output(result: CommandResult) -> str:
    return (result.stderr + result.stdout).decode("utf-8", errors="replace").strip()


def _changed(changes: Sequence[FileChange], extensions: tuple[str, ...]) -> list[str]:
    return sorted(
        c.path for c in changes if c.op is not ChangeOp.DELETE and c.path.endswith(extensions)
    )


def _approved(
    ctx: ChecksContext, command_id: str, kind: CommandKind, argv: tuple[str, ...], timeout: int
) -> ApprovedCommand | None:
    """The command, only when the platform policy allows exactly this argv (never an invented
    command): a path outside the policy's file pattern makes it None."""
    findings = ctx.policy.check(
        field_path=f"commands.{command_id}",
        family="node",
        kind=kind,
        argv=argv,
        cwd=".",
        timeout_seconds=timeout,
        env={},
        network_requested=False,
    )
    if findings:
        return None
    return ApprovedCommand(command_id, "node", kind, argv, ".", timeout)


def _typecheck_script(raw: bytes) -> str | None:
    try:
        document = json.loads(raw)
    except ValueError:
        return None
    scripts = document.get("scripts") if isinstance(document, dict) else None
    script = scripts.get(TYPECHECK_SCRIPT) if isinstance(scripts, dict) else None
    return script if isinstance(script, str) and script.strip() else None


async def _script(ctx: ChecksContext, tree: Literal["baseline", "work"]) -> str | None:
    try:
        raw = await ctx.runtime.read_file(
            ctx.handle, "package.json", tree=tree, max_bytes=MAX_PACKAGE_JSON_BYTES
        )
    except WorkspaceError:
        return None
    return _typecheck_script(raw)


class NodeChecks:
    """`ValidationToolchain` for Node repositories."""

    async def before_change(self, ctx: ChecksContext) -> object:
        raise ChecksBlocked(
            ReasonCode.TOOLCHAIN_RUNS_NO_TESTS.value, "the node toolchain runs no tests"
        )

    async def run_checks(
        self, ctx: ChecksContext, rebuilt: TreeManifest, before: object
    ) -> ChecksRun:
        return ChecksRun([])  # unreachable (before_change refuses); no test command: BLOCKED

    async def syntax_check(self, ctx: ChecksContext) -> CheckRecord:
        changes = ctx.data.changes
        stages: list[str] = []
        parsed = _changed(changes, JS_EXTENSIONS)
        for path in parsed:
            command = _approved(
                ctx, "syntax", CommandKind.BUILD, ("node", "--check", path), SYNTAX_TIMEOUT_SECONDS
            )
            if command is None:
                return _blocked(
                    ReasonCode.SYNTAX_CHECK_INCOMPLETE.value,
                    f"the command policy does not allow checking {path[:120]}",
                )
            result = await ctx.runtime.run_command(ctx.handle, command)
            if result.status is CommandStatus.PASSED:
                continue
            if result.status is CommandStatus.FAILED and result.reason is None:
                return CheckRecord(
                    kind=CheckKind.SYNTAX,
                    status=CheckStatus.FAILED,
                    detail=_output(result) or f"{path} does not parse",
                    reason_code=ReasonCode.SYNTAX_ERROR.value,
                )
            return _blocked(
                result.reason or ReasonCode.SYNTAX_CHECK_INCOMPLETE.value,
                "the changed files could not be checked",
            )
        if parsed:
            stages.append(f"node --check: {len(parsed)} JavaScript file(s) parsed")
        unchecked = _changed(changes, UNCHECKABLE_EXTENSIONS)
        if unchecked:
            return _blocked(
                ReasonCode.SYNTAX_CHECK_INCOMPLETE.value,
                f"no check can parse {unchecked[0][:120]} (JSX): neither node nor a typecheck",
            )
        typed = _changed(changes, TS_EXTENSIONS)
        if typed:
            record = await self._typecheck(ctx, typed[0])
            if record.status is not CheckStatus.PASSED:
                return record
            stages.append(f"typecheck: passed ({len(typed)} TypeScript file(s) changed)")
        return CheckRecord(
            kind=CheckKind.SYNTAX,
            status=CheckStatus.PASSED,
            detail="; ".join(stages) if stages else "no JavaScript or TypeScript file to check",
        )

    async def _typecheck(self, ctx: ChecksContext, example: str) -> CheckRecord:
        """The repository's own typecheck script, unchanged by the change, run in the sandbox."""
        baseline = await _script(ctx, "baseline")
        if baseline is None:
            return _blocked(
                ReasonCode.TYPECHECK_UNAVAILABLE.value,
                f"{example[:120]} is TypeScript and the repository has no typecheck script",
            )
        if await _script(ctx, "work") != baseline:
            return CheckRecord(
                kind=CheckKind.SYNTAX,
                status=CheckStatus.FAILED,
                detail="the change edits the typecheck script that would judge it; leave it as is",
                reason_code=ReasonCode.NODE_SCRIPT_CHANGED.value,
            )
        if ctx.data.dependency_dir is None:
            return _blocked(
                ReasonCode.TYPECHECK_UNAVAILABLE.value,
                "the typecheck script has no dependency bundle to run with",
            )
        command = _approved(
            ctx,
            TYPECHECK_SCRIPT,
            CommandKind.LINT,
            ("npm", "run", TYPECHECK_SCRIPT),
            TYPECHECK_TIMEOUT_SECONDS,
        )
        if command is None:
            return _blocked(
                ReasonCode.TYPECHECK_UNAVAILABLE.value, "the command policy refuses the typecheck"
            )
        result = await ctx.runtime.run_command(ctx.handle, command)
        if result.status is CommandStatus.PASSED:
            return CheckRecord(kind=CheckKind.SYNTAX, status=CheckStatus.PASSED)
        if result.status is CommandStatus.FAILED and result.reason is None:
            return CheckRecord(
                kind=CheckKind.SYNTAX,
                status=CheckStatus.FAILED,
                detail=_output(result) or "the typecheck script failed",
                reason_code=ReasonCode.TYPECHECK_FAILED.value,
            )
        return _blocked(
            result.reason or ReasonCode.TYPECHECK_UNAVAILABLE.value,
            "the typecheck could not run to a verdict (a needed tool is missing, or it timed out)",
        )

    async def coverage(
        self, changes: tuple[FileChange, ...], evidence: object | None
    ) -> CheckRecord:
        """No Node test ever runs, so no source change is linked to a passing test."""
        reason = ReasonCode.TOOLCHAIN_RUNS_NO_TESTS.value
        return CheckRecord(
            kind=CheckKind.SOURCE_COVERAGE,
            status=CheckStatus.BLOCKED,
            detail="the node toolchain runs no tests",
            reason_code=reason,
        )


NODE_CHECKS = NodeChecks()
