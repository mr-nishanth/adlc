"""The Maven dependency toolchain (Java, one root pom and its reactor).

Discovery reads the repository's pom.xml files purely as data (nothing is executed, no framework is
special-cased). The bundle is the Maven local repository that two fixed direct-goal `mvn` runs fill
from exactly those poms in a trusted container on the resolver network
(execution/docker/maven_dependencies.py): no plugin the poms bind to a phase runs, nothing but the
poms reaches that container, and the sandbox mounts the result read-only. Maven has no lockfile, so
nothing here claims hash-locked versions. The plan cannot add packages: that would change a pom.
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
    MavenProjectFiles,
)
from ai_code_change_agent.core.logging import get_logger
from ai_code_change_agent.domain.dependencies.manifests import (
    ManifestDiscoveryResult,
    _SafeRepoReader,
)
from ai_code_change_agent.domain.dependencies.maven_project import (
    MAX_POMS,
    MAX_TOTAL_POM_BYTES,
    detect_maven_project,
)
from ai_code_change_agent.domain.dependencies.policy import (
    DependencyFailureCode,
    DependencyPolicyError,
    DependencyRequest,
)

_log = get_logger("workflow")

MAVEN_PROJECT_REQUEST = "maven-project"  # the one request: the reactor, named by its pom hashes
_MAX_INPUT_BYTES = 2 * MAX_TOTAL_POM_BYTES + MAX_POMS * 512 + 1024


class MavenPreparer(DependencyPreparer, Protocol):
    def stage(self, files: MavenProjectFiles) -> None:
        """Hold the poms a request of this project is prepared from (content-addressed)."""
        ...


def encode_inputs(files: MavenProjectFiles) -> str:
    document = {path: base64.b64encode(raw).decode("ascii") for path, raw in files.poms}
    packed = zlib.compress(json.dumps(document, sort_keys=True).encode("ascii"), 9)
    return base64.b64encode(packed).decode("ascii")


def decode_inputs(blob: str) -> MavenProjectFiles:
    try:
        inflater = zlib.decompressobj()
        raw = inflater.decompress(base64.b64decode(blob, validate=True), _MAX_INPUT_BYTES)
        if inflater.unconsumed_tail or not inflater.eof:
            raise ValueError("too large")
        document = json.loads(raw)
        if not isinstance(document, dict):
            raise TypeError("not a mapping")
        poms = tuple(
            sorted(
                (str(path), base64.b64decode(data, validate=True))
                for path, data in document.items()
            )
        )
    except (ValueError, TypeError, zlib.error):
        raise DependencyPolicyError(
            DependencyFailureCode.MANIFEST_INVALID, detail="maven_inputs_invalid"
        ) from None
    return MavenProjectFiles(poms)  # every path and size checked again


def project_digest(files: MavenProjectFiles) -> str:
    """One digest of the whole reactor: every (path, content hash), in path order."""
    lines = "".join(f"{path}\0{hashlib.sha256(raw).hexdigest()}\n" for path, raw in files.poms)
    return hashlib.sha256(lines.encode()).hexdigest()


def project_request(files: MavenProjectFiles) -> DependencyRequest:
    return DependencyRequest(MAVEN_PROJECT_REQUEST, hashes=(project_digest(files),))


class MavenDependencyToolchain:
    """`DependencyToolchain` for Maven projects."""

    def __init__(self, *, repository_url: str, preparer: MavenPreparer | None) -> None:
        self.repository_url = repository_url  # the one repository every artifact comes from
        self.preparer = preparer

    async def discover(self, baseline_tree: Path) -> ManifestDiscoveryResult:
        try:
            return await asyncio.to_thread(self._discover, baseline_tree)
        except DependencyPolicyError as exc:
            _log.warning("repository_dependencies_refused", code=exc.code, detail=exc.detail)
            raise

    @staticmethod
    def _discover(root: Path) -> ManifestDiscoveryResult:
        project = detect_maven_project(root)  # a root pom, well-formed reactor poms, no Gradle-only
        reader = _SafeRepoReader(root)
        files = MavenProjectFiles(tuple((p, reader.read_bytes(p)) for p in project.poms))
        return ManifestDiscoveryResult(
            source_kind="pom.xml",
            sources=project.poms,
            maven_inputs=encode_inputs(files),
        )

    def merge(
        self, discovered: ManifestDiscoveryResult, plan_dependencies: Sequence[str]
    ) -> tuple[DependencyRequest, ...]:
        if plan_dependencies:  # a new package changes a pom, which is never modified
            raise DependencyPolicyError(
                DependencyFailureCode.JAVA_UNSUPPORTED, detail="plan_dependencies_unsupported"
            )
        if not discovered.maven_inputs:
            return ()
        files = decode_inputs(discovered.maven_inputs)
        if self.preparer is not None:
            self.preparer.stage(files)
        return (project_request(files),)

    async def bundle(self, requests: tuple[DependencyRequest, ...]) -> DependencyBundle | None:
        if not requests:
            return None
        if self.preparer is None:
            raise DependencyPolicyError(DependencyFailureCode.PREPARATION_UNAVAILABLE)
        return await self.preparer.prepare(requests)
