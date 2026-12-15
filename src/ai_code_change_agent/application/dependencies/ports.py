"""Port for trusted dependency preparation (ADR-010). The coding sandbox never fetches packages."""

import re
from dataclasses import dataclass
from typing import Protocol

from ai_code_change_agent.domain.dependencies.maven_project import MAX_POMS, MAX_TOTAL_POM_BYTES
from ai_code_change_agent.domain.dependencies.policy import (
    DependencyFailureCode,
    DependencyPolicyError,
    DependencyRequest,
)


@dataclass(frozen=True)
class LockedPackage:
    name: str
    version: str
    filename: str
    sha256: str  # the wheel's (Python); npm packages carry `integrity` instead
    size: int
    integrity: str = ""  # npm: the lockfile's SRI value, which npm verifies the tarball against


@dataclass(frozen=True)
class DependencyBundle:
    """An immutable, verified bundle: hash-locked wheels installed (offline) into `site_dir`,
    which sandboxes and validation containers mount read-only."""

    key: str
    lock_sha256: str
    site_dir: str
    packages: tuple[LockedPackage, ...]


@dataclass(frozen=True)
class NodeProjectFiles:
    """The two files `npm ci` runs from. The lockfile is a verified input: never modified."""

    package_json: bytes
    package_lock: bytes


_POM_PATH = re.compile(r"(?:[A-Za-z0-9_+@-][A-Za-z0-9._+@-]*/)*pom\.xml")
_MAX_POM_PATH = 300


@dataclass(frozen=True)
class MavenProjectFiles:
    """The reactor poms `mvn` is prepared from, as data: (relative path, bytes), sorted. Nothing
    else of the repository is ever part of it. The worker writes these files, so every path is
    checked here (relative, no `..`, no hidden directory, always a `pom.xml`)."""

    poms: tuple[tuple[str, bytes], ...]

    def __post_init__(self) -> None:
        paths = [path for path, _ in self.poms]
        valid = (
            0 < len(paths) <= MAX_POMS
            and "pom.xml" in paths
            and paths == sorted(set(paths))
            and all(len(p) <= _MAX_POM_PATH and _POM_PATH.fullmatch(p) for p in paths)
            and not any(seg in {".", ".."} for p in paths for seg in p.split("/"))
        )
        if not valid:
            raise DependencyPolicyError(
                DependencyFailureCode.MANIFEST_INVALID, detail="pom_path_invalid"
            )
        if sum(len(raw) for _, raw in self.poms) > MAX_TOTAL_POM_BYTES:
            raise DependencyPolicyError(
                DependencyFailureCode.LIMIT_EXCEEDED, detail="pom_too_large"
            )


class DependencyPreparer(Protocol):
    async def prepare(self, requests: tuple[DependencyRequest, ...]) -> DependencyBundle | None:
        """None when nothing was requested. Raises an error carrying a `dependency_*` code."""
        ...
