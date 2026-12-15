"""Trusted Maven dependency preparation (ADR-010 for Maven): the poms and nothing else.

Runs in the worker (trusted control plane), never in the coding sandbox. One short-lived container
of the Java execution image runs the image's fixed script `/opt/acca/acca-maven-prefetch` on the
resolver's `--internal` Docker network, whose only way out is the allow-list egress proxy
(repository host only, port 443). It holds no credentials, no workspace and no agent output, and
has a read-only root, all capabilities dropped and a non-root user. What it is given:

- /project: only the reactor's pom.xml files (relative paths kept, written by the worker from data
  it read and checked; no sources, no .mvn, no mvnw) and a generated settings.xml. The settings
  route Maven through the resolver proxy (Maven ignores HTTPS_PROXY and JVM proxy properties) and
  mirror every repository to the one approved one under the id `central`, so a repository a pom
  names is never contacted; the proxy allow-list stays the second line of defence;
- /repo: the new, empty, writable Maven local repository: the result.

The script runs two direct-goal invocations (never lifecycle phases), so a plugin that a pom binds
to a phase (exec, antrun, ...) never runs at preparation; checksums are strict (`-C`). Maven has no
lockfile: the versions are the poms' own and nothing here claims they are hash-locked. lock.json
records the poms' hashes, the repository's tree digest and the honest provenance
(`transport_checksums_only`). After the run the poms are compared byte for byte; the repository is
frozen read-only and moved atomically under a content key (the cache, as for Python and npm). A
tree that fails verification is moved aside and rebuilt once; it is never mounted.
"""

import asyncio
import contextlib
import hashlib
import json
import os
import uuid
from collections.abc import Iterable
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit
from xml.sax.saxutils import escape

from ai_code_change_agent.application.dependencies.maven import (
    MavenDependencyToolchain,
    project_digest,
)
from ai_code_change_agent.application.dependencies.ports import (
    DependencyBundle,
    LockedPackage,
    MavenProjectFiles,
)
from ai_code_change_agent.core.config import Settings
from ai_code_change_agent.domain.dependencies.policy import (
    DependencyFailureCode,
    DependencyPolicyError,
    DependencyRequest,
)
from ai_code_change_agent.execution.docker.dependencies import (
    _CA_BUNDLE,
    _CA_MOUNT,
    DEPENDENCY_NETWORK_ERROR,
    EGRESS_DENIED_DETAIL,
    TLS_CERTIFICATE_ERROR,
    DockerDependencyPreparer,
    _freeze,
    _log,
    _remove,
    corporate_ca_certificates,
)
from ai_code_change_agent.execution.docker.java_toolchain import MAVEN_BUNDLE_REPOSITORY
from ai_code_change_agent.execution.docker.node_dependencies import _tree_digest
from ai_code_change_agent.execution.docker.process import SubprocessRunner
from ai_code_change_agent.execution.docker.resolver_network import (
    ResolverEgress,
    ResolverRoute,
    egress_hosts,
)

_MAX_STAGED = 16
_PROJECT = "/project"
_REPO = "/repo"
_SETTINGS_NAME = ".acca-settings.xml"
_PREFETCH = "/opt/acca/acca-maven-prefetch"
_MAVEN_OPTS = "-Xmx512m"
_MIRROR_ID = "central"  # the local repository records it per artifact: prep and test runs agree
LOCK_SCHEMA = 1
CHECKSUM_POLICY = "strict"  # -C in both invocations
PROVENANCE = "transport_checksums_only"  # Maven has no lockfile: transport checksums, no hash lock

# Maven prints the cause in its error lines; only the token is ever reported. Matched
# case-insensitively against the combined output, the specific cause first.
_MAVEN_MARKERS: tuple[tuple[bytes, str, str], ...] = (
    (b"pkix path building failed", TLS_CERTIFICATE_ERROR, "unknown_issuer"),
    (b"unable to find valid certification path", TLS_CERTIFICATE_ERROR, "unknown_issuer"),
    (b"checksum validation failed", DependencyFailureCode.HASH_MISMATCH, "checksum_mismatch"),
    (b"status code: 403", DEPENDENCY_NETWORK_ERROR, "proxy_denied"),
    (b"tunnel failed", DEPENDENCY_NETWORK_ERROR, "proxy_denied"),
    (b"proxy connect", DEPENDENCY_NETWORK_ERROR, "proxy_denied"),
    (b"unknownhostexception", DEPENDENCY_NETWORK_ERROR, "name_resolution"),
    (b"temporary failure in name resolution", DEPENDENCY_NETWORK_ERROR, "name_resolution"),
    (b"name or service not known", DEPENDENCY_NETWORK_ERROR, "name_resolution"),
    (b"connection refused", DEPENDENCY_NETWORK_ERROR, "connection_refused"),
    (b"connect timed out", DEPENDENCY_NETWORK_ERROR, "timeout"),
    (b"connection reset", DEPENDENCY_NETWORK_ERROR, "connection_reset"),
    (b"release version", DependencyFailureCode.JAVA_UNSUPPORTED, "release_unsupported"),
    (b"invalid target release", DependencyFailureCode.JAVA_UNSUPPORTED, "release_unsupported"),
    (b"invalid source release", DependencyFailureCode.JAVA_UNSUPPORTED, "release_unsupported"),
    (b"is no longer supported", DependencyFailureCode.JAVA_UNSUPPORTED, "release_unsupported"),
    (b"unsupported class file major version", DependencyFailureCode.JAVA_UNSUPPORTED, "jdk_unsupported"),  # noqa: E501
    (b"could not find artifact", DependencyFailureCode.METADATA_UNAVAILABLE, "artifact_not_found"),
    (b"status code: 404", DependencyFailureCode.METADATA_UNAVAILABLE, "artifact_not_found"),
    (b"non-resolvable parent pom", DependencyFailureCode.MANIFEST_INVALID, "parent_pom_unresolvable"),  # noqa: E501
    (b"malformed pom", DependencyFailureCode.MANIFEST_INVALID, "pom_malformed"),
    (b"could not resolve dependencies", DependencyFailureCode.CONFLICT, "resolution_failed"),
)  # fmt: skip


def classify_maven_failure(output: bytes) -> tuple[str, str] | None:
    """(code, safe reason token) for a failed prefetch, or None when nothing is recognised. The
    output itself (which can contain URLs) is never part of the result."""
    lowered = output.lower()
    for marker, code, token in _MAVEN_MARKERS:
        if marker in lowered:
            return str(code), token
    return None


def maven_settings_xml(*, proxy_host: str, proxy_port: int, repository_url: str) -> str:
    """The generated settings.xml: an https proxy (the resolver's) and one mirror of everything
    (id `central`) to the approved repository. Nothing else: no server, no credentials."""
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        "<settings>\n"
        "  <proxies>\n"
        "    <proxy>\n"
        "      <id>acca-resolver</id>\n"
        "      <active>true</active>\n"
        "      <protocol>https</protocol>\n"
        f"      <host>{escape(proxy_host)}</host>\n"
        f"      <port>{int(proxy_port)}</port>\n"
        "    </proxy>\n"
        "  </proxies>\n"
        "  <mirrors>\n"
        "    <mirror>\n"
        f"      <id>{_MIRROR_ID}</id>\n"
        "      <mirrorOf>*</mirrorOf>\n"
        f"      <url>{escape(repository_url)}</url>\n"
        "    </mirror>\n"
        "  </mirrors>\n"
        "</settings>\n"
    )


class _TransportChecksums:
    """Python cross-checks wheels against index metadata; Maven verifies each artifact's checksum
    itself (-C), so there is nothing to cross-check here."""

    def verify(self, packages: Iterable[LockedPackage]) -> tuple[Any, ...]:
        return ()

    def project_status(self, name: str) -> int | None:
        return None


class MavenDependencyPreparer(DockerDependencyPreparer):
    """The Maven counterpart of `DockerDependencyPreparer`: same containers, egress, cache, key,
    quarantine and orphan cleanup; the image's prefetch script instead of pip. `index_url` is the
    repository."""

    def __init__(self, *, repository_url: str, **kw: Any) -> None:
        super().__init__(index_url=repository_url, verifier=_TransportChecksums(), **kw)
        self._staged: dict[tuple[str, ...], MavenProjectFiles] = {}

    def __repr__(self) -> str:
        return f"MavenDependencyPreparer(repository={self._index!r})"

    @staticmethod
    def _classify(output: bytes) -> tuple[str, str] | None:
        return classify_maven_failure(output)

    def stage(self, files: MavenProjectFiles) -> None:
        digest = (project_digest(files),)
        self._staged.pop(digest, None)
        self._staged[digest] = files
        while len(self._staged) > _MAX_STAGED:
            del self._staged[next(iter(self._staged))]

    def _staged_files(self, requests: tuple[DependencyRequest, ...]) -> MavenProjectFiles:
        files = self._staged.get(requests[0].hashes) if len(requests) == 1 else None
        if files is None:  # never a project the worker has not itself read and checked
            raise DependencyPolicyError(
                DependencyFailureCode.PREPARATION_FAILED, detail="project_files_not_staged"
            )
        return files

    async def _build(
        self, key: str, requests: tuple[DependencyRequest, ...], final: Path
    ) -> DependencyBundle:
        files = self._staged_files(requests)
        self._root.mkdir(mode=0o700, parents=True, exist_ok=True)
        await asyncio.to_thread(self.sweep_stale)
        await self.reap_orphans()
        tmp = self._root / f".tmp-{key[:16]}-{uuid.uuid4().hex[:8]}"
        try:
            project = tmp / "project"
            repo = tmp / MAVEN_BUNDLE_REPOSITORY
            await asyncio.to_thread(self._stage_project, project, repo, files)
            await self._prefetch(tmp, project, repo)
            await asyncio.to_thread(self._check_project, project, repo, files)
            repo_sha, repo_bytes = await asyncio.to_thread(
                _tree_digest, repo, max_bytes=self._max_bytes
            )
            digest = project_digest(files)
            meta = {
                "schema": LOCK_SCHEMA,
                "key": key,
                "image": self._image,
                "image_id": self._image_id,
                "repository": self._index,
                "requests": [r.cache_token() for r in requests],
                "poms_sha256": {p: hashlib.sha256(raw).hexdigest() for p, raw in files.poms},
                "project_sha256": digest,
                "repo_sha256": repo_sha,
                "installed_bytes": repo_bytes,
                "checksum_policy": CHECKSUM_POLICY,
                "provenance": PROVENANCE,
            }
            (tmp / "lock.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
            await asyncio.to_thread(
                _remove, project
            )  # the poms and build output are not the bundle
            await asyncio.to_thread(_freeze, tmp)
            try:
                await asyncio.to_thread(tmp.rename, final)
            except OSError:  # another worker finished first: keep theirs
                if not await asyncio.to_thread(final.is_dir):
                    raise
            _log.info("dependency_bundle_prepared", key=key, poms=len(files.poms), bytes=repo_bytes)
            return await asyncio.to_thread(self._verify, final, key, requests)
        finally:
            with contextlib.suppress(OSError):
                if tmp.exists():
                    await asyncio.to_thread(_remove, tmp)

    @staticmethod
    def _stage_project(project: Path, repo: Path, files: MavenProjectFiles) -> None:
        """The reactor poms (nothing else of the repository) and an empty local repository."""
        repo.mkdir(mode=0o700, parents=True)
        for relpath, raw in files.poms:
            target = project / relpath
            target.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
            target.write_bytes(raw)

    @staticmethod
    def _check_project(project: Path, repo: Path, files: MavenProjectFiles) -> None:
        unchanged = all(
            (project / relpath).is_file() and (project / relpath).read_bytes() == raw
            for relpath, raw in files.poms
        )
        if not unchanged or repo.is_symlink() or not repo.is_dir():
            raise DependencyPolicyError(
                DependencyFailureCode.PREPARATION_FAILED, detail="poms_or_tree_changed"
            )

    async def _prefetch(self, tmp: Path, project: Path, repo: Path) -> None:
        ca = await self._extra_ca(tmp)
        try:
            async with self._egress.route() as route:
                (project / _SETTINGS_NAME).write_text(self._settings(route))
                await self._run_prefetch(project, repo, route, ca)
        finally:
            if ca is not None:
                with contextlib.suppress(OSError):
                    ca.unlink()
                    ca.parent.rmdir()

    def _settings(self, route: ResolverRoute) -> str:
        parts = urlsplit(route.proxy_url)
        if not parts.hostname or parts.port is None:
            raise DependencyPolicyError(
                DependencyFailureCode.PREPARATION_FAILED, detail="resolver_route_invalid"
            )
        return maven_settings_xml(
            proxy_host=parts.hostname, proxy_port=parts.port, repository_url=self._index
        )

    async def _extra_ca(self, tmp: Path) -> Path | None:
        """The developer CA (CORPORATE_CA_FILE) alone, as a private 0600 file: the script adds it
        to a copy of the JDK trust store, so verification stays on."""
        if self._corporate_ca is None:
            return None
        pem = await asyncio.to_thread(corporate_ca_certificates, self._corporate_ca)
        ca_dir = tmp / "ca"
        ca_dir.mkdir(mode=0o700)
        bundle = ca_dir / "bundle.pem"
        fd = os.open(bundle, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
        with os.fdopen(fd, "wb") as handle:
            handle.write(pem)
        _log.info("dependency_resolver_corporate_ca", configured=True)  # never the path or data
        return bundle

    async def _run_prefetch(
        self, project: Path, repo: Path, route: ResolverRoute, ca: Path | None
    ) -> None:
        name = f"aica-resolver-{uuid.uuid4().hex[:10]}"
        env = [f"MAVEN_OPTS={_MAVEN_OPTS}"]
        mounts = [
            f"type=bind,src={project},dst={_PROJECT}",
            f"type=bind,src={repo},dst={_REPO}",
        ]
        if ca is not None:
            env.append(f"ACCA_CA_FILE={_CA_BUNDLE}")
            mounts.append(f"type=bind,src={ca.parent},dst={_CA_MOUNT},readonly")
        argv = self._container(
            name,
            network=route.network,
            env=tuple(env),
            mounts=mounts,
            argv=[_PREFETCH, _PROJECT, _REPO, f"{_PROJECT}/{_SETTINGS_NAME}"],
        )
        await self._run(argv, DependencyFailureCode.INSTALL_FAILED, name=name)

    def _verify(
        self,
        final: Path,
        key: str,
        requests: tuple[DependencyRequest, ...] | None = None,
    ) -> DependencyBundle:
        try:
            meta = json.loads((final / "lock.json").read_text())
            repo = final / MAVEN_BUNDLE_REPOSITORY
            if (
                meta.get("key") != key
                or meta.get("schema") != LOCK_SCHEMA
                or (
                    requests is not None
                    and meta.get("requests") != [r.cache_token() for r in requests]
                )
                or not repo.is_dir()
                or repo.is_symlink()
                or meta.get("repo_sha256") != _tree_digest(repo, max_bytes=self._max_bytes)[0]
            ):
                raise DependencyPolicyError(DependencyFailureCode.BUNDLE_CORRUPTED)
            project_sha = str(meta["project_sha256"])
        except (OSError, ValueError, KeyError, TypeError):
            raise DependencyPolicyError(DependencyFailureCode.BUNDLE_CORRUPTED) from None
        return DependencyBundle(key, project_sha, str(final), ())


def build_java_dependency_toolchain(
    settings: Settings, *, image: str, proxy_image: str, root: Path
) -> MavenDependencyToolchain:
    """The Maven dependency path (the prefetch script on the resolver network, repository host
    only). `image` is the Java execution image (what `_image(settings, "java")` gives), the egress
    proxy container runs on `proxy_image` (the Python image) and bundles live under `root`
    (`dependency_root(settings)`): composition.py passes all three, so this module never imports it.
    Registered with the Java adapter once its validation toolchain exists."""
    runner = SubprocessRunner()
    repository = settings.dependency_maven_repository_url
    preparer = MavenDependencyPreparer(
        root=root,
        image=image,
        repository_url=repository,
        runner=runner,
        corporate_ca_file=settings.corporate_ca_file,
        cpus=settings.workspace_cpu_limit,
        egress=ResolverEgress(
            runner=runner,
            image=proxy_image,
            allow_hosts=egress_hosts(repository),
            network=settings.dependency_resolver_network,
            lifetime_seconds=settings.dependency_timeout_seconds + 120,
        ),
        max_bytes=settings.dependency_max_bytes,
        timeout_seconds=settings.dependency_timeout_seconds,
    )
    return MavenDependencyToolchain(repository_url=repository, preparer=preparer)


__all__ = [
    "EGRESS_DENIED_DETAIL",
    "MavenDependencyPreparer",
    "build_java_dependency_toolchain",
    "classify_maven_failure",
    "maven_settings_xml",
]
