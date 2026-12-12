"""Node project detection: one root npm project with a committed lockfile, or a fixed refusal."""

import json
from pathlib import Path

import pytest

from ai_code_change_agent.domain.dependencies.node_project import (
    NODE_RUNTIME_VERSION,
    detect_node_project,
    node_range_allows,
)
from ai_code_change_agent.domain.dependencies.policy import (
    DependencyFailureCode,
    DependencyPolicyError,
    unobtainable,
)

PACKAGE = {"name": "app", "version": "1.0.0", "scripts": {"build": "tsc", "typecheck": "tsc"}}
LOCK = {"name": "app", "lockfileVersion": 3, "packages": {}}


def repo(tmp_path: Path, files: dict[str, object]) -> Path:
    for name, content in files.items():
        target = tmp_path / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content if isinstance(content, str) else json.dumps(content))
    return tmp_path


def refused(tmp_path: Path, files: dict[str, object]) -> DependencyPolicyError:
    with pytest.raises(DependencyPolicyError) as raised:
        detect_node_project(repo(tmp_path, files))
    return raised.value


def test_a_root_project_with_a_lockfile_is_detected(tmp_path: Path) -> None:
    project = detect_node_project(
        repo(tmp_path, {"package.json": PACKAGE, "package-lock.json": LOCK})
    )
    assert project.lockfile_version == 3
    assert project.scripts == frozenset({"build", "typecheck"})


@pytest.mark.parametrize("version", [2, 3])
def test_lockfile_versions_2_and_3_are_accepted(tmp_path: Path, version: int) -> None:
    lock = {**LOCK, "lockfileVersion": version}
    project = detect_node_project(
        repo(tmp_path, {"package.json": PACKAGE, "package-lock.json": lock})
    )
    assert project.lockfile_version == version


def test_a_repository_without_a_package_json_is_not_a_node_project(tmp_path: Path) -> None:
    error = refused(tmp_path, {"package-lock.json": LOCK})
    assert (error.code, error.detail) == (
        DependencyFailureCode.MANIFEST_INVALID,
        "package_json_missing",
    )


@pytest.mark.parametrize("text", ["{not json", "[]", '"x"', "null", ""])
def test_an_invalid_package_json_is_refused(tmp_path: Path, text: str) -> None:
    error = refused(tmp_path, {"package.json": text, "package-lock.json": LOCK})
    assert (error.code, error.detail) == (
        DependencyFailureCode.MANIFEST_INVALID,
        "package_json_invalid",
    )


def test_a_missing_lockfile_is_refused_and_never_replaced_by_install(tmp_path: Path) -> None:
    error = refused(tmp_path, {"package.json": PACKAGE})
    assert (error.code, error.detail) == (
        DependencyFailureCode.MANIFEST_INVALID,
        "package_lock_missing",
    )


def test_a_shrinkwrap_alone_is_not_the_lockfile(tmp_path: Path) -> None:
    error = refused(tmp_path, {"package.json": PACKAGE, "npm-shrinkwrap.json": LOCK})
    assert error.detail == "package_lock_missing"


@pytest.mark.parametrize("lock", ["{broken", "[]", {"lockfileVersion": "3"}, {}])
def test_an_unreadable_lockfile_is_refused(tmp_path: Path, lock: object) -> None:
    error = refused(tmp_path, {"package.json": PACKAGE, "package-lock.json": lock})
    assert (error.code, error.detail) == (
        DependencyFailureCode.MANIFEST_INVALID,
        "package_lock_invalid",
    )


@pytest.mark.parametrize("version", [0, 1, 4])
def test_other_lockfile_versions_are_unsupported(tmp_path: Path, version: int) -> None:
    lock = {**LOCK, "lockfileVersion": version}
    error = refused(tmp_path, {"package.json": PACKAGE, "package-lock.json": lock})
    assert (error.code, error.detail) == (
        DependencyFailureCode.NODE_UNSUPPORTED,
        "lockfile_version_unsupported",
    )


@pytest.mark.parametrize(
    "name", ["yarn.lock", "pnpm-lock.yaml", "bun.lock", "bun.lockb", "deno.lock"]
)
@pytest.mark.parametrize("with_npm_lock", [True, False])
def test_another_package_manager_is_unsupported(
    tmp_path: Path, name: str, with_npm_lock: bool
) -> None:
    files: dict[str, object] = {"package.json": PACKAGE, name: ""}
    if with_npm_lock:
        files["package-lock.json"] = LOCK
    error = refused(tmp_path, files)
    assert (error.code, error.detail) == (
        DependencyFailureCode.NODE_UNSUPPORTED,
        "package_manager_unsupported",
    )


@pytest.mark.parametrize("manager", ["pnpm@9.1.0", "yarn@4.0.0", "bun@1.1.0", "npm"])
def test_a_package_manager_field_naming_another_manager_is_unsupported(
    tmp_path: Path, manager: str
) -> None:
    package = {**PACKAGE, "packageManager": manager}
    if manager.startswith("npm"):
        assert detect_node_project(
            repo(tmp_path, {"package.json": package, "package-lock.json": LOCK})
        )
        return
    error = refused(tmp_path, {"package.json": package, "package-lock.json": LOCK})
    assert error.detail == "package_manager_unsupported"


def test_npm_in_the_package_manager_field_is_accepted(tmp_path: Path) -> None:
    package = {**PACKAGE, "packageManager": "npm@11.21.3"}
    assert detect_node_project(repo(tmp_path, {"package.json": package, "package-lock.json": LOCK}))


@pytest.mark.parametrize("workspaces", [["packages/*"], {"packages": ["a"]}])
def test_workspaces_are_unsupported(tmp_path: Path, workspaces: object) -> None:
    package = {**PACKAGE, "workspaces": workspaces}
    error = refused(tmp_path, {"package.json": package, "package-lock.json": LOCK})
    assert (error.code, error.detail) == (
        DependencyFailureCode.NODE_UNSUPPORTED,
        "workspaces_unsupported",
    )


@pytest.mark.parametrize(
    "other", ["packages/a/package.json", "web/package.json", "a/b/c/package.json"]
)
def test_a_second_package_json_is_a_conflict_never_a_silent_choice(
    tmp_path: Path, other: str
) -> None:
    error = refused(
        tmp_path,
        {"package.json": PACKAGE, "package-lock.json": LOCK, other: {"name": "other"}},
    )
    assert (error.code, error.detail) == (
        DependencyFailureCode.MANIFEST_CONFLICT,
        "multiple_package_json",
    )


@pytest.mark.parametrize("ignored", ["node_modules/left-pad/package.json", ".git/x/package.json"])
def test_package_json_files_inside_node_modules_and_git_are_not_projects(
    tmp_path: Path, ignored: str
) -> None:
    files: dict[str, object] = {
        "package.json": PACKAGE,
        "package-lock.json": LOCK,
        ignored: {"name": "dep"},
    }
    assert detect_node_project(repo(tmp_path, files))


@pytest.mark.parametrize(
    "engines", [">=24", "24.x", "^24.0.0", ">=20 <26", "^20 || ^22 || ^24", "*", ""]
)
def test_engines_that_allow_the_image_node_are_accepted(tmp_path: Path, engines: str) -> None:
    package = {**PACKAGE, "engines": {"node": engines}}
    assert detect_node_project(repo(tmp_path, {"package.json": package, "package-lock.json": LOCK}))


@pytest.mark.parametrize(
    "engines", ["<24", ">=25", "^20", "18.x", "~22.1.0", "22 - 23", "^22 || ^23"]
)
def test_engines_that_exclude_the_image_node_are_unsupported(tmp_path: Path, engines: str) -> None:
    package = {**PACKAGE, "engines": {"node": engines}}
    error = refused(tmp_path, {"package.json": package, "package-lock.json": LOCK})
    assert (error.code, error.detail) == (
        DependencyFailureCode.NODE_UNSUPPORTED,
        "engines_node_excludes_runtime",
    )


@pytest.mark.parametrize("engines", ["not a range", ">=24-beta.1", 24, ["24"], ">=24 <"])
def test_engines_that_cannot_be_evaluated_are_refused_not_assumed(
    tmp_path: Path, engines: object
) -> None:
    package = {**PACKAGE, "engines": {"node": engines}}
    error = refused(tmp_path, {"package.json": package, "package-lock.json": LOCK})
    assert (error.code, error.detail) == (
        DependencyFailureCode.NODE_UNSUPPORTED,
        "engines_node_invalid",
    )


def test_engines_for_other_runtimes_are_ignored(tmp_path: Path) -> None:
    package = {**PACKAGE, "engines": {"npm": ">=99", "yarn": "1.x"}}
    assert detect_node_project(repo(tmp_path, {"package.json": package, "package-lock.json": LOCK}))


def test_a_symlinked_package_json_is_refused(tmp_path: Path) -> None:
    (tmp_path / "real.json").write_text(json.dumps(PACKAGE))
    (tmp_path / "package.json").symlink_to(tmp_path / "real.json")
    (tmp_path / "package-lock.json").write_text(json.dumps(LOCK))
    with pytest.raises(DependencyPolicyError):
        detect_node_project(tmp_path)


def test_no_node_refusal_is_ever_treated_as_unobtainable_packages(tmp_path: Path) -> None:
    """Python's tests-not-run allowance never applies: a Node repository that cannot be handled
    blocks."""
    for code, detail in [
        (DependencyFailureCode.NODE_UNSUPPORTED, "package_manager_unsupported"),
        (DependencyFailureCode.MANIFEST_CONFLICT, "multiple_package_json"),
        (DependencyFailureCode.MANIFEST_INVALID, "package_lock_missing"),
    ]:
        assert unobtainable(DependencyPolicyError(code, detail)) is None


@pytest.mark.parametrize(
    ("spec", "allowed"),
    [
        ("24", True),
        ("24.24", True),
        ("24.24.0", True),
        ("24.24.1", False),
        ("24.25", False),
        (">=24.24.0", True),
        (">24.24.0", False),
        ("<=24.24.0", True),
        ("<24.24.0", False),
        ("^24.1.0", True),
        ("^24.25.0", False),
        ("~24.24.0", True),
        ("~24.23.0", False),
        ("^0.24", False),
        ("x", True),
        ("24.x.x", True),
        (">=24.0.0 <24.24.1", True),
        ("<20 || >=24", True),
        ("20 - 24", True),
        ("20 - 24.23", False),
        (">= 24", True),
        ("v24", True),
        ("=24", True),
    ],
)
def test_node_range_semantics(spec: str, allowed: bool) -> None:
    assert NODE_RUNTIME_VERSION == (24, 24, 0)
    assert node_range_allows(spec, NODE_RUNTIME_VERSION) is allowed


@pytest.mark.parametrize("spec", ["latest", "1.2.3-beta", "^", ">=", "24.x.1", "1.2.3.4", "1 - "])
def test_unparseable_ranges_raise(spec: str) -> None:
    with pytest.raises(ValueError):
        node_range_allows(spec, NODE_RUNTIME_VERSION)
