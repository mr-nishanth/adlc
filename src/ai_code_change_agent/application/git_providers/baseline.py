"""Baseline reader port: one exact commit of an authorised repository, fully verified.

A reader receives only the attempt's stored target identity (never a Story or model value),
resolves the stored default branch to one commit SHA exactly once (`pin`) and afterwards
reads only that commit (`read`). It returns every regular file of the commit (content) plus
the entries the agent can never read or edit (metadata only, see `opaque_reason`), or raises
`BaselineError`: a partial snapshot is never returned.
"""

import hashlib
from collections.abc import Iterable
from dataclasses import dataclass
from typing import Protocol

from ai_code_change_agent.application.workspaces.models import BaselineFile
from ai_code_change_agent.application.workspaces.paths import tree_hash

# Fixed snapshot limits (owner decision D2.6). Exceeding the file or total limit fails the
# snapshot; a single blob over MAX_SNAPSHOT_FILE_BYTES is kept as an opaque entry instead.
MAX_SNAPSHOT_FILES = 5_000
MAX_SNAPSHOT_FILE_BYTES = 1024 * 1024
MAX_SNAPSHOT_TOTAL_BYTES = 50 * 1024 * 1024

REGULAR_MODES = {"100644": False, "100755": True}  # git mode -> executable
OPAQUE_SYMLINK, OPAQUE_SUBMODULE, OPAQUE_OVERSIZE = "symlink", "submodule", "oversize"
OPAQUE_PATH_TOUCHED = "opaque_path_touched"  # a change reaches an entry the platform never read


def opaque_reason(kind: str, mode: str, size: int) -> str | None:
    """THE one rule for an entry the platform never reads: a symlink, a submodule (gitlink) or a
    regular blob over the size limit. The baseline reader and the publisher both use it, so they
    cannot disagree. Such an entry is neither materialised nor hashed by content; the git tree
    SHA still covers it, and delivery carries it over untouched. None: a regular, readable file."""
    if kind == "commit" or mode == "160000":
        return OPAQUE_SUBMODULE
    if mode == "120000":
        return OPAQUE_SYMLINK
    if mode in REGULAR_MODES and size > MAX_SNAPSHOT_FILE_BYTES:
        return OPAQUE_OVERSIZE
    return None


def opaque_conflict(path: str, opaque_paths: Iterable[str]) -> str | None:
    """The opaque path a change to `path` would touch: the path itself, a parent of it (a file
    below a symlink or submodule) or a child of it (a file replacing a directory of opaque
    entries); None when the change is clear of every opaque entry."""
    for opaque in opaque_paths:
        if path == opaque or path.startswith(f"{opaque}/") or opaque.startswith(f"{path}/"):
            return opaque
    return None


@dataclass(frozen=True)
class ProviderRepository:
    """The authorised identity of a repository: the target stored on the attempt."""

    git_provider: str
    provider_repository_id: str
    owner: str
    name: str
    default_branch: str


@dataclass(frozen=True)
class OpaqueEntry:
    """A tree entry kept as metadata only: path, git mode, git object SHA and why (no content)."""

    path: str
    mode: str
    sha: str
    reason: str


@dataclass(frozen=True)
class VerifiedBaseline:
    """Every regular file of one commit, verified against the provider's Git object hashes, plus
    its opaque entries. The platform `tree_hash` covers the files only."""

    commit_sha: str
    files: tuple[BaselineFile, ...]  # sorted by path, unique paths
    opaque: tuple[OpaqueEntry, ...] = ()  # sorted by path; never in the workspace

    @property
    def tree_hash(self) -> str:
        """The platform tree hash (same contract as TreeManifest.tree_hash)."""
        return tree_hash(
            (f.path, f.executable, hashlib.sha256(f.content).hexdigest()) for f in self.files
        )

    @property
    def total_bytes(self) -> int:
        return sum(len(f.content) for f in self.files)


class RepositoryBaselineReader(Protocol):
    async def pin(self, repository: ProviderRepository) -> str:
        """Resolve the stored default branch to one commit SHA (called once per attempt)."""
        ...

    async def read(self, repository: ProviderRepository, commit_sha: str) -> VerifiedBaseline:
        """Read and verify exactly this commit."""
        ...


class BaselineReaders:
    """Maps the target's git_provider key to its reader. No fallback to another provider."""

    def __init__(self, readers: dict[str, RepositoryBaselineReader] | None = None) -> None:
        self._readers = dict(readers or {})

    def register(self, key: str, reader: RepositoryBaselineReader) -> None:
        self._readers[key] = reader

    def get(self, key: str) -> RepositoryBaselineReader | None:
        return self._readers.get(key)

    @property
    def keys(self) -> tuple[str, ...]:
        return tuple(sorted(self._readers))
