"""Detection of the one npm project a Node repository must be (read-only, nothing executed).

Everything comes from repository evidence: a root package.json, a committed package-lock.json
(lockfileVersion 2 or 3), no other package manager, no workspaces, no second package.json outside
node_modules, and an engines.node range that allows the execution image's Node. There is no
framework knowledge: a React or an Express project is just an npm project. Every refusal is a
DependencyPolicyError with a fixed code and detail token; none of them is ever "tests not run".
"""

import json
import os
import re
from collections.abc import Mapping
from dataclasses import dataclass
from itertools import pairwise
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit

from ai_code_change_agent.domain.dependencies.manifests import _SafeRepoReader
from ai_code_change_agent.domain.dependencies.policy import (
    DependencyFailureCode,
    DependencyPolicyError,
)

# The Node of the execution image (docker/execution-node/Dockerfile pins the same release).
NODE_RUNTIME_VERSION = (24, 24, 0)
LOCKFILE_VERSIONS = frozenset({2, 3})
# Lockfiles of package managers this platform does not run: never a silent choice.
_FOREIGN_LOCKFILES = ("yarn.lock", "pnpm-lock.yaml", "bun.lock", "bun.lockb", "deno.lock")
_PRUNED_DIRS = frozenset({"node_modules", ".git"})
_MAX_WALK_ENTRIES = 20_000
# Locked packages one bundle may hold: an npm tree is large (the closure, not a few wheels).
NODE_MAX_PACKAGES = 5_000
_INTEGRITY = re.compile(r"sha(?:256|384|512)-[A-Za-z0-9+/]+={0,2}")
_NODE_MODULES = "node_modules/"
_SAFE_NAME = re.compile(r"(?:@[a-z0-9][a-z0-9._~-]{0,213}/)?[a-z0-9][a-z0-9._~-]{0,213}")

Version = tuple[int, int, int]


@dataclass(frozen=True)
class NodeProject:
    lockfile_version: int
    scripts: frozenset[str]  # script names only; which ones run is decided elsewhere
    typescript: bool  # a root tsconfig.json exists


def _refuse(code: DependencyFailureCode, detail: str) -> DependencyPolicyError:
    return DependencyPolicyError(code, detail=detail)


def _json_object(raw: bytes, detail: str) -> dict[str, Any]:
    try:
        data = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, ValueError, RecursionError):
        raise _refuse(DependencyFailureCode.MANIFEST_INVALID, detail) from None
    if not isinstance(data, dict):
        raise _refuse(DependencyFailureCode.MANIFEST_INVALID, detail)
    return data


def _other_package_json(root: Path) -> bool:
    seen = 0
    for current, dirs, files in os.walk(root, followlinks=False):
        dirs[:] = sorted(d for d in dirs if d not in _PRUNED_DIRS)
        seen += len(dirs) + len(files)
        if seen > _MAX_WALK_ENTRIES:
            raise _refuse(DependencyFailureCode.LIMIT_EXCEEDED, "repository_too_large")
        if "package.json" in files and Path(current) != root:
            return True
    return False


def detect_node_project(repo_root: Path) -> NodeProject:
    reader = _SafeRepoReader(repo_root)
    if not reader.exists_regular("package.json"):
        raise _refuse(DependencyFailureCode.MANIFEST_INVALID, "package_json_missing")
    package = _json_object(reader.read_bytes("package.json"), "package_json_invalid")
    if any(reader.exists_regular(name) for name in _FOREIGN_LOCKFILES):
        raise _refuse(DependencyFailureCode.NODE_UNSUPPORTED, "package_manager_unsupported")
    manager = package.get("packageManager")
    if manager is not None and not (
        isinstance(manager, str) and re.fullmatch(r"npm(@.*)?", manager)
    ):
        raise _refuse(DependencyFailureCode.NODE_UNSUPPORTED, "package_manager_unsupported")
    if "workspaces" in package:
        raise _refuse(DependencyFailureCode.NODE_UNSUPPORTED, "workspaces_unsupported")
    if _other_package_json(repo_root):
        raise _refuse(DependencyFailureCode.MANIFEST_CONFLICT, "multiple_package_json")
    _check_engines(package.get("engines"))
    if not reader.exists_regular("package-lock.json"):
        raise _refuse(DependencyFailureCode.MANIFEST_INVALID, "package_lock_missing")
    lock = _json_object(reader.read_bytes("package-lock.json"), "package_lock_invalid")
    version = lock.get("lockfileVersion")
    if not isinstance(version, int) or isinstance(version, bool):
        raise _refuse(DependencyFailureCode.MANIFEST_INVALID, "package_lock_invalid")
    if version not in LOCKFILE_VERSIONS:
        raise _refuse(DependencyFailureCode.NODE_UNSUPPORTED, "lockfile_version_unsupported")
    scripts = package.get("scripts")
    return NodeProject(
        lockfile_version=version,
        scripts=frozenset(k for k in scripts if isinstance(k, str))
        if isinstance(scripts, dict)
        else frozenset(),
        typescript=reader.exists_regular("tsconfig.json"),
    )


CHECK_SCRIPTS = ("typecheck", "lint", "build")  # the only scripts a check ever runs, in order


def install_script_names(lock: Mapping[str, Any]) -> tuple[str, ...]:
    """The packages a lockfile marks `hasInstallScript` (sorted, nested copies by their own name):
    evidence only, their scripts are never run. Anything unreadable gives ()."""
    entries = lock.get("packages")
    if not isinstance(entries, dict):
        return ()
    names = {
        key.rpartition("node_modules/")[2]
        for key, entry in entries.items()
        if isinstance(key, str)
        and "node_modules/" in key
        and isinstance(entry, dict)
        and entry.get("hasInstallScript") is True
    }
    return tuple(sorted(names))


def has_check_script(repo_root: Path) -> bool:
    """Whether the root package.json defines a non-empty `typecheck`, `lint` or `build` script:
    the checks that need the dependency bundle when no test runs (an unreadable package.json:
    no)."""
    reader = _SafeRepoReader(repo_root)
    try:
        if not reader.exists_regular("package.json"):
            return False
        scripts = _json_object(reader.read_bytes("package.json"), "package_json_invalid").get(
            "scripts"
        )
    except DependencyPolicyError:
        return False
    if not isinstance(scripts, dict):
        return False
    return any(
        isinstance(scripts.get(name), str) and bool(scripts[name].strip()) for name in CHECK_SCRIPTS
    )


def _check_engines(engines: object) -> None:
    if not isinstance(engines, dict) or "node" not in engines:
        return
    spec = engines["node"]
    try:
        allowed = isinstance(spec, str) and node_range_allows(spec, NODE_RUNTIME_VERSION)
    except ValueError:
        raise _refuse(DependencyFailureCode.NODE_UNSUPPORTED, "engines_node_invalid") from None
    if not isinstance(spec, str):
        raise _refuse(DependencyFailureCode.NODE_UNSUPPORTED, "engines_node_invalid")
    if not allowed:
        raise _refuse(DependencyFailureCode.NODE_UNSUPPORTED, "engines_node_excludes_runtime")


# --- the npm semver range subset an engines.node value uses (no prerelease or build tags) ---

_PARTIAL = re.compile(r"[v=]*(\d+|[xX*])(?:\.(\d+|[xX*])(?:\.(\d+|[xX*]))?)?")
_COMPARATOR = re.compile(r"(>=|<=|>|<|=|\^|~)?\s*(\S+)")
_Partial = tuple[int | None, int | None, int | None]
_Bound = tuple[Version | None, Version | None]  # [lo, hi); None: unbounded


def _partial(text: str) -> _Partial:
    match = _PARTIAL.fullmatch(text)
    if match is None:
        raise ValueError(text)
    parts: list[int | None] = []
    for group in match.groups():
        if group is None or group in "xX*":
            parts.append(None)
        else:
            parts.append(int(group))
    for earlier, later in pairwise(parts):
        if earlier is None and later is not None:
            raise ValueError(text)
    return parts[0], parts[1], parts[2]


def _lower(p: _Partial) -> Version:
    return (p[0] or 0, p[1] or 0, p[2] or 0)


def _next(p: _Partial) -> Version | None:
    major, minor, patch = p
    if major is None:
        return None
    if minor is None:
        return (major + 1, 0, 0)
    if patch is None:
        return (major, minor + 1, 0)
    return (major, minor, patch + 1)


def _bound(op: str, p: _Partial) -> _Bound | None:
    """The [lo, hi) interval of one comparator; None: it matches nothing."""
    major, minor, patch = p
    if op in ("", "="):
        return (None, None) if major is None else (_lower(p), _next(p))
    if op == ">=":
        return (_lower(p), None)
    if op == ">":
        nxt = _next(p)
        return None if nxt is None else (nxt, None)
    if op == "<":
        return (None, _lower(p))
    if op == "<=":
        return (None, _next(p))
    if major is None:
        return (None, None)
    if op == "~":
        return (_lower(p), (major + 1, 0, 0) if minor is None else (major, minor + 1, 0))
    # caret: the leftmost non-zero part may not change
    if major > 0 or minor is None:
        return (_lower(p), (major + 1, 0, 0))
    if minor > 0 or patch is None:
        return (_lower(p), (0, minor + 1, 0))
    return (_lower(p), (0, 0, patch + 1))


def _set_allows(text: str, version: Version) -> bool:
    text = text.strip()
    if not text:
        return True
    hyphen = re.fullmatch(r"(\S+)\s+-\s+(\S+)", text)
    if hyphen:
        low, high = _partial(hyphen.group(1)), _partial(hyphen.group(2))
        bounds = [(_lower(low), None), (None, _next(high))]
    else:
        text = re.sub(r"(>=|<=|>|<|=|\^|~)\s+", r"\1", text)
        bounds = []
        for token in text.split():
            match = _COMPARATOR.fullmatch(token)
            if match is None:
                raise ValueError(token)
            found = _bound(match.group(1) or "", _partial(match.group(2)))
            if found is None:
                return False
            bounds.append(found)
    return all((lo is None or version >= lo) and (hi is None or version < hi) for lo, hi in bounds)


def node_range_allows(spec: str, version: Version) -> bool:
    """Whether an npm semver range allows a version. Raises ValueError for anything outside the
    supported subset (the caller refuses; it never assumes)."""
    return any(_set_allows(part, version) for part in spec.split("||"))


@dataclass(frozen=True)
class NodeLock:
    """What the lockfile holds (evidence only): nothing here is ever run."""

    packages: int
    install_scripts: tuple[str, ...]  # packages whose lifecycle scripts are NOT run (sorted names)
    dependencies: tuple[str, ...]  # the root project's runtime dependency names
    dev_dependencies: tuple[str, ...]
    # (name, version, tarball file name, integrity) of every locked package, in lock order
    entries: tuple[tuple[str, str, str, str], ...] = ()


def _package_name(key: str) -> str | None:
    """The package name of a lock key: the part after the last `node_modules/`, when it is one."""
    name = key.rpartition(_NODE_MODULES)[2] if _NODE_MODULES in key else ""
    return name if _SAFE_NAME.fullmatch(name) else None


def _names(section: object) -> tuple[str, ...]:
    return (
        tuple(sorted(k for k in section if isinstance(k, str))) if isinstance(section, dict) else ()
    )


def validate_node_lock(
    lock: Mapping[str, Any], registry_url: str, *, max_packages: int = NODE_MAX_PACKAGES
) -> NodeLock:
    """The lock may name only packages `npm ci` fetches from the approved registry over https,
    each with an integrity value. A git, file, link, remote-tarball, workspace or other-host
    entry would dangle or bypass the controlled registry: refused, never skipped. A package that
    has an install script is reported, not refused (the script is never run)."""
    registry = urlsplit(registry_url)
    entries = lock.get("packages")
    if not isinstance(entries, dict) or not isinstance(entries.get(""), dict):
        raise _refuse(DependencyFailureCode.MANIFEST_INVALID, "package_lock_invalid")
    if len(entries) - 1 > max_packages:
        raise _refuse(DependencyFailureCode.LIMIT_EXCEEDED, "lock_too_many_packages")
    scripts: set[str] = set()
    locked: list[tuple[str, str, str, str]] = []
    for key, entry in entries.items():
        if key == "":
            continue
        name = _package_name(key) if isinstance(key, str) else None
        if name is None or not isinstance(entry, dict) or entry.get("link"):
            raise _refuse(DependencyFailureCode.NODE_UNSUPPORTED, "lock_source_unsupported")
        resolved = entry.get("resolved")
        version = entry.get("version")
        version = version if isinstance(version, str) else ""
        if resolved is None and entry.get("inBundle") is True:
            locked.append((name, version, "", ""))  # inside its parent's tarball: nothing fetched
            continue
        if not isinstance(resolved, str):
            raise _refuse(DependencyFailureCode.NODE_UNSUPPORTED, "lock_source_unsupported")
        try:
            url = urlsplit(resolved)
            port = url.port
        except ValueError:
            raise _refuse(
                DependencyFailureCode.NODE_UNSUPPORTED, "lock_source_unsupported"
            ) from None
        if (
            url.scheme != "https"
            or url.username is not None
            or url.password is not None
            or port not in (None, 443)
            or (url.hostname or "").lower() != (registry.hostname or "")
        ):
            raise _refuse(DependencyFailureCode.NODE_UNSUPPORTED, "lock_source_unsupported")
        integrity = entry.get("integrity")
        if not isinstance(integrity, str) or not _INTEGRITY.fullmatch(integrity):
            raise _refuse(DependencyFailureCode.NODE_UNSUPPORTED, "lock_integrity_missing")
        locked.append((name, version, url.path.rpartition("/")[2], integrity))
        if entry.get("hasInstallScript") is True:
            scripts.add(name)
    root = entries[""]
    return NodeLock(
        packages=len(entries) - 1,
        install_scripts=tuple(sorted(scripts)),
        dependencies=_names(root.get("dependencies")),
        dev_dependencies=_names(root.get("devDependencies")),
        entries=tuple(locked),
    )
