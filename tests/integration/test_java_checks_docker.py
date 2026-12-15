"""Real Docker: the Java toolchain inside the hardened sandbox (task W5 minimal profile entry; the
Maven checks proper are covered by test_java_dependency_bundle_docker.py). A real JDK compiles and
runs a program in the read-only, network-less container with the toolchain's fixed environment.
A local result (Docker Desktop), not the Linux acceptance run. A missing Docker or image is a
SKIP with a reason (make image-build-java)."""

import os
import shutil
import subprocess
import uuid
from collections.abc import Iterator
from datetime import UTC, datetime
from pathlib import Path

import pytest

from ai_code_change_agent.application.workspaces.models import WorkspaceHandle
from ai_code_change_agent.domain.dependencies.maven_project import JAVA_RUNTIME_MAJOR
from ai_code_change_agent.execution.docker.java_toolchain import JAVA_CONTAINER
from ai_code_change_agent.execution.docker.sandbox import SandboxLimits, sandbox_run_argv

pytestmark = pytest.mark.docker
IMAGE = os.environ.get("WORKSPACE_JAVA_IMAGE", "ai-code-change-agent/execution-java:0.1.0")
UID = 4242


def _docker(*args: str, timeout: int = 120) -> subprocess.CompletedProcess[str]:
    return subprocess.run(  # noqa: S603 - fixed docker argv in a test helper
        ["docker", *args],  # noqa: S607
        capture_output=True,
        text=True,
        timeout=timeout,
        check=False,
    )


@pytest.fixture(scope="module", autouse=True)
def docker_ready() -> None:
    if shutil.which("docker") is None:
        pytest.skip("docker CLI not found")
    if _docker("version", "--format", "{{.Server.Version}}").returncode != 0:
        pytest.skip("docker daemon not reachable")
    if _docker("image", "inspect", IMAGE).returncode != 0:
        pytest.skip(f"java image '{IMAGE}' is not built (make image-build-java)")


@pytest.fixture
def sandbox(tmp_path: Path) -> Iterator[str]:
    work = tmp_path / "work"
    work.mkdir()
    work.chmod(0o777)
    name = f"aica-sbx-{uuid.uuid4().hex[:8]}-{uuid.uuid4().hex[:12]}"
    handle = WorkspaceHandle(
        id="ws-java-checks", request_id=uuid.uuid4(), attempt_id=uuid.uuid4(),
        repository_id=uuid.uuid4(), profile_version_id=uuid.uuid4(),
        base_commit_sha="a" * 40, baseline_tree_hash="b" * 64, created_at=datetime.now(UTC),
    )  # fmt: skip
    argv = sandbox_run_argv(
        docker="docker", name=name, image=IMAGE, work=work, handle=handle, writable=True,
        limits=SandboxLimits(memory_mb=1024, pids=256, lifetime_seconds=180),
        uid=UID, gid=UID, toolchain=JAVA_CONTAINER,
    )  # fmt: skip
    started = subprocess.run(argv, capture_output=True, text=True, timeout=60, check=False)  # noqa: S603
    assert started.returncode == 0, started.stderr
    try:
        yield name
    finally:
        _docker("rm", "-f", name)


def _exec(name: str, script: str) -> subprocess.CompletedProcess[str]:
    return _docker("exec", name, "/bin/sh", "-c", script)


def test_a_program_compiles_and_runs_in_the_hardened_network_less_sandbox(sandbox: str) -> None:
    source = (
        "public class Hello { public static void main(String[] a) { System.out.println(42); } }"
    )
    script = (
        f"cd /workspace && printf '%s' '{source}' > Hello.java"
        f" && javac --release {JAVA_RUNTIME_MAJOR} -d /tmp/out Hello.java && java -cp /tmp/out Hello"
    )
    done = _exec(sandbox, script)
    assert done.returncode == 0, done.stdout + done.stderr
    assert done.stdout.strip() == "42"


def test_a_release_above_the_jdk_is_refused_by_the_compiler(sandbox: str) -> None:
    script = (
        "cd /workspace && echo 'class A {}' > A.java"
        f" && javac --release {JAVA_RUNTIME_MAJOR + 1} -d /tmp/out A.java"
    )
    done = _exec(sandbox, script)
    assert done.returncode != 0 and "not supported" in done.stdout + done.stderr
