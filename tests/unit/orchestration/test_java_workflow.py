"""A Java (Maven) repository through the workflow with the real engine and the Java toolchain
(scripted docker): the Maven project is detected at plan, whatever the task options, a Gradle-only
or pom-less repository is BLOCKED before any agent run with a Jira hint, and the dependency bundle
is prepared for the agent and for validation even when no test was asked for."""

from pathlib import Path
from typing import Any, cast

import pytest

from ai_code_change_agent.agents.coding.schemas import ImplementationPlan
from ai_code_change_agent.application.dependencies.maven import MavenDependencyToolchain
from ai_code_change_agent.application.dependencies.ports import (
    DependencyBundle,
    MavenProjectFiles,
)
from ai_code_change_agent.domain.changes.states import AttemptStatus as S
from ai_code_change_agent.domain.dependencies.policy import DependencyRequest
from ai_code_change_agent.domain.repositories.command_policy import CommandPolicy
from ai_code_change_agent.domain.repositories.templates import java_profile_document
from ai_code_change_agent.execution.docker.java_toolchain import JAVA_CONTAINER
from ai_code_change_agent.execution.docker.runtime import DockerWorkspaceRuntime
from ai_code_change_agent.orchestration.steps import _java_unsupported_lines
from ai_code_change_agent.validation.engine import ValidationEngine
from ai_code_change_agent.validation.java_checks import JAVA_CHECKS
from tests.support.workflow import Rig, StubReader, make_rig
from tests.unit.execution.fakes import IMAGE, NOW
from tests.unit.orchestration.test_task_options_workflow import OptionsJira, run

REPOSITORY = "https://repo.maven.apache.org/maven2"
POM = b"<project><modelVersion>4.0.0</modelVersion><artifactId>a</artifactId></project>"
PLAIN = {
    "pom.xml": POM,
    "src/main/java/a/App.java": b"package a;\npublic class App {}\n",
}
PATH = "src/main/java/a/App.java"


class FakeMavenPreparer:
    def __init__(self, root: Path) -> None:
        self.root = root
        self.staged: list[MavenProjectFiles] = []
        self.calls: list[tuple[DependencyRequest, ...]] = []

    def stage(self, files: MavenProjectFiles) -> None:
        self.staged.append(files)

    async def prepare(self, requests: tuple[DependencyRequest, ...]) -> DependencyBundle:
        self.calls.append(requests)
        site = self.root / "k1" / "repo"
        site.mkdir(parents=True, exist_ok=True)
        return DependencyBundle("k1", "b" * 64, str(site), ())


async def _java_rig(
    tmp_path: Path, files: dict[str, bytes], *labels: str
) -> tuple[Rig, FakeMavenPreparer]:
    rig = await make_rig(
        tmp_path,
        profile=java_profile_document(),
        approval_mode="automatic",
        reader=StubReader(files),
    )
    rig.deps.jira = OptionsJira(*labels)
    runner = rig.deps.runtime._runner  # type: ignore[attr-defined]
    runtime = DockerWorkspaceRuntime(
        root=tmp_path / "java-ws",
        images={"java": IMAGE},
        policy=CommandPolicy(),
        runner=runner,
        clock=lambda: NOW,
        uid=1000,
        gid=1000,
        containers={"java": JAVA_CONTAINER},
        dependency_root=tmp_path / "deps",
    )
    preparer = FakeMavenPreparer(tmp_path / "deps")
    rig.deps.runtime = runtime
    rig.deps.engine = ValidationEngine(runtime, toolchains={"java": JAVA_CHECKS})
    rig.deps.toolchains = frozenset({"java"})
    rig.deps.dependency_toolchains = {
        "java": MavenDependencyToolchain(repository_url=REPOSITORY, preparer=preparer)
    }
    rig.agent.plan_result = ImplementationPlan.model_validate(
        {
            "summary": "s",
            "acceptance_criteria": ["a"],
            "changes": [{"path": PATH, "operation": "modify", "purpose": "p"}],
            "tests": [],
        }
    )
    rig.agent.edits = [{PATH: b"package a;\npublic class App { int x; }\n"}]
    return rig, preparer


async def test_a_maven_project_discovers_and_prepares_its_bundle_without_any_task_option(
    tmp_path: Path,
) -> None:
    rig, preparer = await _java_rig(tmp_path, PLAIN)
    await run(rig)
    # the poms are the only input (one request, nothing the plan added), for plan and validation
    assert preparer.calls and all([r.name for r in c] == ["maven-project"] for c in preparer.calls)
    assert preparer.staged and preparer.staged[0].poms[0][0] == "pom.xml"
    assert rig.agent.stories and {s.toolchain for s in rig.agent.stories} == {"java"}


UNSUPPORTED = {
    "gradle-only": (
        {"build.gradle": b"plugins { id 'java' }\n", "pom.xml": None},
        "dependency_java_unsupported",
    ),
    "no-build-file": ({"pom.xml": None}, "dependency_manifest_invalid"),
    "malformed-pom": ({"pom.xml": b"<project>"}, "dependency_manifest_invalid"),
}


@pytest.mark.parametrize("case", UNSUPPORTED.values(), ids=UNSUPPORTED.keys())
async def test_an_unsupported_java_project_is_blocked_before_any_agent_work(
    tmp_path: Path, case: tuple[dict[str, bytes | None], str]
) -> None:
    override, code = case
    merged = {**PLAIN, **override}
    files = {k: v for k, v in merged.items() if v is not None}
    rig, preparer = await _java_rig(tmp_path, files)
    a = await run(rig)
    assert (a.status, a.failure_code) == (S.BLOCKED, code)
    assert preparer.calls == [] and rig.publisher.requests == []
    assert rig.agent.feedback == []  # the agent never implemented anything


def test_only_the_java_unsupported_code_has_a_dependency_hint() -> None:
    class Attempt:
        failure_code = "dependency_java_unsupported"

    hint = _java_unsupported_lines(cast(Any, Attempt()))
    assert hint.startswith("Hint (dependency_java_unsupported):") and "Maven" in hint
    Attempt.failure_code = "dependency_manifest_invalid"
    assert (
        _java_unsupported_lines(cast(Any, Attempt())) == ""
    )  # Python and Node comments are unchanged
