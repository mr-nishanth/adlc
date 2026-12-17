"""Trusted npm dependency preparation (ADR-010 for npm): `npm ci --ignore-scripts`, nothing else.

Runs in the worker (trusted control plane), never in the coding sandbox. One short-lived container
of the Node execution image runs the single fixed command
`npm --prefix /project ci --ignore-scripts --no-audit --no-fund` on the resolver's `--internal`
Docker network, whose only way out is the allow-list egress proxy (registry host only, port 443).
It holds no application credentials, no npm token, no workspace and no agent output, and has a
read-only root, all capabilities dropped and a non-root user. Nothing else is ever run:

- no lifecycle script of any package runs (`--ignore-scripts`, also fixed by environment), so a
  package that needs an install step or a native build is simply not built; a later check that
  needs its binary fails with that evidence and is never PASSED;
- never `npm install`: `npm ci` fails when package.json and the lockfile disagree and never writes
  the lockfile; the worker also compares both files byte for byte after the run;
- the lockfile was checked before (domain.dependencies.node_project): approved registry over https,
  integrity on every tarball, no git/file/link/workspace entry; npm verifies every tarball against
  that integrity value.

The result is `project/node_modules`, frozen read-only and moved atomically under a content key
(the cache, as for Python). lock.json records the digest of every entry of the tree, symlinks (the
`.bin` shims) included, and the execution image's immutable id is part of the key. A tree that
fails verification is moved aside and rebuilt once; it is never mounted.
"""

import asyncio
import contextlib
import hashlib
import json
import os
import stat
import uuid
from collections.abc import Iterable
from pathlib import Path
from typing import Any

from adlc.application.dependencies.ports import (
    DependencyBundle,
    LockedPackage,
    NodeProjectFiles,
)
from adlc.domain.dependencies.node_project import validate_node_lock
from adlc.domain.dependencies.policy import (
    DependencyFailureCode,
    DependencyPolicyError,
    DependencyRequest,
)
from adlc.execution.docker.dependencies import (
    DEPENDENCY_NETWORK_ERROR,
    EGRESS_DENIED_DETAIL,
    TLS_CERTIFICATE_ERROR,
    DockerDependencyPreparer,
    _freeze,
    _log,
    _remove,
    _sha256,
    corporate_ca_certificates,
)
from adlc.execution.docker.resolver_network import ResolverRoute

_MAX_ENTRIES = 400_000  # files, directories and links of one installed tree
_MAX_STAGED = 16
# A network drop (reset, timeout, DNS) during `npm ci` is retried in place: the install is
# idempotent (`npm ci` starts from an empty node_modules). A denied or refused route is not.
_CI_ATTEMPTS = 3
_CI_RETRY_DELAY_S = 3.0
_RETRYABLE_NETWORK = frozenset({"connection_reset", "timeout", "name_resolution"})
_CA_MOUNT = "/adlc-ca"
_CA_FILE = f"{_CA_MOUNT}/bundle.pem"
_PROJECT = "/project"

# npm prints a code ("npm error code X") and the cause; only the token is ever reported.
# Matched case-insensitively against the combined output, the specific cause first.
_NPM_MARKERS: tuple[tuple[bytes, str, str], ...] = (
    (b"self_signed_cert_in_chain", TLS_CERTIFICATE_ERROR, "self_signed_in_chain"),
    (b"unable_to_get_issuer_cert", TLS_CERTIFICATE_ERROR, "unknown_issuer"),
    (b"unable_to_verify_leaf_signature", TLS_CERTIFICATE_ERROR, "unknown_issuer"),
    (b"cert_has_expired", TLS_CERTIFICATE_ERROR, "certificate_expired"),
    (b"eintegrity", DependencyFailureCode.HASH_MISMATCH, "integrity_mismatch"),
    (b"npm error code e404", DependencyFailureCode.METADATA_UNAVAILABLE, "registry_not_found"),
    (b"tunneling socket could not be established", DEPENDENCY_NETWORK_ERROR, "proxy_denied"),
    (b"statuscode=403", DEPENDENCY_NETWORK_ERROR, "proxy_denied"),
    (b"enotfound", DEPENDENCY_NETWORK_ERROR, "name_resolution"),
    (b"eai_again", DEPENDENCY_NETWORK_ERROR, "name_resolution"),
    (b"econnrefused", DEPENDENCY_NETWORK_ERROR, "connection_refused"),
    (b"econnreset", DEPENDENCY_NETWORK_ERROR, "connection_reset"),
    (b"etimedout", DEPENDENCY_NETWORK_ERROR, "timeout"),
    (b"enetunreach", DEPENDENCY_NETWORK_ERROR, "network_unreachable"),
    (b"npm error code eacces", DependencyFailureCode.PREPARATION_FAILED, "permission_denied"),
    (b"can only install packages when", DependencyFailureCode.MANIFEST_INVALID, "lock_out_of_sync"),
    (b"eusage", DependencyFailureCode.MANIFEST_INVALID, "lock_out_of_sync"),
    (b"ebadengine", DependencyFailureCode.NODE_UNSUPPORTED, "engines_rejected"),
    (b"eresolve", DependencyFailureCode.CONFLICT, "resolution_impossible"),
)  # fmt: skip


def classify_npm_failure(output: bytes) -> tuple[str, str] | None:
    """(code, safe reason token) for a failed `npm ci`, or None when nothing is recognised. The
    output itself (which can contain URLs) is never part of the result."""
    lowered = output.lower()
    for marker, code, token in _NPM_MARKERS:
        if marker in lowered:
            return str(code), token
    return None


class _IntegrityIsCheckedByNpm:
    """The Python preparer cross-checks wheels against index metadata; for npm the lockfile's
    integrity values are the published hashes and `npm ci` verifies every tarball against them."""

    def verify(self, packages: Iterable[LockedPackage]) -> tuple[Any, ...]:
        return ()

    def project_status(self, name: str) -> int | None:
        return None


def _tree_digest(root: Path, *, max_bytes: int) -> tuple[str, int]:
    """sha256 over (relative path, kind, mode bit, content hash or link target) of every entry of
    the tree and its total file size. A link must stay inside the tree (the `.bin` shims are
    relative links to a package's script); anything but a file, directory or link is refused."""
    digest = hashlib.sha256()
    total = entries = 0
    top = os.path.realpath(root)  # the root itself may sit below a link (ARTIFACT_ROOT=/tmp/...)
    root = Path(top)
    for current, dirs, files in os.walk(root, followlinks=False):
        dirs.sort()
        for name in sorted([*dirs, *files]):
            path = Path(current, name)
            rel = path.relative_to(root).as_posix()
            entries += 1
            if entries > _MAX_ENTRIES:
                raise DependencyPolicyError(DependencyFailureCode.LIMIT_EXCEEDED)
            info = path.lstat()
            if stat.S_ISLNK(info.st_mode):
                target = os.readlink(path)
                inside = os.path.realpath(path)  # follows every link on the way, then must stay in
                if os.path.isabs(target) or not (inside + os.sep).startswith(top + os.sep):
                    raise DependencyPolicyError(DependencyFailureCode.BUNDLE_CORRUPTED)
                digest.update(f"l {rel} {target}\n".encode())
            elif stat.S_ISDIR(info.st_mode):
                digest.update(f"d {rel}\n".encode())
            elif stat.S_ISREG(info.st_mode):
                total += info.st_size
                executable = "x" if info.st_mode & stat.S_IXUSR else "-"
                digest.update(f"f {rel} {executable} {_sha256(path)}\n".encode())
            else:
                raise DependencyPolicyError(DependencyFailureCode.BUNDLE_CORRUPTED)
        if total > max_bytes:
            raise DependencyPolicyError(DependencyFailureCode.LIMIT_EXCEEDED)
    return digest.hexdigest(), total


class NodeDependencyPreparer(DockerDependencyPreparer):
    """The npm counterpart of `DockerDependencyPreparer`: same containers, egress, cache, key,
    quarantine and orphan cleanup; `npm ci --ignore-scripts` instead of pip, a tree digest that
    covers links. `index_url` is the registry."""

    def __init__(self, *, registry_url: str, **kw: Any) -> None:
        super().__init__(index_url=registry_url, verifier=_IntegrityIsCheckedByNpm(), **kw)
        self._staged: dict[tuple[str, ...], NodeProjectFiles] = {}

    def __repr__(self) -> str:
        return f"NodeDependencyPreparer(registry={self._index!r})"

    @staticmethod
    def _classify(output: bytes) -> tuple[str, str] | None:
        return classify_npm_failure(output)

    @staticmethod
    def _hashes(files: NodeProjectFiles) -> tuple[str, str]:
        return (
            hashlib.sha256(files.package_json).hexdigest(),
            hashlib.sha256(files.package_lock).hexdigest(),
        )

    def stage(self, files: NodeProjectFiles) -> None:
        self._staged.pop(self._hashes(files), None)
        self._staged[self._hashes(files)] = files
        while len(self._staged) > _MAX_STAGED:
            del self._staged[next(iter(self._staged))]

    def _staged_files(self, requests: tuple[DependencyRequest, ...]) -> NodeProjectFiles:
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
        lock = validate_node_lock(json.loads(files.package_lock), self._index)  # again, here
        self._root.mkdir(mode=0o700, parents=True, exist_ok=True)
        await asyncio.to_thread(self.sweep_stale)
        await self.reap_orphans()
        tmp = self._root / f".tmp-{key[:16]}-{uuid.uuid4().hex[:8]}"
        try:
            project = tmp / "project"
            project.mkdir(mode=0o700, parents=True)
            (project / "package.json").write_bytes(files.package_json)
            (project / "package-lock.json").write_bytes(files.package_lock)
            await self._ci(tmp, project)
            await asyncio.to_thread(self._check_project, project, files)
            modules_sha, modules_bytes = await asyncio.to_thread(
                _tree_digest, project / "node_modules", max_bytes=self._max_bytes * 4
            )
            package_sha, lock_sha = self._hashes(files)
            packages = [
                LockedPackage(name, version, filename, "", len(integrity), integrity)
                for name, version, filename, integrity in lock.entries
            ]
            meta = {
                "key": key,
                "image": self._image,
                "image_id": self._image_id,
                "registry": self._index,
                "requests": [r.cache_token() for r in requests],
                "package_json_sha256": package_sha,
                "lock_sha256": lock_sha,
                "node_modules_sha256": modules_sha,
                "installed_bytes": modules_bytes,
                "packages": [p.__dict__ for p in packages],
                "install_scripts_not_run": list(lock.install_scripts),
            }
            (tmp / "lock.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
            await asyncio.to_thread(_freeze, tmp)
            try:
                await asyncio.to_thread(tmp.rename, final)
            except OSError:  # another worker finished first: keep theirs
                if not await asyncio.to_thread(final.is_dir):
                    raise
            _log.info(
                "dependency_bundle_prepared",
                key=key,
                packages=len(packages),
                install_scripts_not_run=len(lock.install_scripts),
            )
            return await asyncio.to_thread(self._verify, final, key, requests)
        finally:
            with contextlib.suppress(OSError):
                if tmp.exists():
                    await asyncio.to_thread(_remove, tmp)

    @staticmethod
    def _check_project(project: Path, files: NodeProjectFiles) -> None:
        modules = project / "node_modules"
        unchanged = (project / "package.json").read_bytes() == files.package_json and (
            project / "package-lock.json"
        ).read_bytes() == files.package_lock
        if not unchanged or modules.is_symlink() or not modules.is_dir():
            raise DependencyPolicyError(
                DependencyFailureCode.PREPARATION_FAILED, detail="lockfile_or_tree_changed"
            )

    async def _ci(self, tmp: Path, project: Path) -> None:
        bundle = await self._extra_ca(tmp)
        try:
            for attempt in range(1, _CI_ATTEMPTS + 1):
                try:
                    async with self._egress.route() as route:
                        await self._run_ci(project, route, bundle)
                    return
                except DependencyPolicyError as exc:
                    retryable = (
                        exc.code == DEPENDENCY_NETWORK_ERROR and exc.detail in _RETRYABLE_NETWORK
                    )
                    if not retryable or attempt == _CI_ATTEMPTS:
                        raise
                    _log.warning("npm_ci_retry", attempt=attempt, reason=exc.detail)
                    await asyncio.sleep(_CI_RETRY_DELAY_S * attempt)
        finally:
            if bundle is not None:
                with contextlib.suppress(OSError):
                    bundle.unlink()
                    bundle.parent.rmdir()

    async def _extra_ca(self, tmp: Path) -> Path | None:
        """The developer CA (CORPORATE_CA_FILE) alone, as a private 0600 file: node adds it to its
        own trust store (NODE_EXTRA_CA_CERTS), so verification stays on."""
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

    async def _run_ci(self, project: Path, route: ResolverRoute, bundle: Path | None) -> None:
        name = f"aica-resolver-{uuid.uuid4().hex[:10]}"
        env = [
            f"HTTPS_PROXY={route.proxy_url}", f"HTTP_PROXY={route.proxy_url}", "NO_PROXY=",
            f"npm_config_registry={self._index}", "npm_config_cache=/tmp/.npm",
            "npm_config_ignore_scripts=true", "npm_config_update_notifier=false",
            "npm_config_audit=false", "npm_config_fund=false", "NODE_OPTIONS=",
        ]  # fmt: skip
        mounts = [f"type=bind,src={project},dst={_PROJECT}"]
        if bundle is not None:
            env.append(f"NODE_EXTRA_CA_CERTS={_CA_FILE}")
            mounts.append(f"type=bind,src={bundle.parent},dst={_CA_MOUNT},readonly")
        argv = self._container(
            name,
            network=route.network,
            env=tuple(env),
            mounts=mounts,
            argv=[
                "npm", "--prefix", _PROJECT, "ci", "--ignore-scripts", "--no-audit", "--no-fund",
            ],
            fsize=self._max_bytes * 4,  # a tarball is small; an extracted file can be large
        )  # fmt: skip
        await self._run(argv, DependencyFailureCode.INSTALL_FAILED, name=name)

    def _verify(
        self,
        final: Path,
        key: str,
        requests: tuple[DependencyRequest, ...] | None = None,
    ) -> DependencyBundle:
        try:
            meta = json.loads((final / "lock.json").read_text())
            packages = tuple(LockedPackage(**p) for p in meta["packages"])
            project = final / "project"
            package_sha = _sha256(project / "package.json")
            lock_sha = _sha256(project / "package-lock.json")
            modules = project / "node_modules"
            if (
                meta.get("key") != key
                or meta.get("package_json_sha256") != package_sha
                or meta.get("lock_sha256") != lock_sha
                or (
                    requests is not None
                    and meta.get("requests") != [r.cache_token() for r in requests]
                )
                or not modules.is_dir()
                or modules.is_symlink()
                or meta.get("node_modules_sha256")
                != _tree_digest(modules, max_bytes=self._max_bytes * 4)[0]
            ):
                raise DependencyPolicyError(DependencyFailureCode.BUNDLE_CORRUPTED)
        except (OSError, ValueError, KeyError, TypeError):
            raise DependencyPolicyError(DependencyFailureCode.BUNDLE_CORRUPTED) from None
        return DependencyBundle(key, lock_sha, str(modules), packages)


__all__ = ["EGRESS_DENIED_DETAIL", "NodeDependencyPreparer", "classify_npm_failure"]
