"""The Node adapter is registered only when its image is configured (the one gate), accepts
JavaScript and TypeScript repositories only then, plans and validates "Add tests" as NOT RUN (never
a block, never a pass), and prepares the dependency bundle for the checks that use it."""

import json
from pathlib import Path
from typing import Any

import pytest

from ai_code_change_agent.application.delivery import pull_request
from ai_code_change_agent.application.dependencies.node import NodeDependencyToolchain
from ai_code_change_agent.application.jira.task_options import NO_OPTIONS
from ai_code_change_agent.composition import (
    build_sandbox_manager,
    build_workspace_runtime,
    execution_adapters,
    execution_families,
    validation_engine,
)
from ai_code_change_agent.core.config import Settings
from ai_code_change_agent.domain.dependencies.node_project import has_check_script
from ai_code_change_agent.domain.dependencies.policy import TESTS_NOT_SUPPORTED
from ai_code_change_agent.domain.repositories.templates import (
    builtin_profile,
    node_profile,
    untestable,
)
from ai_code_change_agent.execution.docker.node_toolchain import NODE_CONTAINER
from ai_code_change_agent.execution_adapters import accepted_languages
from ai_code_change_agent.orchestration.steps import needs_packages, packages_wanted
from ai_code_change_agent.validation.node_checks import NODE_CHECKS
from ai_code_change_agent.validation.python_checks import PYTHON_CHECKS
from tests.support.changes import ADD_TESTS


def _settings(tmp_path: Path, **kw: Any) -> Settings:
    return Settings(
        _env_file=None, workspace_root=str(tmp_path / "ws"), workspace_image="py:1", **kw
    )


def test_without_a_node_image_only_python_is_registered(tmp_path: Path) -> None:
    settings = _settings(tmp_path)
    assert execution_families(settings) == ("python",)
    assert list(execution_adapters(settings)) == ["python"]
    assert accepted_languages(execution_families(settings)) == ["Python"]


def test_with_a_node_image_the_node_adapter_derives_every_part(tmp_path: Path) -> None:
    settings = _settings(
        tmp_path, workspace_node_image="node:1", artifact_root=str(tmp_path / "artifacts")
    )
    assert execution_families(settings) == ("python", "node")
    adapters = execution_adapters(settings)
    node = adapters["node"]
    assert list(adapters) == ["python", "node"] and node.toolchain == "node"
    assert node.image == "node:1" and node.container is NODE_CONTAINER
    assert node.checks is NODE_CHECKS and isinstance(node.dependencies, NodeDependencyToolchain)
    assert adapters["python"].checks is PYTHON_CHECKS and adapters["python"].image == "py:1"
    assert accepted_languages(execution_families(settings)) == [
        "Python",
        "JavaScript",
        "TypeScript",
    ]
    assert build_workspace_runtime(settings)._images == {"python": "py:1", "node": "node:1"}
    assert build_sandbox_manager(settings)._images == {"python": "py:1", "node": "node:1"}
    engine = validation_engine(build_workspace_runtime(settings), adapters)
    assert engine._toolchains == {"python": PYTHON_CHECKS, "node": NODE_CHECKS}


def test_a_toolchain_without_a_test_runner_is_untestable() -> None:
    assert untestable(node_profile().toolchains) and not untestable(builtin_profile().toolchains)
    assert not untestable(()) and not untestable(("python", "node"))
    assert not any(c.kind.value == "test" for c in node_profile().commands)


def test_the_tests_not_run_wording_for_a_toolchain_without_tests() -> None:
    line = pull_request.tests_not_run_line("KAN-9", TESTS_NOT_SUPPORTED)
    assert line.startswith("TESTS NOT RUN:") and "KAN-9" in line and "toolchain" in line
    assert "packages" not in line


def test_python_wants_packages_only_for_tests_node_for_its_checks() -> None:
    py, node = builtin_profile(), node_profile()
    assert packages_wanted(ADD_TESTS.codes, py) and not packages_wanted(NO_OPTIONS.codes, py)
    assert packages_wanted(NO_OPTIONS.codes, node) and packages_wanted(ADD_TESTS.codes, node)
    assert not needs_packages(NO_OPTIONS.codes)  # Python rule unchanged


@pytest.mark.parametrize(
    ("package", "expected"),
    [
        ({"scripts": {"typecheck": "tsc --noEmit"}}, True),
        ({"scripts": {"typecheck": " "}}, False),
        ({"scripts": {"lint": "eslint ."}}, True),
        ({"scripts": {"test": "jest"}}, False),
        ({"scripts": ["typecheck"]}, False),
        ({}, False),
    ],
)
def test_a_typecheck_script_is_read_from_package_json(
    tmp_path: Path, package: dict[str, object], expected: bool
) -> None:
    (tmp_path / "package.json").write_text(json.dumps(package))
    assert has_check_script(tmp_path) is expected


def test_no_or_invalid_package_json_has_no_typecheck_script(tmp_path: Path) -> None:
    assert has_check_script(tmp_path) is False
    (tmp_path / "package.json").write_text("{not json")
    assert has_check_script(tmp_path) is False
