"""The Node validation toolchain (JavaScript and TypeScript, one npm project).

Node tests are never run (no launcher exists, so a Node run can never carry verified evidence): a
Story that asks for tests is delivered with them NOT RUN, exactly like a Story that did not ask,
and the engine then calls only `syntax_check`. That check is the whole Node judgment. It routes by
the CHANGED FILES' extensions and the repository's own evidence (package.json scripts, tsconfig),
never by the GitHub primary language, so a JavaScript repository with a .ts file and a TypeScript
repository with a .js file are both judged correctly:

- JavaScript (`.js`, `.mjs`, `.cjs`): `node --check <file>`, one invocation per file, parse only.
  node cannot parse TypeScript or JSX, so no other extension is ever given to it. A .js file that
  node rejects with `SyntaxError: Unexpected token '<'` may be JSX: only the repository's `lint` or
  `build` script may judge it (a typecheck does not read .js), and its pass is labelled "weaker
  proof" (nothing shows the script covered that file); without either script it is BLOCKED.
- TypeScript, JSX and TSX (`.ts`, `.mts`, `.cts`, `.d.ts`, `tsconfig*.json`, `.jsx`, `.tsx`,
  JSX inside `.js`): the repository's first present script of `typecheck`, `lint`, `build`, run as
  `npm run <name>` (all three are in the command policy); none is BLOCKED, never a pass. A lint
  or build pass says only that (the stage is named "weaker proof, not a type check", never
  "typecheck").
- A script that fails after the change is run once more on the untouched base tree (the same
  workspace reset to the baseline: same image, bundle, sandbox and timeout; exit codes only). Red
  there too is BLOCKED `check_failed_before_change` (the repository is red, so the change cannot be
  blamed: no repair); green there keeps the failure (FAILED); a base run without a verdict (timeout,
  tool, sandbox, the tree not restorable) is BLOCKED `check_baseline_unavailable`. A pass, a run
  without a verdict, an edited judge and the install-script rule below never reach the base run.
  The check ends there, with the work tree left as the baseline.
- The judge is the baseline's: a change that edits the package.json `scripts` block (hooks and
  delegated scripts included), a file the selected script names, a tsconfig/jsconfig, or a
  root-level tool config (`*.config.{js,mjs,cjs,ts,...}`, eslint) is FAILED `node_script_changed`
  whenever a script would judge it. A deleted file or a package.json change also needs the script.
  It needs the read-only dependency bundle (prepared whenever the repository has any of the three
  scripts).
- A script check that fails while the lockfile has `hasInstallScript` packages (never run) and one
  output line (or one of the next three) is a missing module/binary error naming that package itself
  (`node_modules/<pkg>` or the quoted specifier `'<pkg>'`, never a TypeScript diagnostic) is BLOCKED
  `dependency_install_scripts_unsupported`: the environment cannot build it, not the change's fault.
- allowJs/checkJs: JavaScript files are still only `node --check`ed; their type errors are judged
  only when a TypeScript-family file or tsconfig changes in the same change.

The result stays ONE syntax record (a lint or build outcome is a stage of it, not a command record,
so a NOT_VALIDATED report never holds a PASSED command: validation/eligibility.py). Its detail
names each stage, and the reason codes keep the outcomes distinct: `syntax_error` (node --check),
`typecheck_failed`, `check_script_failed` and `check_script_unavailable` /
`syntax_check_incomplete` / `check_failed_before_change` / `check_baseline_unavailable` (BLOCKED).
`before_change` and `run_checks` refuse (fail closed) if the engine ever reaches them.
"""

import json
import re
from collections.abc import Sequence
from itertools import pairwise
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
from ai_code_change_agent.validation.schemas import (
    WEAKER_PROOF,
    CheckKind,
    CheckRecord,
    CheckStatus,
)

JS_EXTENSIONS = (".js", ".mjs", ".cjs")  # the only files `node --check` is ever given
TS_EXTENSIONS = (".ts", ".mts", ".cts")  # (.d.ts included) judged like JSX_EXTENSIONS
JSX_EXTENSIONS = (".jsx", ".tsx")  # judged by the first repository script of CHECK_SCRIPTS
JSX_IN_JS = re.compile(r"^SyntaxError: Unexpected token '<'\s*$", re.M)  # node on JSX in a .js file
SYNTAX_TIMEOUT_SECONDS = 60
SCRIPT_TIMEOUT_SECONDS = 600
MAX_PACKAGE_JSON_BYTES = 1024 * 1024
TYPECHECK_SCRIPT = "typecheck"
_SCRIPT_KIND = {"typecheck": CommandKind.LINT, "lint": CommandKind.LINT, "build": CommandKind.BUILD}
_MISSING = re.compile(
    r"Cannot find (?:module|package)|MODULE_NOT_FOUND|ENOENT|could not be found"
    r"|No native build|native (?:binding|build|module|addon)|Could not locate the bindings",
    re.I,
)
_TS_DIAGNOSTIC = re.compile(
    r"\bTS\d{3,5}\b"
)  # tsc's own "Cannot find module" is not a native build
_SCRIPT_NOTE = {
    "typecheck": "",
    "lint": f" (repository lint script; not a test; {WEAKER_PROOF}, not a type check)",
    "build": f" (repository build script; not a test; {WEAKER_PROOF}, not a type check)",
}
_FRAME = re.compile(r"\s+at ")  # a stack frame: it names where the error passed, not the cause
_NPM_RUN = re.compile(r"npm\s+run(?:-script)?\s+([\w:.-]+)")
_INTERPRETERS = frozenset({"node", "sh", "bash", "zsh", "ts-node", "tsx"})
_CODE_FILE = re.compile(r".*\.(?:[cm]?[jt]s|sh)")  # a file an interpreter (or the shell) executes
_CONFIG_FLAGS = ("--config", "-c", "--project", "-p", "--tsconfig")  # name a file that configures
_SEGMENT_SPLIT = re.compile(r"&&|\|\||[;|]")
_TS_CONFIG = re.compile(r"(?:ts|js)config(?:\.[\w.-]+)?\.json")  # any depth: they extend each other
_TOOL_CONFIG = re.compile(  # at the repository root: vite/webpack/jest/eslint/... configuration
    r"[\w.-]+\.config\.[cm]?[jt]s|\.eslintrc(?:\.[\w]+)?"
)


def _blocked(reason: str, detail: str) -> CheckRecord:
    return CheckRecord(
        kind=CheckKind.SYNTAX, status=CheckStatus.BLOCKED, detail=detail, reason_code=reason
    )


def _output(result: CommandResult) -> str:
    return (result.stderr + result.stdout).decode("utf-8", errors="replace").strip()


def _changed(changes: Sequence[FileChange], extensions: tuple[str, ...]) -> list[str]:
    """Created and modified files only (the ones node can be given); deleted ones are not parsed."""
    return sorted(
        c.path for c in changes if c.op is not ChangeOp.DELETE and c.path.endswith(extensions)
    )


def _touched(changes: Sequence[FileChange], extensions: tuple[str, ...]) -> list[str]:
    """Every changed file of these extensions, a deleted one included: a deletion can break the
    project, so it routes to the repository script like a modification."""
    return sorted(c.path for c in changes if c.path.endswith(extensions))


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
    """Every string script of package.json (name -> command text); unreadable gives {}."""
    try:
        document = json.loads(raw)
    except ValueError:
        return {}
    scripts = document.get("scripts") if isinstance(document, dict) else None
    if not isinstance(scripts, dict):
        return {}
    return {n: t for n, t in scripts.items() if isinstance(n, str) and isinstance(t, str)}


def _judge_files(scripts: dict[str, str], name: str) -> set[str]:
    """The files the selected script executes or reads as its configuration, in its text, its
    pre/post hooks and the scripts it delegates to with `npm run` (exact names, ./ dropped): a
    program it runs (`node x.js`, `./x.sh`) or a file given to a config flag (`-c x`). A file merely
    named as input (`webpack ./src/index.js`) is the change's subject, not its judge."""
    seen: list[str] = []
    todo = [name]
    while todo and len(seen) < 16:
        current = todo.pop()
        if current in seen or current not in scripts:
            continue
        seen.append(current)
        todo += [f"pre{current}", f"post{current}", *_NPM_RUN.findall(scripts[current])]
    return {_name(t) for n in seen for t in _executed(scripts[n])}


def _name(token: str) -> str:
    return token.strip("'\"").removeprefix("./")


def _executed(text: str) -> list[str]:
    found: list[str] = []
    for segment in _SEGMENT_SPLIT.split(text):
        words = segment.split()
        if not words:
            continue
        runs_code = (
            words[0] in _INTERPRETERS or "/" in words[0] or bool(_CODE_FILE.fullmatch(words[0]))
        )
        if "/" in words[0] or _CODE_FILE.fullmatch(words[0]):
            found.append(words[0])
        for previous, word in pairwise(words):
            flag, _, inline = word.partition("=")
            if inline and flag in _CONFIG_FLAGS:
                found.append(inline)
            elif previous in _CONFIG_FLAGS or (
                runs_code and _CODE_FILE.fullmatch(_name(word)) and not word.startswith("-")
            ):
                found.append(word)
    return found


def _edited_judge(changes: Sequence[FileChange], scripts: dict[str, str], name: str) -> str | None:
    """A changed path the selected check reads (a tsconfig at any depth, a file its script runs
    or takes as configuration, and, for the lint and build checks only, a root tool config):
    editing it can weaken the check without touching package.json. A typecheck reads only the
    tsconfig files, so a root tool config is its subject, never its judge."""
    named = _judge_files(scripts, name)
    for change in changes:
        base = change.path.rpartition("/")[2]
        if (
            _TS_CONFIG.fullmatch(base)
            or (
                name != TYPECHECK_SCRIPT and "/" not in change.path and _TOOL_CONFIG.fullmatch(base)
            )
            or change.path in named
        ):
            return change.path
    return None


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


def _is_package_json(path: str) -> bool:
    return path == "package.json"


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
                if JSX_IN_JS.search(_output(result)):  # maybe JSX: lint or build may judge it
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
        typed = _touched(changes, TS_EXTENSIONS) + [
            c.path for c in changes if _is_ts_config(c.path) and not c.path.endswith(TS_EXTENSIONS)
        ]
        # no node --check for these: JSX/TSX, any deleted JavaScript, and package.json itself
        other = (
            _touched(changes, JSX_EXTENSIONS)
            + [
                c.path
                for c in changes
                if c.op is ChangeOp.DELETE and c.path.endswith(JS_EXTENSIONS)
            ]
            + [c.path for c in changes if _is_package_json(c.path)]
        )
        ran: str | None = None
        if typed or other:
            outcome = await self._script(ctx, names=CHECK_SCRIPTS, example=(typed or other)[0])
            if isinstance(outcome, CheckRecord):
                return outcome
            ran = outcome[0]
            stages.append(outcome[1])
        if jsx_in_js:  # only lint or build read a .js file as JSX; a typecheck does not
            if ran not in {"lint", "build"}:
                outcome = await self._script(ctx, names=("lint", "build"), example=jsx_in_js[0])
                if isinstance(outcome, CheckRecord):
                    return outcome
                ran = outcome[0]
                stages.append(outcome[1])
            stages.append(
                f"{', '.join(jsx_in_js)[:200]}: node rejected it as JavaScript (JSX?), judged "
                f"only by npm run {ran}, which may not cover it ({WEAKER_PROOF} than parsing)"
            )
        return CheckRecord(
            kind=CheckKind.SYNTAX,
            status=CheckStatus.PASSED,
            detail="; ".join(stages) if stages else "no JavaScript or TypeScript file to check",
        )

    async def _script(
        self,
        ctx: ChecksContext,
        *,
        names: tuple[str, ...],
        example: str,
    ) -> tuple[str, str] | CheckRecord:
        """One repository script run in the sandbox: (its name, the stage text) when it passes,
        else the record that ends the check. `names` are the scripts that may judge, in order.
        Always the baseline's script, unchanged by the change."""
        unavailable = ReasonCode.CHECK_SCRIPT_UNAVAILABLE.value
        baseline = await _script_map(ctx, "baseline")
        name = next((n for n in names if baseline.get(n, "").strip()), None)
        if name is None:
            wanted = "a " + ", ".join(names[:-1]) + (" or " if len(names) > 1 else "") + names[-1]
            return _blocked(
                unavailable, f"{example[:120]} needs {wanted} script, and the repository has none"
            )
        edited = _edited_judge(ctx.data.changes, baseline, name)
        if edited is None and await _script_map(ctx, "work") != baseline:
            edited = "package.json"
        if edited is not None:
            return CheckRecord(
                kind=CheckKind.SYNTAX,
                status=CheckStatus.FAILED,
                detail=f"the change edits {edited}, which the {name} check reads; leave it as is",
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
            return name, f"npm run {name}: passed{_SCRIPT_NOTE[name]}"
        if result.status is CommandStatus.FAILED and result.reason is None:
            output = _output(result)
            blocked = await self._install_script_block(ctx, output)
            if blocked is None:
                blocked = await self._failed_before_change(ctx, command)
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
    async def _failed_before_change(
        ctx: ChecksContext, command: ApprovedCommand
    ) -> CheckRecord | None:
        """The same script, once, on the untouched base tree (the work tree reset to the
        baseline; the check ends after it): None when it passes there (the change made it fail),
        else BLOCKED. Only its exit decides; its output is never read."""
        run = f"npm run {command.command_id}"
        unavailable = ReasonCode.CHECK_BASELINE_UNAVAILABLE.value
        try:
            await ctx.runtime.reset_work(ctx.handle)
            restored = await ctx.runtime.manifest(ctx.handle, "work")
            if restored.tree_hash != ctx.handle.baseline_tree_hash:
                return _blocked(
                    unavailable,
                    f"{run} failed after the change and the tree before the change could not be "
                    "restored exactly, so it was not run there",
                )
            result = await ctx.runtime.run_command(ctx.handle, command)
        except WorkspaceError as exc:
            return _blocked(
                unavailable,
                f"{run} failed after the change and could not be run on the tree before the "
                f"change ({exc.code})",
            )
        except OSError:
            return _blocked(
                unavailable,
                f"{run} failed after the change and the tree before the change could not be "
                "restored (a file system error)",
            )
        if result.status is CommandStatus.PASSED:
            return None
        if result.status is CommandStatus.FAILED and result.reason is None:
            return _blocked(
                ReasonCode.CHECK_FAILED_BEFORE_CHANGE.value,
                f"{run} was already failing before the change (it fails on the untouched base "
                "commit too), so ACCA cannot tell whether the change made it worse",
            )
        return _blocked(
            ReasonCode.CHECK_BASELINE_UNAVAILABLE.value,
            f"{run} failed after the change and did not run to a verdict on the tree before the "
            f"change ({result.reason or result.status.value})",
        )

    @staticmethod
    async def _install_script_block(ctx: ChecksContext, output: str) -> CheckRecord | None:
        """BLOCKED (never FAILED) when a missing-module or native-build error line, or one of the
        next three, names a lockfile package with an install script (never run) as a module path
        or a quoted specifier: the environment lacks its native build. A TypeScript diagnostic or
        a repository file name never qualifies."""
        raw = await _read(ctx, "package-lock.json", "baseline")
        try:
            names = install_script_names(json.loads(raw)) if raw is not None else ()
        except ValueError:
            names = ()
        if not names:
            return None
        rows = output.splitlines()
        # the error line and the three after it (node-gyp-build names the package on a later line)
        windows = [
            "\n".join(r for r in rows[i : i + 4] if not _FRAME.match(r))
            for i, line in enumerate(rows)
            if _MISSING.search(line) and not _TS_DIAGNOSTIC.search(line)
        ]
        named = [
            n
            for n in names
            if any(
                re.search(rf"node_modules/{re.escape(n)}(?![\w.-])|(['\"`]){re.escape(n)}\1", w)
                for w in windows
            )
        ]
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
