"""The boundary between the two execution runtimes, with both running at once: no shared mount or
network, no Docker socket, and neither can reach the other. Needs Docker and both images: skipped
without them, except where REQUIRE_DOCKER is set (the Linux acceptance workflow)."""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import uuid
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import pytest

from ai_code_change_agent.application.workspaces.models import WorkspaceHandle
from ai_code_change_agent.execution.browser.session import BrowserSession
from ai_code_change_agent.execution.docker.java_toolchain import JAVA_CONTAINER
from ai_code_change_agent.execution.docker.node_toolchain import NODE_CONTAINER
from ai_code_change_agent.execution.docker.process import SubprocessRunner
from ai_code_change_agent.execution.docker.sandbox import SandboxLimits, sandbox_run_argv
from tests.integration.test_linux_sandbox_acceptance import IMAGE as PYTHON_IMAGE
from tests.integration.test_linux_sandbox_acceptance import Box, finish, started
from tests.support.browser_e2e import IMAGE as BROWSER_IMAGE
from tests.support.browser_e2e import docker, left_over, owned_browser_resources
from tests.support.browser_e2e import ok as docker_ok

pytestmark = pytest.mark.docker
NODE_IMAGE = os.environ.get("WORKSPACE_NODE_IMAGE", "ai-code-change-agent/execution-node:0.1.0")
JAVA_IMAGE = os.environ.get("WORKSPACE_JAVA_IMAGE", "ai-code-change-agent/execution-java:0.1.0")


@pytest.fixture(scope="module", autouse=True)
def _requirements() -> None:
    if os.environ.get("REQUIRE_DOCKER"):
        return
    cli = shutil.which("docker")
    for image in (PYTHON_IMAGE, BROWSER_IMAGE):
        if (
            cli is None
            or subprocess.run(  # noqa: S603
                [cli, "image", "inspect", image], capture_output=True, check=False, timeout=60
            ).returncode
        ):
            pytest.skip(f"needs Docker and the image {image}")


def inspect(name: str) -> dict[str, Any]:
    data: list[dict[str, Any]] = json.loads(docker("inspect", name))
    return data[0]


def mounts(container: dict[str, Any]) -> set[str]:
    return {m["Source"] for m in container["Mounts"] if m.get("Source")}


def writable_mounts(container: dict[str, Any]) -> set[str]:
    return {m["Source"] for m in container["Mounts"] if m.get("Source") and m.get("RW")}


def networks(container: dict[str, Any]) -> set[str]:
    return set(container["NetworkSettings"]["Networks"])


async def test_the_python_and_browser_runtimes_share_nothing(tmp_path: Path) -> None:
    box = Box(tmp_path / "workspaces")
    handle, sandbox = await started(box)
    try:
        async with BrowserSession.open(image=BROWSER_IMAGE, runner=SubprocessRunner()) as session:
            (name,) = box.mine()
            python = inspect(name)
            browser, proxy = inspect(session.container), inspect(session.proxy_container)

            for other in (browser, proxy):
                assert not mounts(python) & mounts(other)
                assert not any(str(tmp_path) in source for source in mounts(other))
                assert not networks(python) & networks(other)
                python_role = python["Config"]["Labels"]["aica.role"]
                assert other["Config"]["Labels"]["aica.role"] != python_role
            for container in (python, browser, proxy):
                assert not any("docker.sock" in source for source in mounts(container))
                assert not container["HostConfig"]["Privileged"]
                host = container["HostConfig"]
                # no process, IPC, user or network namespace shared with the host or a container
                assert host["PidMode"] in ("", "private")
                assert host["IpcMode"] != "host" and not host["IpcMode"].startswith("container:")
                assert host["UsernsMode"] != "host"  # the engine's own remapping is not asserted
                assert host["NetworkMode"] != "host"
                assert not host["NetworkMode"].startswith("container:")
            assert python["HostConfig"]["NetworkMode"] == "none"

            # the repository code cannot reach the browser's proxy on any of its addresses
            for network in proxy["NetworkSettings"]["Networks"].values():
                reach = (
                    "import socket; socket.create_connection(('"
                    + network["IPAddress"]
                    + "',3128),2)"
                )
                attempt = sandbox.execute(f'python -c "{reach}"')
                assert attempt.exit_code != 0 and "unreachable" in attempt.output.lower()
        assert left_over(session) == []
    finally:
        await finish(box, handle, sandbox)
    assert box.mine() == []


async def test_a_browser_failure_leaves_nothing_of_either_runtime_behind(tmp_path: Path) -> None:
    box = Box(tmp_path / "workspaces")
    handle, sandbox = await started(box)
    session_id = ""
    try:
        with pytest.raises(RuntimeError, match="browser step failed"):
            async with BrowserSession.open(image=BROWSER_IMAGE, runner=SubprocessRunner()) as s:
                session_id = s.id
                raise RuntimeError("browser step failed")
        assert left_over(session_id) == []  # the browser side is gone
        assert len(box.mine()) == 1  # the Python sandbox is its own lifecycle and still runs
    finally:
        await finish(box, handle, sandbox)
    assert box.mine() == []


async def test_a_python_failure_leaves_no_browser_resources_behind(tmp_path: Path) -> None:
    box = Box(tmp_path / "workspaces")
    handle, sandbox = await started(box)
    try:
        with pytest.raises(RuntimeError, match="python step failed"):
            async with BrowserSession.open(image=BROWSER_IMAGE, runner=SubprocessRunner()) as s:
                session_id = s.id
                await finish(box, handle, sandbox)  # the Python side ends while the browser is up
                assert box.mine() == []
                raise RuntimeError("python step failed")
        assert left_over(session_id) == []
    finally:
        await box.runtime.destroy(handle)  # idempotent: nothing is left to remove twice
    assert box.mine() == []


async def test_concurrent_browser_sessions_share_nothing_and_repeats_do_not_accumulate(
    tmp_path: Path,
) -> None:
    box = Box(tmp_path / "workspaces")
    handle, sandbox = await started(box)
    try:
        async with (
            BrowserSession.open(image=BROWSER_IMAGE, runner=SubprocessRunner()) as one,
            BrowserSession.open(image=BROWSER_IMAGE, runner=SubprocessRunner()) as two,
        ):
            first = [inspect(n) for n in (one.container, one.proxy_container)]
            second = [inspect(n) for n in (two.container, two.proxy_container)]
            assert one.id != two.id
            for a in first:
                for b in second:
                    assert not writable_mounts(a) & writable_mounts(b)  # read-only code is shared
                    # only the proxies join the default bridge (their way out); every job's own
                    # network, and the browser containers, are never shared
                    assert not networks(a) & networks(b) - {"bridge"}
        assert not networks(first[0]) & networks(second[0])
        assert left_over(one) == [] and left_over(two) == []

        before = owned_browser_resources()
        for _ in range(3):  # repeated runs end where they began
            async with BrowserSession.open(image=BROWSER_IMAGE, runner=SubprocessRunner()):
                pass
        assert owned_browser_resources() == before
        assert len(box.mine()) == 1
    finally:
        await finish(box, handle, sandbox)
    assert box.mine() == []


def _docker_run(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(  # noqa: S603 - fixed docker argv in a test helper
        ["docker", *args],  # noqa: S607
        capture_output=True, text=True, timeout=60, check=False,
    )  # fmt: skip


def _node_sandbox(work: Path) -> str:
    """A Node sandbox started with the real hardening argv (as the runtime builds it)."""
    work.mkdir(parents=True)
    work.chmod(0o777)
    name = f"aica-sbx-{uuid.uuid4().hex[:8]}-{uuid.uuid4().hex[:12]}"
    handle = WorkspaceHandle(
        id="ws-cross-node", request_id=uuid.uuid4(), attempt_id=uuid.uuid4(),
        repository_id=uuid.uuid4(), profile_version_id=uuid.uuid4(),
        base_commit_sha="a" * 40, baseline_tree_hash="b" * 64, created_at=datetime.now(UTC),
    )  # fmt: skip
    argv = sandbox_run_argv(
        docker="docker", name=name, image=NODE_IMAGE, work=work, handle=handle, writable=True,
        limits=SandboxLimits(memory_mb=256, pids=64, lifetime_seconds=120),
        uid=4242, gid=4242, toolchain=NODE_CONTAINER,
    )  # fmt: skip
    done = subprocess.run(argv, capture_output=True, text=True, timeout=60, check=False)  # noqa: S603
    assert done.returncode == 0, done.stderr
    return name


async def test_the_node_runtime_shares_nothing_with_the_python_and_browser_runtimes(
    tmp_path: Path,
) -> None:
    if not os.environ.get("REQUIRE_DOCKER") and not docker_ok("image", "inspect", NODE_IMAGE):
        pytest.skip(f"needs the node image {NODE_IMAGE}")
    box = Box(tmp_path / "workspaces")
    handle, sandbox = await started(box)
    node_name = _node_sandbox(tmp_path / "node-work")
    try:
        async with BrowserSession.open(image=BROWSER_IMAGE, runner=SubprocessRunner()) as session:
            (python_name,) = box.mine()
            python, node = inspect(python_name), inspect(node_name)
            browser, proxy = inspect(session.container), inspect(session.proxy_container)
            others = (python, browser, proxy)
            for other in others:
                assert not mounts(node) & mounts(other)
                assert not networks(node) & networks(other) - {"none"}  # 'none' is no network
            assert node["Config"]["Labels"]["aica.role"] == python["Config"]["Labels"]["aica.role"]
            for container in (node, python, browser, proxy):
                assert not any("docker.sock" in source for source in mounts(container))
                host = container["HostConfig"]
                assert not host["Privileged"] and host["NetworkMode"] != "host"
                assert host["PidMode"] in ("", "private")
                assert host["IpcMode"] != "host" and not host["IpcMode"].startswith("container:")
            assert node["HostConfig"]["NetworkMode"] == "none"  # no network at all, like python
            assert node["Config"]["Image"] == NODE_IMAGE  # its own image, never another family's
            # the repository code in the node sandbox cannot reach the browser's proxy
            for network in proxy["NetworkSettings"]["Networks"].values():
                reach = (
                    "require('net').connect(3128,'" + network["IPAddress"] + "')"
                    ".on('error',()=>process.exit(7))"
                )
                assert _docker_run("exec", node_name, "node", "-e", reach).returncode == 7
    finally:
        _docker_run("rm", "-f", node_name)
        await finish(box, handle, sandbox)
    assert box.mine() == []
    assert _docker_run("ps", "-aq", "--filter", f"name={node_name}").stdout.split() == []


def _java_sandbox(work: Path) -> str:
    """A Java sandbox started with the real hardening argv (as the runtime builds it)."""
    work.mkdir(parents=True)
    work.chmod(0o777)
    name = f"aica-sbx-{uuid.uuid4().hex[:8]}-{uuid.uuid4().hex[:12]}"
    handle = WorkspaceHandle(
        id="ws-cross-java", request_id=uuid.uuid4(), attempt_id=uuid.uuid4(),
        repository_id=uuid.uuid4(), profile_version_id=uuid.uuid4(),
        base_commit_sha="a" * 40, baseline_tree_hash="b" * 64, created_at=datetime.now(UTC),
    )  # fmt: skip
    argv = sandbox_run_argv(
        docker="docker", name=name, image=JAVA_IMAGE, work=work, handle=handle, writable=True,
        limits=SandboxLimits(memory_mb=512, pids=128, lifetime_seconds=120),
        uid=4242, gid=4242, toolchain=JAVA_CONTAINER,
    )  # fmt: skip
    done = subprocess.run(argv, capture_output=True, text=True, timeout=60, check=False)  # noqa: S603
    assert done.returncode == 0, done.stderr
    return name


async def test_the_java_runtime_shares_nothing_with_the_python_and_browser_runtimes(
    tmp_path: Path,
) -> None:
    if not os.environ.get("REQUIRE_DOCKER") and not docker_ok("image", "inspect", JAVA_IMAGE):
        pytest.skip(f"needs the java image {JAVA_IMAGE}")
    box = Box(tmp_path / "workspaces")
    handle, sandbox = await started(box)
    java_name = _java_sandbox(tmp_path / "java-work")
    try:
        async with BrowserSession.open(image=BROWSER_IMAGE, runner=SubprocessRunner()) as session:
            (python_name,) = box.mine()
            python, java = inspect(python_name), inspect(java_name)
            browser, proxy = inspect(session.container), inspect(session.proxy_container)
            others = (python, browser, proxy)
            for other in others:
                assert not mounts(java) & mounts(other)
                assert not networks(java) & networks(other) - {"none"}  # 'none' is no network
            assert java["Config"]["Labels"]["aica.role"] == python["Config"]["Labels"]["aica.role"]
            for container in (java, python, browser, proxy):
                assert not any("docker.sock" in source for source in mounts(container))
                host = container["HostConfig"]
                assert not host["Privileged"] and host["NetworkMode"] != "host"
                assert host["PidMode"] in ("", "private")
                assert host["IpcMode"] != "host" and not host["IpcMode"].startswith("container:")
            assert java["HostConfig"]["NetworkMode"] == "none"  # no network at all, like python
            assert java["Config"]["Image"] == JAVA_IMAGE  # its own image, never another family's
            # the repository code in the java sandbox cannot reach the browser's proxy
            for network in proxy["NetworkSettings"]["Networks"].values():
                reach = (
                    "import socket,sys; s=socket.socket(); s.settimeout(3); "
                    f"sys.exit(0 if s.connect_ex(('{network['IPAddress']}', 3128)) == 0 else 7)"
                )
                assert _docker_run("exec", java_name, "python3", "-c", reach).returncode == 7
    finally:
        _docker_run("rm", "-f", java_name)
        await finish(box, handle, sandbox)
    assert box.mine() == []
    assert _docker_run("ps", "-aq", "--filter", f"name={java_name}").stdout.split() == []
