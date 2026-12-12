"""The npm dependency toolchain (JavaScript and TypeScript, one root project, npm only).

Discovery reads the repository's package.json and package-lock.json purely as data (nothing is
executed, no framework is special-cased) and checks the lockfile against the approved registry. The
bundle is the tree `npm ci --ignore-scripts` produces from exactly those two files in a trusted
container on the resolver network (execution/docker/node_dependencies.py): no lifecycle script runs,
the lockfile is never modified, and the sandbox mounts the result read-only. The plan cannot add
packages: that would change the lockfile.
"""

import asyncio
import base64
import hashlib
import json
import zlib
from collections.abc import Sequence
from pathlib import Path
from typing import Protocol

from ai_code_change_agent.application.dependencies.ports import (
    DependencyBundle,
    DependencyPreparer,
    NodeProjectFiles,
)
from ai_code_change_agent.core.logging import get_logger
from ai_code_change_agent.domain.dependencies.manifests import (
    CategorizedDependencies,
    ManifestDiscoveryResult,
    _SafeRepoReader,
)
from ai_code_change_agent.domain.dependencies.node_project import (
    NODE_MAX_PACKAGES,
    NodeLock,
    detect_node_project,
    validate_node_lock,
)
from ai_code_change_agent.domain.dependencies.paths import MAX_MANIFEST_BYTES
from ai_code_change_agent.domain.dependencies.policy import (
    DependencyFailureCode,
    DependencyPolicyError,
    DependencyRequest,
)

_log = get_logger("workflow")

NODE_PROJECT_REQUEST = "npm-project"  # the one request: the project, named by its file hashes
_MAX_PROVISIONED = 100  # top-level names shown to the agent
_MAX_INPUT_BYTES = 2 * MAX_MANIFEST_BYTES + 1024
INSTALL_SCRIPTS_WARNING = "install_scripts_not_run"


class NodePreparer(DependencyPreparer, Protocol):
    def stage(self, files: NodeProjectFiles) -> None:
        """Hold the files a request of this project is prepared from (content-addressed)."""
        ...


def encode_inputs(files: NodeProjectFiles) -> str:
    document = {
        "package.json": base64.b64encode(files.package_json).decode("ascii"),
        "package-lock.json": base64.b64encode(files.package_lock).decode("ascii"),
    }
    packed = zlib.compress(json.dumps(document, sort_keys=True).encode("ascii"), 9)
    return base64.b64encode(packed).decode("ascii")


def decode_inputs(blob: str) -> NodeProjectFiles:
    try:
        inflater = zlib.decompressobj()
        raw = inflater.decompress(base64.b64decode(blob, validate=True), 3 * _MAX_INPUT_BYTES)
        if inflater.unconsumed_tail or not inflater.eof:
            raise ValueError("too large")
        document = json.loads(raw)
        return NodeProjectFiles(
            base64.b64decode(document["package.json"], validate=True),
            base64.b64decode(document["package-lock.json"], validate=True),
        )
    except (ValueError, KeyError, TypeError, zlib.error):
        raise DependencyPolicyError(
            DependencyFailureCode.MANIFEST_INVALID, detail="node_inputs_invalid"
        ) from None


def project_request(files: NodeProjectFiles) -> DependencyRequest:
    return DependencyRequest(
        NODE_PROJECT_REQUEST,
        hashes=(
            hashlib.sha256(files.package_json).hexdigest(),
            hashlib.sha256(files.package_lock).hexdigest(),
        ),
    )


def _names(names: Sequence[str]) -> tuple[DependencyRequest, ...]:
    return tuple(DependencyRequest(n) for n in names)


class NodeDependencyToolchain:
    """`DependencyToolchain` for npm projects."""

    def __init__(
        self,
        *,
        registry_url: str,
        preparer: NodePreparer | None,
        max_packages: int = NODE_MAX_PACKAGES,
    ) -> None:
        self.registry_url = registry_url  # the only registry a lockfile may name
        self.preparer = preparer
        self.max_packages = max_packages

    async def discover(self, baseline_tree: Path) -> ManifestDiscoveryResult:
        try:
            return await asyncio.to_thread(self._discover, baseline_tree)
        except DependencyPolicyError as exc:
            _log.warning("repository_dependencies_refused", code=exc.code, detail=exc.detail)
            raise

    def _discover(self, root: Path) -> ManifestDiscoveryResult:
        detect_node_project(root)  # one root npm project, lockfile v2/v3, no other manager
        reader = _SafeRepoReader(root)
        files = NodeProjectFiles(
            reader.read_bytes("package.json"), reader.read_bytes("package-lock.json")
        )
        lock = validate_node_lock(
            json.loads(files.package_lock), self.registry_url, max_packages=self.max_packages
        )
        scripts = self._report_install_scripts(lock)
        return ManifestDiscoveryResult(
            source_kind="package-lock.json",
            sources=("package.json", "package-lock.json"),
            categories=CategorizedDependencies(
                runtime=_names(lock.dependencies), test_dev=_names(lock.dev_dependencies)
            ),
            provisioned=_names((*lock.dependencies, *lock.dev_dependencies)[:_MAX_PROVISIONED]),
            warnings=(INSTALL_SCRIPTS_WARNING,) if scripts else (),
            node_inputs=encode_inputs(files),
        )

    @staticmethod
    def _report_install_scripts(lock: NodeLock) -> bool:
        if lock.install_scripts:  # evidence: these scripts exist and are NOT run (--ignore-scripts)
            _log.info(
                "node_install_scripts_not_run",
                count=len(lock.install_scripts),
                packages=list(lock.install_scripts[:20]),
            )
        return bool(lock.install_scripts)

    def merge(
        self, discovered: ManifestDiscoveryResult, plan_dependencies: Sequence[str]
    ) -> tuple[DependencyRequest, ...]:
        if plan_dependencies:  # a new package changes the lockfile, which is never modified
            raise DependencyPolicyError(
                DependencyFailureCode.NODE_UNSUPPORTED, detail="plan_dependencies_unsupported"
            )
        if not discovered.node_inputs:
            return ()
        files = decode_inputs(discovered.node_inputs)
        if self.preparer is not None:
            self.preparer.stage(files)
        return (project_request(files),)

    async def bundle(self, requests: tuple[DependencyRequest, ...]) -> DependencyBundle | None:
        if not requests:
            return None
        if self.preparer is None:
            raise DependencyPolicyError(DependencyFailureCode.PREPARATION_UNAVAILABLE)
        return await self.preparer.prepare(requests)
