"""T6: repository-script checks (JSX/TSX), install-script packages, mixed JavaScript/TypeScript
repositories: routed by changed-file extension and repository evidence, never by primary language."""

import json
from pathlib import Path

import pytest

from ai_code_change_agent.application.workspaces.models import ChangeOp, FileChange
from ai_code_change_agent.domain.dependencies.node_project import (
    has_check_script,
    install_script_names,
)
from ai_code_change_agent.validation.eligibility import delivery_refusals
from ai_code_change_agent.validation.schemas import CheckStatus, Decision
from tests.unit.execution.fakes import FakeRunner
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
    _answer(runner, 1, b"src/view.jsx 3:1 error no-undef\n")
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


@pytest.mark.parametrize(
    "stderr",
    [
        ESBUILD_MISSING,
        b"error: ERR_MODULE_NOT_FOUND esbuild native binary\n",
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
    _answer(runner, 2, stderr)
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
    _answer(runner, 1, ESBUILD_MISSING)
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
    "tsconfig": FileChange("tsconfig.json", ChangeOp.MODIFY, b'{"compilerOptions": {}}\n'),
}


@pytest.mark.parametrize("change", TS_CASES.values(), ids=TS_CASES.keys())
async def test_typescript_family_changes_use_the_typecheck_script_whatever_the_repo_language(
    tmp_path: Path, change: FileChange
) -> None:
    report, _, fake = await _validate(tmp_path, (change,), files=_files({"typecheck": "tsc"}))
    assert _commands(fake) == [["npm", "run", "typecheck"]]
    assert _syntax(report).status is CheckStatus.PASSED


@pytest.mark.parametrize("change", TS_CASES.values(), ids=TS_CASES.keys())
async def test_typescript_family_changes_never_fall_back_to_lint_or_build(
    tmp_path: Path, change: FileChange
) -> None:
    files = _files({"lint": "eslint .", "build": "tsc"})
    report, _, fake = await _validate(tmp_path, (change,), files=files)
    assert _syntax(report).reason_code == "typecheck_unavailable" and fake.runs() == []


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
