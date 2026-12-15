"""Execution adapters: one record per toolchain family (docs/architecture/LLD.md, ADR in
docs/ARCHITECTURE-DECISIONS.md). Python and Node (JavaScript/TypeScript, npm; its tests are
never run) are built. Java (Maven; its tests run through Surefire) is in progress: its container,
dependency and validation parts exist (validation/java_checks.py), but no Java adapter record is
registered here yet, so Java repositories are still refused (docs/PYTHON-EXECUTION-AND-RESEARCH.md).

An adapter supplies only what is specific to a toolchain: its execution image, its container
environment and launcher argv, its dependency discovery, merge and bundle, and its validation
checks. Composition builds one mapping {family: ExecutionAdapter} and derives every part from it.
Workspaces, sandbox hardening, static and security rules, the rebuild proof, the decision and
delivery eligibility never belong to an adapter. No registry, factory or plugin loader.
"""

from collections.abc import Iterable
from dataclasses import dataclass

from ai_code_change_agent.application.dependencies.node import NodeDependencyToolchain
from ai_code_change_agent.application.dependencies.ports import DependencyPreparer
from ai_code_change_agent.application.dependencies.python import PythonDependencyToolchain
from ai_code_change_agent.application.dependencies.toolchain import DependencyToolchain
from ai_code_change_agent.domain.repositories.templates import DEFAULT_LANGUAGES
from ai_code_change_agent.execution.docker.node_toolchain import NODE_CONTAINER
from ai_code_change_agent.execution.docker.python_toolchain import PYTHON_CONTAINER
from ai_code_change_agent.execution.docker.toolchain import ContainerToolchain
from ai_code_change_agent.validation.adapter import ValidationToolchain
from ai_code_change_agent.validation.node_checks import NODE_CHECKS
from ai_code_change_agent.validation.python_checks import PYTHON_CHECKS

# Toolchain family -> the repository languages (as the Git host names them) its adapter builds and
# validates. A language is accepted only through accepted_languages(), i.e. for a family whose
# adapter is registered; a repository in any other language is refused.
ADAPTER_LANGUAGES: dict[str, tuple[str, ...]] = dict(DEFAULT_LANGUAGES)


def accepted_languages(families: Iterable[str]) -> list[str]:
    return [language for family in families for language in ADAPTER_LANGUAGES[family]]


@dataclass(frozen=True)
class ExecutionAdapter:
    toolchain: str  # the profile's toolchain family, e.g. "python"
    image: str  # the execution image (validation containers and the agent sandbox)
    container: ContainerToolchain
    dependencies: DependencyToolchain
    checks: ValidationToolchain


def python_adapter(
    *,
    image: str,
    max_packages: int,
    index_url: str,
    preparer: DependencyPreparer | None,
) -> ExecutionAdapter:
    return ExecutionAdapter(
        toolchain="python",
        image=image,
        container=PYTHON_CONTAINER,
        dependencies=PythonDependencyToolchain(
            max_packages=max_packages, index_url=index_url, preparer=preparer
        ),
        checks=PYTHON_CHECKS,
    )


def node_adapter(*, image: str, dependencies: NodeDependencyToolchain) -> ExecutionAdapter:
    return ExecutionAdapter(
        toolchain="node",
        image=image,
        container=NODE_CONTAINER,
        dependencies=dependencies,
        checks=NODE_CHECKS,
    )
