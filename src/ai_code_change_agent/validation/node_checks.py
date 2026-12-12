"""The Node validation toolchain (JavaScript and TypeScript, one npm project).

Node tests are never run (no launcher exists, so a Node run can never carry verified evidence): a
Story that asks for tests is delivered with them NOT RUN, exactly like a Story that did not ask,
and the engine then calls only `syntax_check`. That check is the whole Node judgment. It routes by
the CHANGED FILES' extensions and the repository's own evidence (package.json scripts, tsconfig),
never by the GitHub primary language, so a JavaScript repository with a .ts file and a TypeScript
repository with a .js file are both judged correctly:

- JavaScript (`.js`, `.mjs`, `.cjs`): `node --check <file>`, one invocation per file, parse only.
  node cannot parse TypeScript or JSX, so no other extension is ever given to it. A .js file that
  node rejects with `Unexpected token '<'` is JSX (evidence from node itself): it is judged by the
  repository script below instead of looping on a syntax error.
- TypeScript (`.ts`, `.mts`, `.cts`, `.d.ts`, `tsconfig*.json`): only the repository's own
  `typecheck` script, run as `npm run typecheck`. None is never a pass.
- JSX and TSX (`.jsx`, `.tsx`, JSX inside `.js`): the repository's first present script of
  `typecheck`, `lint`, `build`, run as `npm run <name>` (all three are in the command policy);
  none is BLOCKED. A lint or build pass says only that (the stage is named, never "typecheck").
  When TypeScript files are also changed the strict `typecheck` rule applies to the one run.
- The script is the baseline's: a change that edits it is FAILED `node_script_changed`. It needs the
  read-only dependency bundle (prepared whenever the repository has any of the three scripts).
- A script check that fails while the lockfile has `hasInstallScript` packages (never run) and the
  output names one of them next to a missing module/binary is BLOCKED
  `dependency_install_scripts_unsupported`: the environment cannot build it, not the change's fault.
- allowJs/checkJs: JavaScript files are still only `node --check`ed; their type errors are judged
  only when a TypeScript-family file or tsconfig changes in the same change.

The result stays ONE syntax record (a lint or build outcome is a stage of it, not a command record,
so a NOT_VALIDATED report never holds a PASSED command: validation/eligibility.py). Its detail
names each stage, and the reason codes keep the outcomes distinct: `syntax_error` (node --check),
`typecheck_failed`, `check_script_failed` and `typecheck_unavailable` / `check_script_unavailable` /
`syntax_check_incomplete` (BLOCKED). `before_change` and `run_checks` refuse (fail closed) if the
engine ever reaches them.
"""

import json
import re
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
from ai_code_change_agent.domain.dependencies.node_project import (
    CHECK_SCRIPTS,
    install_script_names,
)
from ai_code_change_agent.domain.repositories.command_policy import CommandKind
from ai_code_change_agent.validation.adapter import ChecksBlocked, ChecksContext, ChecksRun
from ai_code_change_agent.validation.classification import ReasonCode
from ai_code_change_agent.validation.schemas import CheckKind, CheckRecord, CheckStatus

JS_EXTENSIONS = (".js", ".mjs", ".cjs")  # the only files `node --check` is ever given
TS_EXTENSIONS = (".ts", ".mts", ".cts")  # (.d.ts included) judged by the typecheck script only
JSX_EXTENSIONS = (".jsx", ".tsx")  # judged by the first repository script of CHECK_SCRIPTS
JSX_IN_JS = "Unexpected token '<'"  # what node says about JSX in a .js file
SYNTAX_TIMEOUT_SECONDS = 60
SCRIPT_TIMEOUT_SECONDS = 600
MAX_PACKAGE_JSON_BYTES = 1024 * 1024
TYPECHECK_SCRIPT = "typecheck"
_SCRIPT_KIND = {"typecheck": CommandKind.LINT, "lint": CommandKind.LINT, "build": CommandKind.BUILD}
_MISSING = re.compile(
    r"Cannot find module|MODULE_NOT_FOUND|ENOENT|not found|could not be found|binary"
    r"|No native build|native (binding|build|module|addon)|Could not locate the bindings",
    re.I,
)
_SCRIPT_NOTE = {
    "typecheck": "",
    "lint": " (repository lint script; not a test)",
    "build": " (repository build script; not a test)",
}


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


def _scripts(raw: bytes) -> dict[str, str]:
    """The non-empty repository scripts a check may run (name -> command text)."""
    try:
        document = json.loads(raw)
    except ValueError:
        return {}
    scripts = document.get("scripts") if isinstance(document, dict) else None
    if not isinstance(scripts, dict):
        return {}
    return {
        n: scripts[n]
        for n in CHECK_SCRIPTS
        if isinstance(scripts.get(n), str) and scripts[n].strip()
    }


async def _read(ctx: ChecksContext, path: str, tree: Literal["baseline", "work"]) -> bytes | None:
    try:
        return await ctx.runtime.read_file(
            ctx.handle, path, tree=tree, max_bytes=MAX_PACKAGE_JSON_BYTES
        )
    except WorkspaceError:
        return None


async def _script_map(ctx: ChecksContext, tree: Literal["baseline", "work"]) -> dict[str, str]:
    raw = await _read(ctx, "package.json", tree)
    return _scripts(raw) if raw is not None else {}


def _is_ts_config(path: str) -> bool:
    name = path.rpartition("/")[2]
    return name.startswith("tsconfig") and name.endswith(".json")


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
        jsx_files = _changed(changes, JSX_EXTENSIONS)
        jsx_in_js: list[str] = []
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
                if JSX_IN_JS in _output(result):  # JSX: the repository script judges it
                    jsx_in_js.append(path)
                    continue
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
        if len(parsed) > len(jsx_in_js):
            stages.append(f"node --check: {len(parsed) - len(jsx_in_js)} JavaScript file(s) parsed")
        typed = _changed(changes, TS_EXTENSIONS) + [
            c.path for c in changes if c.op is not ChangeOp.DELETE and _is_ts_config(c.path)
        ]
        jsx_files += jsx_in_js
        if typed or jsx_files:
            record = await self._script(ctx, strict=bool(typed), example=(typed or jsx_files)[0])
            if isinstance(record, CheckRecord):
                return record
            stages.append(record)
        return CheckRecord(
            kind=CheckKind.SYNTAX,
            status=CheckStatus.PASSED,
            detail="; ".join(stages) if stages else "no JavaScript or TypeScript file to check",
        )

    async def _script(self, ctx: ChecksContext, *, strict: bool, example: str) -> str | CheckRecord:
        """One repository script run in the sandbox: the stage text when it passes, else the
        record that ends the check. strict (TypeScript): only `typecheck`; else the first of
        typecheck, lint, build. Always the baseline's script, unchanged by the change."""
        unavailable = (
            ReasonCode.TYPECHECK_UNAVAILABLE if strict else ReasonCode.CHECK_SCRIPT_UNAVAILABLE
        ).value
        baseline = await _script_map(ctx, "baseline")
        names = (TYPECHECK_SCRIPT,) if strict else CHECK_SCRIPTS
        name = next((n for n in names if n in baseline), None)
        if name is None:
            wanted = "a typecheck script" if strict else "a typecheck, lint or build script"
            return _blocked(
                unavailable, f"{example[:120]} needs {wanted}, and the repository has none"
            )
        if (await _script_map(ctx, "work")).get(name) != baseline[name]:
            return CheckRecord(
                kind=CheckKind.SYNTAX,
                status=CheckStatus.FAILED,
                detail=f"the change edits the {name} script that would judge it; leave it as is",
                reason_code=ReasonCode.NODE_SCRIPT_CHANGED.value,
            )
        if ctx.data.dependency_dir is None:
            return _blocked(unavailable, f"the {name} script has no dependency bundle to run with")
        command = _approved(
            ctx, name, _SCRIPT_KIND[name], ("npm", "run", name), SCRIPT_TIMEOUT_SECONDS
        )
        if command is None:
            return _blocked(unavailable, f"the command policy refuses the {name} script")
        result = await ctx.runtime.run_command(ctx.handle, command)
        if result.status is CommandStatus.PASSED:
            return f"npm run {name}: passed{_SCRIPT_NOTE[name]}"
        if result.status is CommandStatus.FAILED and result.reason is None:
            output = _output(result)
            blocked = await self._install_script_block(ctx, output)
            if blocked is not None:
                return blocked
            return CheckRecord(
                kind=CheckKind.SYNTAX,
                status=CheckStatus.FAILED,
                detail=output or f"the {name} script failed",
                reason_code=(
                    ReasonCode.TYPECHECK_FAILED
                    if name == TYPECHECK_SCRIPT
                    else ReasonCode.CHECK_SCRIPT_FAILED
                ).value,
            )
        return _blocked(
            result.reason or unavailable,
            f"the {name} script could not run to a verdict (a tool is missing, or it timed out)",
        )

    @staticmethod
    async def _install_script_block(ctx: ChecksContext, output: str) -> CheckRecord | None:
        """BLOCKED (never FAILED) when the failure names a lockfile package with an install script
        (never run) next to a missing module or binary: the environment lacks its native build."""
        raw = await _read(ctx, "package-lock.json", "baseline")
        try:
            names = install_script_names(json.loads(raw)) if raw is not None else ()
        except ValueError:
            names = ()
        if not names or _MISSING.search(output) is None:
            return None
        named = [n for n in names if re.search(rf"(?<![\w-]){re.escape(n)}(?![\w-])", output)]
        if not named:
            return None
        return _blocked(
            ReasonCode.DEPENDENCY_INSTALL_SCRIPTS_UNSUPPORTED.value,
            "a check needs the native build of "
            + ", ".join(named[:5])
            + ": its install script is never run on this platform",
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
