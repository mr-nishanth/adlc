"""Real Docker: the locally built Java execution image (task W2a). This is a local result
(Docker Desktop), not the Linux acceptance run.

Run with: uv run pytest -m docker -rs tests/integration/test_java_image_docker.py. A missing Docker
or image is a SKIP with a reason. Build the image with: make image-build-java."""

import json
import os
import shutil
import subprocess
import uuid
from collections.abc import Iterator
from datetime import UTC, datetime
from pathlib import Path

import pytest

from ai_code_change_agent.application.workspaces.models import WorkspaceHandle
from ai_code_change_agent.domain.dependencies.maven_project import (
    JAVA_RUNTIME_MAJOR,
    MAVEN_VERSION,
)
from ai_code_change_agent.execution.docker.java_toolchain import JAVA_CONTAINER, MAVEN_BASEDIR
from ai_code_change_agent.execution.docker.runtime import check_image_present
from ai_code_change_agent.execution.docker.sandbox import SandboxLimits, sandbox_run_argv

pytestmark = pytest.mark.docker
IMAGE = os.environ.get("WORKSPACE_JAVA_IMAGE", "ai-code-change-agent/execution-java:0.1.0")
PYTHON_IMAGE = os.environ.get("WORKSPACE_IMAGE", "ai-code-change-agent/execution-python:0.3.0")
UID = 4242  # an arbitrary non-root user: the image defines none, the runtime injects one


def _docker(*args: str, timeout: int = 60) -> subprocess.CompletedProcess[str]:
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
    """A sandbox container started with the real hardening argv and the Java toolchain."""
    work = tmp_path / "work"
    work.mkdir()
    work.chmod(0o777)
    name = f"aica-sbx-{uuid.uuid4().hex[:8]}-{uuid.uuid4().hex[:12]}"
    handle = WorkspaceHandle(
        id="ws-java-test", request_id=uuid.uuid4(), attempt_id=uuid.uuid4(),
        repository_id=uuid.uuid4(), profile_version_id=uuid.uuid4(),
        base_commit_sha="a" * 40, baseline_tree_hash="b" * 64, created_at=datetime.now(UTC),
    )  # fmt: skip
    argv = sandbox_run_argv(
        docker="docker", name=name, image=IMAGE, work=work, handle=handle, writable=True,
        limits=SandboxLimits(memory_mb=1024, pids=256, lifetime_seconds=120),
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


def test_the_image_is_the_pinned_runtime_and_declares_its_toolchain(sandbox: str) -> None:
    java = _exec(sandbox, "java -version 2>&1")
    assert f'"{JAVA_RUNTIME_MAJOR}.' in java.stdout, java.stdout
    mvn = _exec(sandbox, "mvn -version")
    assert mvn.returncode == 0, mvn.stderr
    assert f"Apache Maven {MAVEN_VERSION}" in mvn.stdout
    assert check_image_present(IMAGE, toolchain="java") == "present"
    assert (
        _docker(
            "image",
            "inspect",
            "--format",
            '{{index .Config.Labels "ai-code-change-agent.toolchain"}}',
            IMAGE,
        ).stdout.strip()
        == "java"
    )


def test_the_tools_the_deep_agents_sandbox_needs_are_present(sandbox: str) -> None:
    script = "python3 -c 'print(1+1)'; command -v sh timeout sleep grep find"
    done = _exec(sandbox, script)
    assert done.returncode == 0, done.stderr
    assert done.stdout.split()[0] == "2"
    assert _exec(sandbox, "timeout -s KILL 5 true").returncode == 0


def test_the_sandbox_runs_non_root_with_the_fixed_hardening(sandbox: str) -> None:
    assert _exec(sandbox, "id -u").stdout.strip() == str(UID)
    assert _exec(sandbox, "touch /etc/x").returncode != 0  # read-only root filesystem
    assert _exec(sandbox, "touch /tmp/x && touch /workspace/y").returncode == 0
    status = _exec(sandbox, "grep -E '^(CapEff|NoNewPrivs):' /proc/self/status").stdout
    assert "CapEff:\t0000000000000000" in status and "NoNewPrivs:\t1" in status
    assert _exec(sandbox, "tail -n +2 /proc/net/route").stdout.strip() == ""  # --network none
    assert _exec(sandbox, "ls /var/run/docker.sock").returncode != 0


def test_the_maven_basedir_is_an_empty_root_owned_directory(sandbox: str) -> None:
    assert _exec(sandbox, f"ls -A {MAVEN_BASEDIR} | wc -l").stdout.strip() == "0"
    assert _exec(sandbox, f"stat -c '%u %a' {MAVEN_BASEDIR}").stdout.strip() == "0 555"
    assert _exec(sandbox, f"touch {MAVEN_BASEDIR}/x").returncode != 0


def test_the_container_environment_is_the_toolchain_environment(sandbox: str) -> None:
    for key, value in JAVA_CONTAINER.sandbox_env(Path("."), None).items():
        done = _exec(sandbox, f"printenv {key}")
        assert done.returncode == 0, key  # set, even when empty
        assert done.stdout == value + "\n", key


def test_a_python_image_is_never_taken_for_the_java_image() -> None:
    if _docker("image", "inspect", PYTHON_IMAGE).returncode != 0:
        pytest.skip("python image not built")
    assert check_image_present(PYTHON_IMAGE, toolchain="java") == "wrong_toolchain"
    assert check_image_present(IMAGE) == "outdated"  # and the java image is no python image


def test_the_effective_controls_are_recorded_for_the_linux_acceptance_run(sandbox: str) -> None:
    """The record the acceptance harness requires: what the java sandbox is really running with,
    read back from the engine, and the image id it ran (it must be the pinned one)."""
    inspected = json.loads(_docker("inspect", sandbox).stdout)[0]
    host = inspected["HostConfig"]
    status = dict(
        line.split(":\t", 1)
        for line in _exec(
            sandbox, "grep -E '^(CapBnd|CapEff|NoNewPrivs|Seccomp):' /proc/self/status"
        ).stdout.splitlines()
    )
    assert host["NetworkMode"] == "none" and host["ReadonlyRootfs"] and not host["Privileged"]
    assert status["CapEff"] == "0" * 16 and status["NoNewPrivs"] == "1"
    record = {
        **status,
        "uid": _exec(sandbox, "id -u").stdout.strip(),
        "image_id": inspected["Image"],
        "network_mode": host["NetworkMode"],
        "readonly_rootfs": host["ReadonlyRootfs"],
        "privileged": host["Privileged"],
        "security_opt": [o.split("=")[0] for o in host["SecurityOpt"] or []],
        "pids_limit": host["PidsLimit"],
        "memory": host["Memory"],
    }
    path = os.environ.get("ACCEPTANCE_EVIDENCE")
    if path:
        file = Path(path)
        data = json.loads(file.read_text()) if file.exists() else {}
        data["java"] = record
        file.write_text(json.dumps(data, indent=2, sort_keys=True))
