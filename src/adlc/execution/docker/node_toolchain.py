"""The Node container toolchain: the environment of the Node execution image (npm only).

Like the Python one it supplies only environment, the dependency mount and (for a test command) the
launcher argv; hardening, mounts of the workspace, limits and lifecycle stay fixed in code. Tests
are not captured for Node: capture_argv is None, so a command that needs result capture is BLOCKED
(test_result_unsupported_runner) and test evidence stays NOT RUN."""

from collections.abc import Mapping, Sequence
from pathlib import Path

# Where the read-only dependency tree is mounted: Node resolves bare imports by walking up from the
# importing file, so /workspace/node_modules is the one place CommonJS, ESM and the .bin shims all
# find it (ESM ignores NODE_PATH). T3 proves this against a real mount.
NODE_MODULES_MOUNT = "/workspace/node_modules"

# Fixed by the platform, never by a repository or a model: applied after the profile env. Caches
# go to the container's tmpfs; npm cannot reach a network, fetch, audit or run lifecycle scripts.
_FIXED_ENV = {
    "HOME": "/tmp",  # noqa: S108 - a path inside the container
    "npm_config_cache": "/tmp/.npm",  # noqa: S108
    "npm_config_offline": "true",
    "npm_config_ignore_scripts": "true",
    "npm_config_update_notifier": "false",
    "npm_config_audit": "false",
    "npm_config_fund": "false",
    "NODE_OPTIONS": "",  # a repository cannot preload code into every node process
}


class NodeContainerToolchain:
    """`ContainerToolchain` of the Node execution image."""

    def sandbox_env(self, work: Path, dependency_dir: str | None) -> dict[str, str]:
        return dict(_FIXED_ENV)

    def command_env(
        self,
        argv: Sequence[str],
        env: Mapping[str, str],
        work: Path,
        dependency_dir: str | None,
    ) -> dict[str, str]:
        return {**env, **_FIXED_ENV}

    def capture_argv(self, argv: Sequence[str]) -> list[str] | None:
        return None

    def dependency_args(self, dependency_dir: str | None) -> list[str]:
        """Docker arguments for a verified bundle (empty when there is none): its `node_modules`
        tree, read-only. No PATH or NODE_PATH change; `npm run` puts node_modules/.bin on PATH."""
        if dependency_dir is None:
            return []
        return ["--mount", f"type=bind,src={dependency_dir},dst={NODE_MODULES_MOUNT},readonly"]


NODE_CONTAINER = NodeContainerToolchain()
