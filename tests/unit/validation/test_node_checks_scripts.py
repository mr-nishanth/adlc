"""T6: repository-script checks (JSX/TSX), install-script packages, mixed JavaScript/TypeScript
repositories: routed by changed-file extension and repository evidence, never by primary language."""

import json
from pathlib import Path

import pytest

from ai_code_change_agent.application.delivery.pull_request import build_pull_request
from ai_code_change_agent.application.workspaces.models import ChangeOp, FileChange
from ai_code_change_agent.domain.dependencies.node_project import (
    has_check_script,
    install_script_names,
)
from ai_code_change_agent.orchestration.steps import _validation_outcome
from ai_code_change_agent.validation.eligibility import delivery_refusals
from ai_code_change_agent.validation.schemas import CheckStatus, Decision
from tests.unit.execution.fakes import FakeRunner
from tests.unit.validation.test_delivery_without_tests import manifest_of
from tests.unit.validation.test_node_checks import (
    FILES,
    JS,
    TS,
    _answer,
    _commands,
    _syntax,
    _validate,
)

JSX = FileChange("src/view.jsx", ChangeOp.CREATE, b"export const V = () => <p/>;\n")
TSX = FileChange("src/view.tsx", ChangeOp.CREATE, b"export const V = () => <p/>;\n")
JS_WITH_JSX = FileChange("src/a.js", ChangeOp.MODIFY, b"export const A = () => <p/>;\n")
JSX_ERROR = b"src/a.js:1\nSyntaxError: Unexpected token '<'\n"


def _files(scripts: dict[str, str], lock: dict[str, object] | None = None) -> dict[str, bytes]:
    return {
        **FILES,
        "tsconfig.json": b'{"compilerOptions": {}}',
        "package.json": json.dumps({"scripts": scripts}).encode(),
        "package-lock.json": json.dumps(lock or {}).encode(),
    }


def _lock(*install: str) -> dict[str, object]:
    packages: dict[str, object] = {"": {"name": "app"}}
    for name in install:
        packages[f"node_modules/{name}"] = {"version": "1.0.0", "hasInstallScript": True}
    packages["node_modules/other"] = {"version": "1.0.0"}
    return {"lockfileVersion": 3, "packages": packages}


@pytest.mark.parametrize("change", [JSX, TSX], ids=["jsx", "tsx"])
@pytest.mark.parametrize(
    ("scripts", "expected"),
    [
        ({"typecheck": "tsc", "lint": "eslint .", "build": "vite build"}, "typecheck"),
        ({"lint": "eslint .", "build": "vite build"}, "lint"),
        ({"build": "vite build"}, "build"),
    ],
)
async def test_jsx_and_tsx_run_the_first_repository_script(
    tmp_path: Path, change: FileChange, scripts: dict[str, str], expected: str
) -> None:
    report, d, fake = await _validate(tmp_path, (change,), files=_files(scripts))
    assert _commands(fake) == [["npm", "run", expected]]
    syntax = _syntax(report)
    assert syntax.status is CheckStatus.PASSED
    assert f"npm run {expected}: passed" in (syntax.detail or "")
    if expected != "typecheck":  # a lint or build pass is never named a typecheck
        assert "typecheck" not in (syntax.detail or "")
    assert report.decision is Decision.NOT_VALIDATED and report.commands == [] and not report.passed
    assert (
        delivery_refusals(
            report,
            attempt_id=d.attempt_id,
            changes=d.changes,
            base_commit_sha=d.base_commit_sha,
            task_options=d.task_options,
        )
        == []
    )


@pytest.mark.parametrize("change", [JSX, TSX, JS_WITH_JSX])
async def test_jsx_without_any_repository_script_is_blocked_with_a_clear_reason(
    tmp_path: Path, change: FileChange
) -> None:
    runner = FakeRunner()
    _answer(runner, 1, JSX_ERROR, only="--check")
    report, _, fake = await _validate(tmp_path, (change,), runner, files=_files({"test": "jest"}))
    syntax = _syntax(report)
    assert syntax.status is CheckStatus.BLOCKED and syntax.reason_code == "check_script_unavailable"
    assert report.decision is Decision.BLOCKED
    assert all(c[:2] != ["npm", "run"] for c in _commands(fake))


async def test_jsx_without_a_dependency_bundle_is_blocked(tmp_path: Path) -> None:
    report, _, fake = await _validate(
        tmp_path, (JSX,), files=_files({"lint": "eslint ."}), bundle=False
    )
    assert _syntax(report).reason_code == "check_script_unavailable" and fake.runs() == []


async def test_a_failing_lint_or_build_script_fails_with_its_own_reason(tmp_path: Path) -> None:
    runner = FakeRunner()
    _answer(runner, 1, b"src/view.jsx 3:1 error no-undef\n", base=0)
    report, _, _ = await _validate(tmp_path, (JSX,), runner, files=_files({"lint": "eslint ."}))
    syntax = _syntax(report)
    assert syntax.status is CheckStatus.FAILED and syntax.reason_code == "check_script_failed"
    assert "no-undef" in (syntax.detail or "") and report.decision is Decision.FAILED


async def test_the_selected_script_cannot_be_edited_by_the_change(tmp_path: Path) -> None:
    weakened = FileChange(
        "package.json", ChangeOp.MODIFY, json.dumps({"scripts": {"lint": "true"}}).encode()
    )
    report, _, fake = await _validate(tmp_path, (JSX, weakened), files=_files({"lint": "eslint ."}))
    assert _syntax(report).reason_code == "node_script_changed" and fake.runs() == []


async def test_a_js_file_with_jsx_is_judged_by_the_repository_script(tmp_path: Path) -> None:
    runner = FakeRunner()
    _answer(runner, 1, JSX_ERROR, only="--check")
    report, _, fake = await _validate(
        tmp_path, (JS_WITH_JSX,), runner, files=_files({"lint": "eslint ."})
    )
    assert _commands(fake) == [["node", "--check", "src/a.js"], ["npm", "run", "lint"]]
    syntax = _syntax(report)
    assert syntax.status is CheckStatus.PASSED
    assert "npm run lint: passed" in (syntax.detail or "")


async def test_a_real_syntax_error_in_js_is_still_failed_not_deferred(tmp_path: Path) -> None:
    runner = FakeRunner()
    _answer(runner, 1, b"SyntaxError: Unexpected token '='\n")
    report, _, fake = await _validate(tmp_path, (JS,), runner, files=_files({"lint": "eslint ."}))
    assert _syntax(report).reason_code == "syntax_error" and len(fake.runs()) == 1


# --- install-script packages -------------------------------------------------------------------

ESBUILD_MISSING = b"Error: Cannot find module '/workspace/node_modules/esbuild/bin/esbuild'\n"
GYP_MISSING = (
    b"Error: No native build was found for platform=linux arch=x64 runtime=node\n"
    b"    loaded from: /workspace/node_modules/esbuild\n"
)
ESBUILD_PACKAGE = (
    b"Error [ERR_MODULE_NOT_FOUND]: Cannot find package 'esbuild' imported from /w/vite.config.js\n"
)


@pytest.mark.parametrize(
    "stderr",
    [
        ESBUILD_MISSING,
        ESBUILD_PACKAGE,
        GYP_MISSING,  # node-gyp-build: the package is named on the next line
        b"spawn /workspace/node_modules/esbuild/bin/esbuild ENOENT\n",
    ],
)
async def test_a_missing_binary_of_an_install_script_package_is_blocked(
    tmp_path: Path, stderr: bytes
) -> None:
    runner = FakeRunner()
    _answer(runner, 1, stderr)
    files = _files({"typecheck": "tsc"}, _lock("esbuild", "fsevents"))
    report, _, _ = await _validate(tmp_path, (TS,), runner, files=files)
    syntax = _syntax(report)
    assert syntax.status is CheckStatus.BLOCKED
    assert syntax.reason_code == "dependency_install_scripts_unsupported"
    assert "esbuild" in (syntax.detail or "") and "fsevents" not in (syntax.detail or "")
    assert report.decision is Decision.BLOCKED


@pytest.mark.parametrize(
    "stderr",
    [
        b"src/b.ts(1,7): error TS2322: Type 'string' is not assignable\n",  # a real type error
        b"Cannot find module './missing' imported from src/b.ts\n",  # missing, not a lock package
    ],
)
async def test_other_failures_stay_failed_even_with_install_script_packages(
    tmp_path: Path, stderr: bytes
) -> None:
    runner = FakeRunner()
    _answer(runner, 2, stderr, base=0)
    files = _files({"typecheck": "tsc"}, _lock("esbuild"))
    report, _, _ = await _validate(tmp_path, (TS,), runner, files=files)
    assert _syntax(report).status is CheckStatus.FAILED


async def test_install_script_packages_alone_never_block_a_passing_check(tmp_path: Path) -> None:
    files = _files({"typecheck": "tsc"}, _lock("esbuild"))
    report, _, _ = await _validate(tmp_path, (TS,), files=files)
    assert _syntax(report).status is CheckStatus.PASSED


async def test_a_missing_module_without_install_script_packages_stays_failed(
    tmp_path: Path,
) -> None:
    runner = FakeRunner()
    _answer(runner, 1, ESBUILD_MISSING, base=0)
    report, _, _ = await _validate(
        tmp_path, (TS,), runner, files=_files({"typecheck": "tsc"}, _lock())
    )
    assert _syntax(report).status is CheckStatus.FAILED


def test_install_script_names_come_from_the_lock_entries_only() -> None:
    lock = _lock("esbuild", "@scope/native")
    lock["packages"]["node_modules/a/node_modules/deep"] = {"hasInstallScript": True}  # type: ignore[index]
    assert install_script_names(lock) == ("@scope/native", "deep", "esbuild")
    assert install_script_names({"packages": "x"}) == ()
    assert install_script_names({}) == ()


# --- mixed JavaScript and TypeScript repositories ----------------------------------------------

TS_CASES = {
    "ts": TS,
    "mts": FileChange("src/m.mts", ChangeOp.CREATE, b"export const m = 1;\n"),
    "cts": FileChange("src/c.cts", ChangeOp.CREATE, b"export const c = 1;\n"),
    "dts": FileChange("src/types.d.ts", ChangeOp.CREATE, b"export type T = number;\n"),
}


@pytest.mark.parametrize("change", TS_CASES.values(), ids=TS_CASES.keys())
async def test_typescript_family_changes_use_the_typecheck_script_whatever_the_repo_language(
    tmp_path: Path, change: FileChange
) -> None:
    report, _, fake = await _validate(tmp_path, (change,), files=_files({"typecheck": "tsc"}))
    assert _commands(fake) == [["npm", "run", "typecheck"]]
    assert _syntax(report).status is CheckStatus.PASSED


@pytest.mark.parametrize("change", TS_CASES.values(), ids=TS_CASES.keys())
@pytest.mark.parametrize(
    ("scripts", "expected"),
    [({"lint": "eslint .", "build": "tsc"}, "lint"), ({"build": "tsc"}, "build")],
)
async def test_typescript_family_changes_fall_back_to_lint_then_build_like_tsx(
    tmp_path: Path, change: FileChange, scripts: dict[str, str], expected: str
) -> None:
    report, _, fake = await _validate(tmp_path, (change,), files=_files(scripts))
    assert _commands(fake) == [["npm", "run", expected]]  # never node --check on TypeScript
    syntax = _syntax(report)
    assert syntax.status is CheckStatus.PASSED
    assert f"npm run {expected}: passed" in (syntax.detail or "")
    assert "weaker proof, not a type check" in (syntax.detail or "")
    assert "typecheck" not in (syntax.detail or "")  # a lint/build pass is never a type check


TS_OR_CONFIG = {**TS_CASES, "tsconfig": FileChange("tsconfig.app.json", ChangeOp.CREATE, b"{}")}


@pytest.mark.parametrize("change", TS_OR_CONFIG.values(), ids=TS_OR_CONFIG.keys())
async def test_typescript_family_changes_without_any_check_script_are_blocked(
    tmp_path: Path, change: FileChange
) -> None:
    report, _, fake = await _validate(tmp_path, (change,), files=_files({"start": "node ."}))
    syntax = _syntax(report)
    assert syntax.status is CheckStatus.BLOCKED and syntax.reason_code == "check_script_unavailable"
    assert fake.runs() == [] and report.decision is Decision.BLOCKED


@pytest.mark.parametrize("name", ["src/n.js", "src/n.mjs", "src/n.cjs"])
async def test_javascript_in_a_typescript_repo_is_node_checked_not_typechecked(
    tmp_path: Path, name: str
) -> None:
    files = _files({"typecheck": "tsc"})
    change = FileChange(name, ChangeOp.CREATE, b"module.exports = 1;\n")
    report, _, fake = await _validate(tmp_path, (change,), files=files)
    assert _commands(fake) == [["node", "--check", name]]
    assert _syntax(report).status is CheckStatus.PASSED


async def test_allow_js_repository_still_node_checks_js_and_typechecks_only_ts_family(
    tmp_path: Path,
) -> None:
    files = {
        **_files({"typecheck": "tsc"}),
        "tsconfig.json": b'{"compilerOptions":{"allowJs":true,"checkJs":true}}',
    }
    report, _, fake = await _validate(tmp_path, (JS,), files=files)
    assert _commands(fake) == [["node", "--check", "src/a.js"]]
    assert "typecheck" not in (_syntax(report).detail or "")


async def test_both_in_one_change_give_two_distinct_stages(tmp_path: Path) -> None:
    report, _, fake = await _validate(tmp_path, (JS, TS), files=_files({"typecheck": "tsc"}))
    assert _commands(fake) == [["node", "--check", "src/a.js"], ["npm", "run", "typecheck"]]
    detail = _syntax(report).detail or ""
    assert "node --check: 1 JavaScript file(s) parsed" in detail
    assert "npm run typecheck: passed" in detail


async def test_a_js_syntax_error_and_a_typecheck_are_not_conflated(tmp_path: Path) -> None:
    runner = FakeRunner()
    _answer(runner, 1, b"SyntaxError: Unexpected token '='\n", only="--check")
    report, _, fake = await _validate(
        tmp_path, (JS, TS), runner, files=_files({"typecheck": "tsc"})
    )
    assert _syntax(report).reason_code == "syntax_error" and len(fake.runs()) == 1


async def test_one_script_run_covers_jsx_and_typescript_together(tmp_path: Path) -> None:
    report, _, fake = await _validate(
        tmp_path, (JSX, TS), files=_files({"typecheck": "tsc", "lint": "eslint ."})
    )
    assert _commands(fake) == [["npm", "run", "typecheck"]]
    assert _syntax(report).status is CheckStatus.PASSED


# --- repository fixtures: JS, TS, React/Vite, Express ------------------------------------------


@pytest.mark.parametrize(
    ("scripts", "expected"),
    [
        ({"typecheck": "tsc --noEmit"}, True),
        ({"lint": "eslint ."}, True),
        ({"build": "vite build"}, True),
        ({"start": "node server.js", "test": "mocha"}, False),
        ({"lint": "  "}, False),
        ({}, False),
    ],
)
def test_bundle_is_prepared_whenever_a_repository_script_check_can_run(
    tmp_path: Path, scripts: dict[str, str], expected: bool
) -> None:
    (tmp_path / "package.json").write_text(json.dumps({"scripts": scripts}))
    assert has_check_script(tmp_path) is expected


# --- T7: the judge is not editable by the change ------------------------------------------------

WEAKEN = {
    "tsconfig": FileChange(
        "tsconfig.json", ChangeOp.MODIFY, b'{"compilerOptions":{"noCheck":true}}'
    ),
    "tsconfig-base": FileChange("tsconfig.base.json", ChangeOp.CREATE, b"{}"),
    "tsconfig-deleted": FileChange("tsconfig.json", ChangeOp.DELETE, None),
}


@pytest.mark.parametrize("weaker", WEAKEN.values(), ids=WEAKEN.keys())
async def test_a_change_that_edits_the_config_its_check_reads_is_never_passed(
    tmp_path: Path, weaker: FileChange
) -> None:
    files = _files({"typecheck": "tsc", "lint": "eslint ."})
    if weaker.op is not ChangeOp.CREATE:
        files[weaker.path] = b"{}"
    report, _, fake = await _validate(tmp_path, (TS, weaker), files=files)
    syntax = _syntax(report)
    assert syntax.status is CheckStatus.FAILED and syntax.reason_code == "node_script_changed"
    assert not any(c[0] == "npm" for c in _commands(fake)) and report.decision is Decision.FAILED


TOOL_CONFIGS = {
    "eslint-flat": FileChange("eslint.config.mjs", ChangeOp.MODIFY, b"export default [];\n"),
    "vite": FileChange("vite.config.js", ChangeOp.MODIFY, b"export default {};\n"),
    "jest-cjs": FileChange("jest.config.cjs", ChangeOp.MODIFY, b"module.exports = {};\n"),
}


@pytest.mark.parametrize("weaker", TOOL_CONFIGS.values(), ids=TOOL_CONFIGS.keys())
async def test_a_root_tool_config_cannot_be_edited_when_lint_or_build_judges(
    tmp_path: Path, weaker: FileChange
) -> None:
    files = {**_files({"lint": "eslint ."}), weaker.path: b"{}"}
    report, _, fake = await _validate(tmp_path, (JSX, weaker), files=files)
    assert _syntax(report).reason_code == "node_script_changed"
    assert not any(c[0] == "npm" for c in _commands(fake))


@pytest.mark.parametrize("path", ["vite.config.ts", "tailwind.config.js", "next.config.mjs"])
async def test_a_root_tool_config_is_a_subject_not_a_judge_of_the_typecheck(
    tmp_path: Path, path: str
) -> None:
    config = FileChange(path, ChangeOp.MODIFY, b"export default {};\n")
    files = {**_files({"typecheck": "tsc"}), path: b"{}"}
    report, _, _ = await _validate(tmp_path, (TS, config), files=files)
    assert _syntax(report).status is CheckStatus.PASSED  # same outcome for .ts and .js


async def test_a_file_the_script_merely_names_as_input_stays_editable(tmp_path: Path) -> None:
    entry = FileChange("src/index.js", ChangeOp.MODIFY, b"export const x = 1;\n")
    files = {
        **_files({"build": "webpack --mode production ./src/index.js src/app.jsx"}),
        "src/index.js": b"1;\n",
    }
    report, _, fake = await _validate(tmp_path, (JSX, entry), files=files)
    assert _syntax(report).status is CheckStatus.PASSED
    assert any(c[0] == "npm" for c in _commands(fake))


@pytest.mark.parametrize(
    "script",
    [
        "eslint --config ./ci/eslint.js .",
        "eslint -c ci/eslint.js .",
        "tsc --noEmit --project=ci/eslint.js",
        "sh scripts/check.sh && node ci/eslint.js",
        "./ci/eslint.js",
    ],
)
async def test_a_file_the_script_executes_or_reads_as_config_cannot_be_edited(
    tmp_path: Path, script: str
) -> None:
    helper = FileChange("ci/eslint.js", ChangeOp.MODIFY, b"module.exports = {};\n")
    files = {**_files({"lint": script}), "ci/eslint.js": b"1;\n", "scripts/check.sh": b"true\n"}
    report, _, _ = await _validate(tmp_path, (JSX, helper), files=files)
    assert _syntax(report).reason_code == "node_script_changed"


async def test_a_file_the_selected_script_runs_cannot_be_edited_by_the_change(
    tmp_path: Path,
) -> None:
    files = {**_files({"lint": "node ./scripts/lint.js --fix-none"}), "scripts/lint.js": b"1;\n"}
    script = FileChange("scripts/lint.js", ChangeOp.MODIFY, b"process.exit(0);\n")
    report, _, fake = await _validate(tmp_path, (JSX, script), files=files)
    assert _syntax(report).reason_code == "node_script_changed"
    assert not any(c[0] == "npm" for c in _commands(fake))


async def test_a_file_that_is_not_part_of_the_script_stays_editable(tmp_path: Path) -> None:
    other = FileChange("scripts/other.js", ChangeOp.MODIFY, b"module.exports = 1;\n")
    files = {
        **_files({"lint": "node scripts/lint.js", "start": "node scripts/other.js"}),
        "scripts/other.js": b"1;\n",
    }
    report, _, _ = await _validate(tmp_path, (JSX, other), files=files)
    assert _syntax(report).status is CheckStatus.PASSED


@pytest.mark.parametrize(
    "edited",
    [
        {"typecheck": "npm run tc", "tc": "true"},  # the script it delegates to
        {"typecheck": "npm run tc", "tc": "tsc", "pretypecheck": "true"},  # a hook
        {"typecheck": "npm run tc", "tc": "tsc", "start": "node x.js"},  # any scripts edit
    ],
    ids=["delegate", "hook", "other-script"],
)
async def test_the_whole_scripts_block_must_stay_as_it_was(
    tmp_path: Path, edited: dict[str, str]
) -> None:
    files = _files({"typecheck": "npm run tc", "tc": "tsc"})
    package = FileChange("package.json", ChangeOp.MODIFY, json.dumps({"scripts": edited}).encode())
    report, _, fake = await _validate(tmp_path, (TS, package), files=files)
    assert _syntax(report).reason_code == "node_script_changed" and fake.runs() == []


# --- T7: JSX inside .js is only weaker proof ----------------------------------------------------


async def test_jsx_in_js_with_only_a_typecheck_script_is_blocked_not_passed(
    tmp_path: Path,
) -> None:
    runner = FakeRunner()
    _answer(runner, 1, JSX_ERROR, only="--check")
    report, _, fake = await _validate(
        tmp_path, (JS_WITH_JSX,), runner, files=_files({"typecheck": "tsc"})
    )
    syntax = _syntax(report)
    assert syntax.status is CheckStatus.BLOCKED and syntax.reason_code == "check_script_unavailable"
    assert _commands(fake) == [["node", "--check", "src/a.js"]]


async def test_jsx_in_js_judged_by_a_lint_script_is_labelled_weaker_proof(tmp_path: Path) -> None:
    runner = FakeRunner()
    _answer(runner, 1, JSX_ERROR, only="--check")
    files = _files({"typecheck": "tsc", "lint": "eslint ."})
    report, _, fake = await _validate(tmp_path, (JS_WITH_JSX,), runner, files=files)
    assert _commands(fake) == [["node", "--check", "src/a.js"], ["npm", "run", "lint"]]
    detail = _syntax(report).detail or ""
    assert _syntax(report).status is CheckStatus.PASSED
    assert "src/a.js" in detail and "weaker proof" in detail


async def test_jsx_in_js_beside_a_tsx_change_uses_the_script_that_ran(tmp_path: Path) -> None:
    runner = FakeRunner()
    _answer(runner, 1, JSX_ERROR, only="--check")
    report, _, fake = await _validate(
        tmp_path, (JS_WITH_JSX, TSX), runner, files=_files({"lint": "eslint ."})
    )
    assert _commands(fake) == [["node", "--check", "src/a.js"], ["npm", "run", "lint"]]
    assert "weaker proof" in (_syntax(report).detail or "")


async def test_a_source_line_echoing_the_message_is_not_taken_for_jsx(tmp_path: Path) -> None:
    runner = FakeRunner()
    _answer(runner, 1, b"src/a.js:1\n// Unexpected token '<'\nSyntaxError: Unexpected token '='\n")
    report, _, _ = await _validate(tmp_path, (JS,), runner, files=_files({"lint": "eslint ."}))
    assert _syntax(report).reason_code == "syntax_error"


# --- T7: deleted files and package.json are checked too ----------------------------------------


@pytest.mark.parametrize("path", ["src/b.ts", "src/view.tsx", "src/a.js"])
async def test_deleting_a_code_file_runs_the_repository_check(tmp_path: Path, path: str) -> None:
    change = FileChange(path, ChangeOp.DELETE, None)
    files = {**_files({"typecheck": "tsc"}), "src/view.tsx": b"export const V = 1;\n"}
    report, _, fake = await _validate(tmp_path, (change,), files=files)
    assert _commands(fake) == [["npm", "run", "typecheck"]]
    assert _syntax(report).status is CheckStatus.PASSED


async def test_deleting_a_typescript_file_without_a_typecheck_script_runs_lint(
    tmp_path: Path,
) -> None:
    change = FileChange("src/b.ts", ChangeOp.DELETE, None)
    report, _, fake = await _validate(tmp_path, (change,), files=_files({"lint": "eslint ."}))
    assert _commands(fake) == [["npm", "run", "lint"]]
    assert _syntax(report).status is CheckStatus.PASSED
    assert "weaker proof" in (_syntax(report).detail or "")


async def test_a_package_json_change_runs_the_repository_check(tmp_path: Path) -> None:
    files = _files({"typecheck": "tsc"})
    package = FileChange("package.json", ChangeOp.MODIFY, files["package.json"])
    report, _, fake = await _validate(tmp_path, (package,), files=files)
    assert _commands(fake) == [["npm", "run", "typecheck"]]
    assert _syntax(report).status is CheckStatus.PASSED


# --- T7: file names the shared argv policy refuses are BLOCKED, never skipped or passed --------


@pytest.mark.parametrize(
    "name", ["pages/[id].js", "src/@types/x.js", "src/a+b.js", "src/h\u00e9llo.js"]
)
async def test_a_file_name_outside_the_argv_policy_blocks_the_check(
    tmp_path: Path, name: str
) -> None:
    change = FileChange(name, ChangeOp.CREATE, b"module.exports = 1;\n")
    report, _, fake = await _validate(tmp_path, (change,), files=_files({"typecheck": "tsc"}))
    syntax = _syntax(report)
    assert syntax.status is CheckStatus.BLOCKED and syntax.reason_code == "syntax_check_incomplete"
    assert fake.runs() == []


# --- T7: install-script attribution --------------------------------------------------------------


async def test_a_stack_frame_inside_a_native_package_is_not_attribution(tmp_path: Path) -> None:
    runner = FakeRunner()
    _answer(
        runner,
        1,
        b"Error: ENOENT: no such file or directory, open '/workspace/src/data.json'\n"
        b"    at Object.openSync (node:fs:573:18)\n"
        b"    at build (/workspace/node_modules/esbuild/lib/main.js:10:5)\n",
        base=0,
    )
    files = _files({"typecheck": "tsc"}, _lock("esbuild"))
    report, _, _ = await _validate(tmp_path, (TS,), runner, files=files)
    assert _syntax(report).status is CheckStatus.FAILED


@pytest.mark.parametrize(
    "stderr",
    [
        b"src/esbuild.config.ts(2,20): error TS2307: Cannot find module './plugins'\n",
        b"Error: Cannot find module 'esbuild/foo' imported from src/a.js\n",  # a subpath, not the binary
        b"error TS2307: Cannot find module 'esbuild' or its corresponding type declarations.\n",
        b"esbuild: build started\nError: ENOENT: no such file src/x.ts\n",  # two different lines
        b"src/esbuild-plugin.ts: Cannot find module './esbuild.js'\n",  # a repository file name
    ],
    ids=["ts-diagnostic", "subpath", "ts-types", "other-line", "repo-file"],
)
async def test_a_repository_error_that_merely_mentions_an_install_script_package_is_failed(
    tmp_path: Path, stderr: bytes
) -> None:
    runner = FakeRunner()
    _answer(runner, 2, stderr, base=0)
    files = _files({"typecheck": "tsc"}, _lock("esbuild"))
    report, _, _ = await _validate(tmp_path, (TS,), runner, files=files)
    syntax = _syntax(report)
    assert syntax.status is CheckStatus.FAILED and syntax.reason_code == "typecheck_failed"


# --- T7: the weaker-proof label reaches the pull request and the Jira comment -------------------


async def test_the_lint_label_reaches_the_pull_request_and_the_jira_comment(
    tmp_path: Path,
) -> None:
    report, d, _ = await _validate(tmp_path, (TSX,), files=_files({"lint": "eslint ."}))
    assert report.tests_not_run
    body = build_pull_request(manifest_of(report, d), report, draft=True).body
    assert "repository lint script; not a test" in body and "weaker proof" in body
    outcome, _ = _validation_outcome(report, "KAN-1", "")
    assert "repository lint script; not a test" in outcome and "weaker proof" in outcome
    typed, d2, _ = await _validate(tmp_path / "t", (TS,), files=_files({"typecheck": "tsc"}))
    assert "weaker proof" not in build_pull_request(manifest_of(typed, d2), typed, draft=True).body
    assert "weaker proof" not in _validation_outcome(typed, "KAN-1", "")[0]
