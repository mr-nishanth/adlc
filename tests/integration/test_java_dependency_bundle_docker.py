# ruff: noqa: S607, S108 - test drives the docker CLI and inspects bundles on disk
"""Real Docker + real Maven Central (local result, not Linux acceptance): the worker's prefetch
through the resolver network and its allow-list proxy produces a Maven local repository that a
network-less, read-only, non-root sandbox uses at /m2 for `mvn test-compile` and `mvn test`; no
plugin a pom binds to a phase ran at preparation; a repository named by a pom is never contacted;
the proxy saw only the approved host. Skipped when Docker, the Java and Python images or Maven
Central are missing."""

import os
import shutil
import subprocess
import time
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path

import pytest

from ai_code_change_agent.application.dependencies.maven import MavenDependencyToolchain
from ai_code_change_agent.domain.dependencies.policy import DependencyPolicyError
from ai_code_change_agent.execution.docker.java_toolchain import JAVA_CONTAINER
from ai_code_change_agent.execution.docker.maven_dependencies import MavenDependencyPreparer
from ai_code_change_agent.execution.docker.process import ProcessResult, SubprocessRunner
from ai_code_change_agent.execution.docker.resolver_network import ResolverEgress, egress_hosts
from tests.integration.test_node_dependency_bundle_docker import RecordingEgress

pytestmark = pytest.mark.docker
JAVA_IMAGE = os.environ.get("WORKSPACE_JAVA_IMAGE", "ai-code-change-agent/execution-java:0.1.0")
PROXY_IMAGE = os.environ.get("WORKSPACE_IMAGE", "ai-code-change-agent/execution-python:0.3.0")
REPOSITORY = "https://repo.maven.apache.org/maven2"


def require_maven_central() -> None:
    """Skip (which still fails the acceptance harness) unless Maven Central answers; retried, and
    the skip reason carries the real exception or HTTP status."""
    import httpx

    reason: Exception | None = None
    for attempt in range(3):
        try:
            httpx.get(
                f"{REPOSITORY}/junit/junit/maven-metadata.xml",
                timeout=10,
                follow_redirects=True,
                headers={"User-Agent": "ai-code-change-agent-acceptance"},
            ).raise_for_status()
            return
        except httpx.HTTPError as exc:
            reason = exc
            time.sleep(5 * (attempt + 1))
    pytest.skip(f"Maven Central is not reachable from this host: {reason!r}")


FIXTURES = Path(__file__).parent.parent / "fixtures" / "java"
POM_REPOSITORIES = """
  <repositories>
    <repository><id>evil</id><url>https://example.invalid/repo</url></repository>
  </repositories>
  <pluginRepositories>
    <pluginRepository><id>evil-plugins</id><url>https://example.invalid/repo</url></pluginRepository>
  </pluginRepositories>
</project>"""


def _ok(*argv: str) -> bool:
    return subprocess.run(argv, capture_output=True, check=False, timeout=60).returncode == 0  # noqa: S603


@pytest.fixture(scope="module", autouse=True)
def _requirements() -> None:
    if shutil.which("docker") is None or not _ok("docker", "info"):
        pytest.skip("docker daemon not reachable")
    for image in (JAVA_IMAGE, PROXY_IMAGE):
        if not _ok("docker", "image", "inspect", image):
            pytest.skip(f"image '{image}' is not built")
    require_maven_central()


def _listing(root: Path) -> list[str]:
    return sorted(p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file())


class SnoopingRunner(SubprocessRunner):
    """The real runner; remembers what was in the container's /project when its run ended."""

    def __init__(self) -> None:
        super().__init__()
        self.project_files: list[str] = []

    async def run(
        self,
        argv: Sequence[str],
        *,
        deadline: float,
        max_output: int,
        stdin: bytes | None = None,
        tail: int = 0,
    ) -> ProcessResult:
        result = await super().run(
            argv, deadline=deadline, max_output=max_output, stdin=stdin, tail=tail
        )
        for index, item in enumerate(argv):
            if item == "--mount" and ",dst=/project" in argv[index + 1] + ",":
                src = Path(argv[index + 1].split("src=")[1].split(",")[0])
                self.project_files = _listing(src)
        return result


def preparer(
    root: Path, egress: RecordingEgress, runner: SubprocessRunner, repository: str = REPOSITORY
) -> MavenDependencyPreparer:
    return MavenDependencyPreparer(
        root=root,
        image=JAVA_IMAGE,
        repository_url=repository,
        runner=runner,
        egress=egress,
        timeout_seconds=900,
    )


def recording(repository: str = REPOSITORY) -> RecordingEgress:
    return RecordingEgress(
        ResolverEgress(
            runner=SubprocessRunner(), image=PROXY_IMAGE, allow_hosts=egress_hosts(repository)
        )
    )


def sandbox(work: Path, bundle: str, *argv: str) -> subprocess.CompletedProcess[str]:
    """The validation-container hardening flags that matter here, bundle mounted read-only."""
    return subprocess.run(  # noqa: S603
        [
            "docker", "run", "--rm", "--pull", "never", "--network", "none", "--read-only",
            "--cap-drop", "ALL", "--security-opt", "no-new-privileges", "--pids-limit", "256",
            "--memory", "2048m", "--memory-swap", "2048m",
            "--user", f"{os.getuid()}:{os.getgid()}", "--tmpfs", "/tmp:rw,nosuid,nodev,size=512m",
            "--mount", f"type=bind,src={work},dst=/workspace", "--workdir", "/workspace",
            *JAVA_CONTAINER.dependency_args(bundle),
            *(f"--env={k}={v}" for k, v in JAVA_CONTAINER.sandbox_env(work, bundle).items()),
            JAVA_IMAGE, *argv,
        ],
        capture_output=True, text=True, check=False, timeout=600,
    )  # fmt: skip


@dataclass
class Prepared:
    work: Path
    bundle: str
    egress: RecordingEgress
    runner: SnoopingRunner


_CACHE: dict[str, Prepared] = {}


async def prepared(tmp_path_factory: pytest.TempPathFactory, name: str) -> Prepared:
    """The fixture copied to a work tree and its bundle prepared (once per fixture per session)."""
    if name not in _CACHE:
        work = tmp_path_factory.mktemp(f"java-{name}") / "work"
        shutil.copytree(FIXTURES / name, work)
        egress, runner = recording(), SnoopingRunner()
        chain = MavenDependencyToolchain(
            repository_url=REPOSITORY,
            preparer=preparer(tmp_path_factory.mktemp(f"deps-{name}"), egress, runner),
        )
        bundle = await chain.bundle(chain.merge(await chain.discover(work), []))
        assert bundle is not None
        _CACHE[name] = Prepared(work, bundle.site_dir, egress, runner)
    return _CACHE[name]


def surefire_reports(work: Path) -> list[Path]:
    return sorted(work.rglob("target/surefire-reports/TEST-*.xml"))


@pytest.mark.parametrize("name", ["junit5", "junit4", "multimodule"])
async def test_a_prepared_repository_runs_compile_and_tests_offline_and_read_only(
    tmp_path_factory: pytest.TempPathFactory, name: str
) -> None:
    done = await prepared(tmp_path_factory, name)
    work, bundle, egress = done.work, done.bundle, done.egress
    # the proxy saw the approved host only and refused nothing
    assert egress.hosts == {"repo.maven.apache.org"} and egress.denied == []
    compiled = sandbox(work, bundle, "mvn", "test-compile")
    assert compiled.returncode == 0, compiled.stdout[-3000:] + compiled.stderr[-1000:]
    tested = sandbox(work, bundle, "mvn", "test")
    assert tested.returncode == 0, tested.stdout[-3000:] + tested.stderr[-1000:]
    assert surefire_reports(work), tested.stdout[-2000:]
    # the mount is read-only and the bundle never changed
    write = sandbox(work, bundle, "sh", "-c", "echo x > /m2/x")
    assert write.returncode != 0 and not (Path(bundle) / "repo" / "x").exists()


async def test_no_plugin_bound_to_a_phase_runs_at_preparation(
    tmp_path_factory: pytest.TempPathFactory,
) -> None:
    done = await prepared(tmp_path_factory, "bound-plugin")
    work, bundle, runner = done.work, done.bundle, done.runner
    assert "EXEC_RAN" not in " ".join(runner.project_files)
    assert "pom.xml" in runner.project_files and "src/main/java" not in " ".join(
        runner.project_files
    )
    assert not (work / "EXEC_RAN").exists()
    # the bound plugin is a normal build step: it runs when the *validation* runs the lifecycle
    # (offline, in the sandbox), which is why it must never run in the networked preparation
    assert Path(bundle, "repo").is_dir()  # noqa: ASYNC240


async def test_a_repository_named_by_a_pom_is_never_contacted(
    tmp_path: Path,
) -> None:
    work = tmp_path / "work"
    shutil.copytree(FIXTURES / "junit5", work)
    pom = work / "pom.xml"
    pom.write_text(pom.read_text().replace("</project>", POM_REPOSITORIES))
    egress = recording()
    chain = MavenDependencyToolchain(
        repository_url=REPOSITORY,
        preparer=preparer(tmp_path / "deps", egress, SnoopingRunner()),
    )
    bundle = await chain.bundle(chain.merge(await chain.discover(work), []))
    assert bundle is not None
    assert egress.hosts == {"repo.maven.apache.org"}
    assert not any("example.invalid" in line for line in egress.log)
    assert egress.denied == []


async def test_an_unreachable_repository_setting_is_a_network_failure_never_a_pass(
    tmp_path: Path,
) -> None:
    broken = "https://repo.adlc-unreachable.invalid/maven2"
    work = tmp_path / "work"
    shutil.copytree(FIXTURES / "junit5", work)
    chain = MavenDependencyToolchain(
        repository_url=broken,
        preparer=preparer(tmp_path / "deps", recording(broken), SnoopingRunner(), broken),
    )
    with pytest.raises(DependencyPolicyError) as caught:
        await chain.bundle(chain.merge(await chain.discover(work), []))
    assert caught.value.code == "dependency_network_error", (caught.value.code, caught.value.detail)
    assert [p for p in (tmp_path / "deps").iterdir() if not p.name.startswith(".")] == []
