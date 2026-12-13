"""The Node execution image (task T2): its container toolchain, per-family image resolution and
identity, release manifest, Dockerfile pin and local build target. Nothing here needs Docker."""

from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path
from typing import Any

import pytest
from scripts import check_execution_image as cei

from ai_code_change_agent import composition
from ai_code_change_agent.composition import require_execution_image
from ai_code_change_agent.core.config import Settings
from ai_code_change_agent.core.errors import ConfigurationError
from ai_code_change_agent.domain.dependencies.node_project import NODE_RUNTIME_VERSION
from ai_code_change_agent.execution.docker import runtime as rt
from ai_code_change_agent.execution.docker.node_toolchain import NODE_CONTAINER
from ai_code_change_agent.execution.docker.python_toolchain import PYTHON_CONTAINER
from ai_code_change_agent.execution.docker.release_manifest import (
    ManifestError,
    NodeReleaseManifest,
    ReleaseManifest,
    load_node_release_manifest,
    load_release_manifest,
)

ROOT = Path(__file__).resolve().parents[3]
DIGEST = "sha256:" + "ef" * 32
IMAGE_ID = "sha256:" + "ab" * 32
REPO = "ghcr.io/example-org/acca-execution-node"
NODE_IMAGE = "ai-code-change-agent/execution-node:0.1.0"
GOOD: dict[str, Any] = {
    "schema_version": 1,
    "profile": "node",
    "repository": REPO,
    "digest": DIGEST,
    "platform": "linux/amd64",
    "image_id": IMAGE_ID,
    "source_commit": "0123456789abcdef0123456789abcdef01234567",
    "build_run": "https://github.com/example-org/acca/actions/runs/123456789",
}


# ----- the container toolchain ----------------------------------------------------------------


def test_node_results_are_not_captured(tmp_path: Path) -> None:
    """Tests stay NOT RUN: a command that needs result capture is blocked, never run."""
    assert NODE_CONTAINER.capture_argv(["npm", "test"]) is None
    assert NODE_CONTAINER.capture_argv(["node", "--check", "a.js"]) is None


def test_sandbox_and_command_env_are_fixed_and_offline(tmp_path: Path) -> None:
    for env in (
        NODE_CONTAINER.sandbox_env(tmp_path, None),
        NODE_CONTAINER.command_env(["npm", "run", "lint"], {}, tmp_path, None),
    ):
        assert env["HOME"] == "/tmp"  # noqa: S108
        assert env["npm_config_cache"] == "/tmp/.npm"  # noqa: S108
        assert env["npm_config_ignore_scripts"] == "true"
        assert env["npm_config_offline"] == "true"
        assert env["npm_config_update_notifier"] == "false"
        assert env["npm_config_audit"] == "false" and env["npm_config_fund"] == "false"
        assert env["NODE_OPTIONS"] == ""
        assert not any(k.startswith(("PYTHON", "PIP", "PYTEST")) for k in env)


def test_a_profile_cannot_override_the_fixed_node_environment(tmp_path: Path) -> None:
    profile = {"npm_config_ignore_scripts": "false", "NODE_OPTIONS": "--require ./x.js", "A": "b"}
    env = NODE_CONTAINER.command_env(["npm", "run", "build"], profile, tmp_path, None)
    assert env["npm_config_ignore_scripts"] == "true" and env["NODE_OPTIONS"] == ""
    assert env["A"] == "b"


def test_node_dependencies_mount_read_only_where_node_resolves_modules() -> None:
    assert NODE_CONTAINER.dependency_args(None) == []
    args = NODE_CONTAINER.dependency_args("/deps/site")
    assert args == ["--mount", "type=bind,src=/deps/site,dst=/workspace/node_modules,readonly"]


def test_python_dependency_args_are_unchanged() -> None:
    args = PYTHON_CONTAINER.dependency_args("/deps/site")
    assert "type=bind,src=/deps/site,dst=/opt/deps,readonly" in args
    assert "PYTHONPATH=/opt/deps" in args
    assert PYTHON_CONTAINER.dependency_args(None) == []


def test_the_sandbox_takes_the_mount_from_the_family_toolchain(tmp_path: Path) -> None:
    from datetime import UTC, datetime
    from uuid import uuid4

    from ai_code_change_agent.application.workspaces.models import WorkspaceHandle
    from ai_code_change_agent.execution.docker.sandbox import SandboxLimits, sandbox_run_argv

    handle = WorkspaceHandle(
        id="ws-1", request_id=uuid4(), attempt_id=uuid4(), repository_id=uuid4(),
        profile_version_id=uuid4(), base_commit_sha="a" * 40, baseline_tree_hash="b" * 64,
        created_at=datetime.now(UTC), dependency_dir="/deps/site",
    )  # fmt: skip
    argv = sandbox_run_argv(
        docker="docker", name="aica-sbx-0123abcd-0123456789ab", image=NODE_IMAGE, work=tmp_path, handle=handle,
        writable=True, limits=SandboxLimits(), uid=1000, gid=1000, toolchain=NODE_CONTAINER,
    )  # fmt: skip
    joined = " ".join(argv)
    assert "dst=/workspace/node_modules,readonly" in joined
    assert "PYTHONPATH" not in joined and "/opt/deps" not in joined
    assert argv[argv.index("--network") + 1] == "none"
    assert "--read-only" in argv and argv[argv.index("--cap-drop") + 1] == "ALL"


# ----- per-family image presence check -------------------------------------------------------


def _inspect(monkeypatch: pytest.MonkeyPatch, labels: Any, rc: int = 0) -> None:
    def fake_run(cmd: list[str], **_kw: Any) -> subprocess.CompletedProcess[bytes]:
        out = json.dumps(labels).encode() + b"\n"
        return subprocess.CompletedProcess(cmd, rc, out, b"Error: No such image: x" if rc else b"")

    monkeypatch.setattr(subprocess, "run", fake_run)


@pytest.mark.parametrize(
    ("labels", "state"),
    [
        ({"ai-code-change-agent.toolchain": "node"}, "present"),
        # the Python image given as the node image: refused, never silently used
        ({"ai-code-change-agent.test-result-protocol": "v4"}, "wrong_toolchain"),
        ({"ai-code-change-agent.toolchain": "python"}, "wrong_toolchain"),
        (None, "wrong_toolchain"),
    ],
)
def test_the_node_image_must_declare_the_node_toolchain(
    monkeypatch: pytest.MonkeyPatch, labels: Any, state: str
) -> None:
    _inspect(monkeypatch, labels)
    assert rt.check_image_present("a:b", toolchain="node") == state


def test_node_check_does_not_need_the_python_result_protocol(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _inspect(monkeypatch, {"ai-code-change-agent.toolchain": "node"})
    assert rt.check_image_present("a:b", toolchain="node") == "present"
    assert rt.check_image_present("a:b") == "outdated"  # python keeps requiring its protocol


def test_a_missing_node_image_is_missing(monkeypatch: pytest.MonkeyPatch) -> None:
    _inspect(monkeypatch, None, rc=1)
    assert rt.check_image_present("a:b", toolchain="node") == "missing"


# ----- settings ------------------------------------------------------------------------------


def _s(**kw: Any) -> Settings:
    return Settings(_env_file=None, workspace_root="/var/acca-test", **kw)


def test_node_image_settings_are_validated_and_empty_is_unset() -> None:
    assert _s().workspace_node_image is None and _s().workspace_node_image_id is None
    s = _s(workspace_node_image=NODE_IMAGE, workspace_node_image_id=IMAGE_ID)
    assert s.workspace_node_image == NODE_IMAGE
    with pytest.raises(ValueError, match="WORKSPACE_NODE_IMAGE"):
        _s(workspace_node_image="img; rm -rf /")
    with pytest.raises(ValueError, match="WORKSPACE_NODE_IMAGE_ID"):
        _s(workspace_node_image_id="sha256:abc")


def test_empty_node_image_env_is_unset(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("WORKSPACE_NODE_IMAGE", "")
    monkeypatch.setenv("WORKSPACE_NODE_IMAGE_ID", "")
    s = Settings(_env_file=None)
    assert s.workspace_node_image is None and s.workspace_node_image_id is None


# ----- release manifest ----------------------------------------------------------------------


def _write(tmp_path: Path, data: Any) -> Path:
    path = tmp_path / "node-image.json"
    path.write_text(json.dumps(data))
    return path


def test_a_node_manifest_names_the_immutable_reference(tmp_path: Path) -> None:
    manifest = load_node_release_manifest(_write(tmp_path, GOOD))
    assert manifest.reference == f"{REPO}@{DIGEST}" and manifest.profile == "node"


def test_a_missing_node_manifest_is_refused(tmp_path: Path) -> None:
    with pytest.raises(ManifestError) as err:
        load_node_release_manifest(tmp_path / "nope.json")
    assert err.value.code == "manifest_missing"


def test_manifests_are_not_interchangeable_between_families(tmp_path: Path) -> None:
    with pytest.raises(ManifestError):
        load_release_manifest(_write(tmp_path, GOOD))  # a node manifest is not a python one
    with pytest.raises(ManifestError):
        load_node_release_manifest(_write(tmp_path, {**GOOD, "profile": "python"}))
    with pytest.raises(ManifestError):
        load_node_release_manifest(_write(tmp_path, {**GOOD, "extra": 1}))


# ----- composition: per-family resolution, identity, no fallback -----------------------------


@pytest.fixture(autouse=True)
def _fresh_manifest_cache() -> None:
    composition._node_release_manifest.cache_clear()
    composition._release_manifest.cache_clear()


def test_the_node_image_resolves_by_its_own_setting_and_pin() -> None:
    assert composition._image(
        _s(workspace_image="py:1", workspace_node_image=NODE_IMAGE), "node"
    ) == (NODE_IMAGE)
    pinned = _s(
        workspace_image="py:1", workspace_node_image=NODE_IMAGE, workspace_node_image_id=IMAGE_ID
    )
    assert composition._image(pinned, "node") == IMAGE_ID
    assert composition._image(pinned, "python") == "py:1"  # python is unchanged


def test_there_is_no_fallback_to_another_image() -> None:
    with pytest.raises(ConfigurationError, match="WORKSPACE_NODE_IMAGE"):
        composition._image(_s(workspace_image="py:1"), "node")  # never the python image


class Probe:
    def __init__(self, check: str = "present", pin: str = "verified", release: str = "verified"):
        self.check_state, self.pin, self.release = check, pin, release
        self.calls: list[str] = []

    def present(self, image: str) -> str:
        self.calls.append(f"present:{image}")
        return self.check_state

    def identity(self, image: str, pin: str | None) -> str:
        self.calls.append(f"identity:{image}:{pin}")
        return self.pin

    def state(self, manifest: Any) -> str:
        self.calls.append(f"release:{manifest.profile}")
        return self.release


def _start(s: Settings, p: Probe) -> None:
    require_execution_image(s, p.present, p.identity, p.state)


def test_worker_start_verifies_the_configured_node_image_too() -> None:
    p = Probe()
    _start(_s(workspace_image="py:1", workspace_node_image=NODE_IMAGE), p)
    assert "present:py:1" in p.calls and f"present:{NODE_IMAGE}" in p.calls
    assert p.calls.count("identity:py:1:None") == 1 and f"identity:{NODE_IMAGE}:None" in p.calls


def test_worker_start_without_a_node_image_checks_python_only() -> None:
    p = Probe()
    _start(_s(workspace_image="py:1"), p)
    assert p.calls == ["identity:py:1:None", "present:py:1"]


@pytest.mark.parametrize(
    ("state", "match"),
    [
        ("missing", "execution-node"),
        ("wrong_toolchain", "not a node execution image"),
        ("docker_unavailable", "Docker is not reachable"),
    ],
)
def test_a_node_image_that_is_missing_or_of_another_family_blocks_start(
    state: str, match: str
) -> None:
    class P(Probe):
        def present(self, image: str) -> str:
            return "present" if image == "py:1" else state

    with pytest.raises(ConfigurationError, match=match):
        _start(_s(workspace_image="py:1", workspace_node_image=NODE_IMAGE), P())


def test_a_node_pin_that_does_not_hold_blocks_start() -> None:
    class P(Probe):
        def identity(self, image: str, pin: str | None) -> str:
            return "mismatch" if image == NODE_IMAGE else "verified"

    with pytest.raises(ConfigurationError, match="does not match the pin"):
        _start(_s(workspace_image="py:1", workspace_node_image=NODE_IMAGE), P())


NODE_MANIFEST = NodeReleaseManifest.model_validate(GOOD)
PY_MANIFEST = ReleaseManifest.model_validate(
    {**GOOD, "profile": "python", "repository": "ghcr.io/example-org/acca-execution-python",
     "digest": "sha256:" + "11" * 32, "image_id": "sha256:" + "22" * 32}
)  # fmt: skip


def _prod(node_image: str | None, **kw: Any) -> Settings:
    s = Settings(
        _env_file=None,
        workspace_root="/var/acca-test",
        workspace_image=PY_MANIFEST.reference,
        workspace_node_image=node_image,
        **kw,
    )
    return s.model_copy(update={"app_env": "production"})


def _manifests(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(composition, "load_release_manifest", lambda: PY_MANIFEST)
    monkeypatch.setattr(composition, "load_node_release_manifest", lambda: NODE_MANIFEST)


def test_production_runs_the_node_manifest_image_id(monkeypatch: pytest.MonkeyPatch) -> None:
    _manifests(monkeypatch)
    s = _prod(NODE_MANIFEST.reference)
    assert composition._image(s, "node") == IMAGE_ID
    p = Probe()
    _start(s, p)
    assert f"present:{IMAGE_ID}" in p.calls and "release:node" in p.calls


@pytest.mark.parametrize("image", [NODE_IMAGE, f"{REPO}:latest", f"{REPO}@sha256:{'0' * 64}"])
def test_production_refuses_any_node_image_but_the_manifest_reference(
    monkeypatch: pytest.MonkeyPatch, image: str
) -> None:
    _manifests(monkeypatch)
    with pytest.raises(ConfigurationError, match="execution_image_not_approved"):
        _start(_prod(image), Probe())


def test_production_without_a_node_manifest_refuses_a_configured_node_image(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(composition, "load_release_manifest", lambda: PY_MANIFEST)

    def gone() -> NodeReleaseManifest:
        raise ManifestError("manifest_missing", "the node manifest is not usable")

    monkeypatch.setattr(composition, "load_node_release_manifest", gone)
    with pytest.raises(ConfigurationError, match="manifest_missing"):
        _start(_prod(f"{REPO}@{DIGEST}"), Probe())


def test_a_node_release_mismatch_blocks_production(monkeypatch: pytest.MonkeyPatch) -> None:
    _manifests(monkeypatch)

    class P(Probe):
        def state(self, manifest: Any) -> str:
            return "mismatch" if manifest.profile == "node" else "verified"

    with pytest.raises(ConfigurationError, match="execution_image_mismatch"):
        _start(_prod(NODE_MANIFEST.reference), P())


async def test_a_node_workspace_never_starts_on_the_python_image() -> None:
    from ai_code_change_agent.application.workspaces.errors import WorkspaceRuntimeError
    from ai_code_change_agent.execution.docker.sandbox import SandboxLimits, SandboxManager
    from tests.unit.execution.fakes import FakeRunner

    manager = SandboxManager(
        image="py:1", limits=SandboxLimits(), runner=FakeRunner(), images={"python": "py:1"}
    )
    with pytest.raises(WorkspaceRuntimeError, match="no_image_for_toolchain"):
        await manager.start(None, Path("."), writable=True, toolchain="node")  # type: ignore[arg-type]


# ----- Dockerfile and build target -----------------------------------------------------------


def _dockerfile() -> str:
    return (ROOT / "docker" / "execution-node" / "Dockerfile").read_text()


def test_the_dockerfile_base_is_pinned_to_the_runtime_version_the_detector_assumes() -> None:
    match = re.search(
        r"^FROM node:(\d+)\.(\d+)\.(\d+)-bookworm-slim@(sha256:[0-9a-f]{64})$", _dockerfile(), re.M
    )
    assert match is not None, "the base must be node:<x.y.z>-bookworm-slim@sha256:<digest>"
    assert tuple(int(g) for g in match.groups()[:3]) == NODE_RUNTIME_VERSION
    assert (
        match.group(4) == "sha256:115c0283a4266dd3efe6c0cd3841738842d8fd66fb8b4fd2eebbaee2ff7d27b8"
    )


def test_the_dockerfile_follows_the_execution_image_conventions() -> None:
    text = _dockerfile()
    assert re.search(r"^ENTRYPOINT \[\]$", text, re.M)  # not the official docker-entrypoint.sh
    assert not re.search(r"^USER ", text, re.M)  # the runtime injects the non-root user
    assert "python3" in text and "--no-install-recommends" in text
    assert re.search(r"^WORKDIR /workspace$", text, re.M)
    assert 'ai-code-change-agent.toolchain="node"' in text
    assert "ai-code-change-agent.test-result-protocol" not in text  # no result capture for node
    for forbidden in ("npm install", "npm i ", "COPY ", "ADD ", "--privileged"):
        assert forbidden not in text


def test_the_node_image_has_a_local_build_target(tmp_path: Path) -> None:
    target = cei.TARGETS["node"]
    assert target.env_key == "WORKSPACE_NODE_IMAGE" and target.context == "docker/execution-node"
    assert cei.resolve_image(target, {}, tmp_path) == NODE_IMAGE
    assert cei.resolve_image(target, {"WORKSPACE_NODE_IMAGE": "a/b:2"}, tmp_path) == "a/b:2"
    assert "image-build-node" in (ROOT / "Makefile").read_text()
