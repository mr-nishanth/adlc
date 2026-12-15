"""The Java adapter is registered only when its image is configured (the one gate), accepts Java
repositories only then, derives every execution part from the one adapter record, and always
wants the dependency bundle (a Maven build compiles against it, whatever the task options)."""

from pathlib import Path
from typing import Any

from ai_code_change_agent.application.dependencies.maven import MavenDependencyToolchain
from ai_code_change_agent.application.jira.task_options import NO_OPTIONS
from ai_code_change_agent.composition import (
    build_sandbox_manager,
    build_workspace_runtime,
    execution_adapters,
    execution_families,
    validation_engine,
)
from ai_code_change_agent.core.config import Settings
from ai_code_change_agent.domain.repositories.templates import (
    builtin_profile,
    java_profile,
    node_profile,
    untestable,
)
from ai_code_change_agent.execution.docker.java_toolchain import JAVA_CONTAINER
from ai_code_change_agent.execution.docker.resolver_network import egress_hosts
from ai_code_change_agent.execution_adapters import accepted_languages
from ai_code_change_agent.orchestration.steps import needs_packages, packages_wanted
from ai_code_change_agent.validation.java_checks import JAVA_CHECKS
from ai_code_change_agent.validation.node_checks import NODE_CHECKS
from ai_code_change_agent.validation.python_checks import PYTHON_CHECKS
from tests.support.changes import ADD_TESTS


def _settings(tmp_path: Path, **kw: Any) -> Settings:
    return Settings(
        _env_file=None,
        workspace_root=str(tmp_path / "ws"),
        workspace_image="py:1",
        artifact_root=str(tmp_path / "artifacts"),
        **kw,
    )


def test_without_a_java_image_java_is_not_registered(tmp_path: Path) -> None:
    settings = _settings(tmp_path)
    assert execution_families(settings) == ("python",)
    assert list(execution_adapters(settings)) == ["python"]
    assert "Java" not in accepted_languages(execution_families(settings))


def test_with_a_java_image_the_java_adapter_derives_every_part(tmp_path: Path) -> None:
    settings = _settings(tmp_path, workspace_java_image="java:1")
    assert execution_families(settings) == ("python", "java")
    adapters = execution_adapters(settings)
    java = adapters["java"]
    assert list(adapters) == ["python", "java"] and java.toolchain == "java"
    assert java.image == "java:1" and java.container is JAVA_CONTAINER
    assert java.checks is JAVA_CHECKS and isinstance(java.dependencies, MavenDependencyToolchain)
    assert adapters["python"].checks is PYTHON_CHECKS and adapters["python"].image == "py:1"
    assert accepted_languages(execution_families(settings)) == ["Python", "Java"]
    assert build_workspace_runtime(settings)._images == {"python": "py:1", "java": "java:1"}
    assert build_sandbox_manager(settings)._images == {"python": "py:1", "java": "java:1"}
    engine = validation_engine(build_workspace_runtime(settings), adapters)
    assert engine._toolchains == {"python": PYTHON_CHECKS, "java": JAVA_CHECKS}


def test_node_and_java_register_side_by_side(tmp_path: Path) -> None:
    settings = _settings(tmp_path, workspace_node_image="node:1", workspace_java_image="java:1")
    assert execution_families(settings) == ("python", "node", "java")
    adapters = execution_adapters(settings)
    assert list(adapters) == ["python", "node", "java"]
    assert adapters["node"].checks is NODE_CHECKS and adapters["java"].checks is JAVA_CHECKS


def test_the_maven_resolver_may_reach_only_the_repository_host(tmp_path: Path) -> None:
    settings = _settings(tmp_path, workspace_java_image="java:1")
    toolchain = execution_adapters(settings)["java"].dependencies
    assert isinstance(toolchain, MavenDependencyToolchain)
    assert toolchain.repository_url == settings.dependency_maven_repository_url
    assert egress_hosts(toolchain.repository_url) == {"repo.maven.apache.org"}


def test_java_has_a_test_runner_so_it_is_not_untestable() -> None:
    assert not untestable(java_profile().toolchains)
    assert any(c.kind.value == "test" for c in java_profile().commands)


def test_java_always_wants_packages_python_only_for_tests_node_for_its_checks() -> None:
    py, node, java = builtin_profile(), node_profile(), java_profile()
    assert packages_wanted(NO_OPTIONS.codes, java) and packages_wanted(ADD_TESTS.codes, java)
    assert packages_wanted(ADD_TESTS.codes, py) and not packages_wanted(NO_OPTIONS.codes, py)
    assert packages_wanted(NO_OPTIONS.codes, node)
    assert not needs_packages(NO_OPTIONS.codes)  # the Python rule is unchanged
