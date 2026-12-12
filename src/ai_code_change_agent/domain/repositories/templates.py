"""The standard Python repository profile and the built-in default profile built from it.

Every live-resolved repository runs with the built-in default profile; nothing is configured per
repository."""

import hashlib
import json
import uuid
from typing import Any

from ai_code_change_agent.domain.repositories.profile import RepositoryProfile

# The platform's standard test command per toolchain (must be allowed by CommandPolicy).
# None: the toolchain's tests are not run (Node: no test launcher yet), so its profile has no test
# command and no test_run capability.
DEFAULT_TEST_COMMANDS: dict[str, tuple[str, ...] | None] = {
    "python": ("python", "-m", "pytest", "-q"),
    "node": None,
}
# The repository languages (as the Git host names them) each toolchain family builds and validates.
DEFAULT_LANGUAGES: dict[str, tuple[str, ...]] = {
    "python": ("Python",),
    "node": ("JavaScript", "TypeScript"),
}


def untestable(toolchains: tuple[str, ...]) -> bool:
    """The one toolchain the profile names has no test runner (Node): "Add tests" is delivered
    with its tests NOT RUN, and nothing there is a missing profile command."""
    return len(toolchains) == 1 and DEFAULT_TEST_COMMANDS.get(toolchains[0], "") is None


def standard_profile(
    repository_key: str,
    toolchain: str = "python",
    test_argv: tuple[str, ...] | None = None,
    *,
    max_files_changed: int = 50,
    test_timeout_seconds: int = 300,
) -> dict[str, Any]:
    if toolchain not in DEFAULT_TEST_COMMANDS:
        msg = f"no standard profile for toolchain '{toolchain}'"
        raise ValueError(msg)
    test_command = test_argv or DEFAULT_TEST_COMMANDS[toolchain]
    commands = (
        []
        if test_command is None
        else [
            {
                "id": "test",
                "kind": "test",
                "toolchain": toolchain,
                "argv": list(test_command),
                "cwd": ".",
                "env": {},
                "network": "none",
                "timeout_seconds": test_timeout_seconds,
            }
        ]
    )
    return {
        "schema_version": 1,
        "repository_key": repository_key,
        "languages": list(DEFAULT_LANGUAGES[toolchain]),
        "frameworks": [],
        "toolchains": [toolchain],
        "capabilities": [] if test_command is None else ["test_run"],
        "command_policy": "default-v1",
        "execution_tier": "small",
        "validation_policy": "standard",
        "indexing": {"include": [], "exclude": [], "max_file_bytes": 1048576},
        "limits": {
            "max_files_changed": max_files_changed,
            "max_diff_bytes": 1048576,
            "max_runtime_seconds": 3600,
        },
        "commands": commands,
    }


# The built-in default profiles every live-resolved repository runs with: the standard Python
# profile, or the standard Node profile for a JavaScript or TypeScript repository. A version id is
# derived from its content, so the id an attempt stores always names exactly this document; a
# changed default gets a new id (and an attempt that stored the old one fails closed with
# profile_version_unknown_rerun_the_story, never silently switches).
BUILTIN_PROFILE_KEY = "default-python"
BUILTIN_PROFILE_LANGUAGE = DEFAULT_LANGUAGES["python"][0]  # the primary language it supports
BUILTIN_PROFILE_VERSION = 1
_BUILTIN_NAMESPACE = uuid.UUID("0b6f2a4d-3c1e-5f7a-8d9b-2e4c6a8f1b3d")


def builtin_profile_document() -> dict[str, Any]:
    return standard_profile(BUILTIN_PROFILE_KEY, "python")


BUILTIN_PROFILE_SHA256 = hashlib.sha256(
    json.dumps(builtin_profile_document(), sort_keys=True, separators=(",", ":")).encode()
).hexdigest()
BUILTIN_PROFILE_VERSION_ID = uuid.uuid5(_BUILTIN_NAMESPACE, f"profile:{BUILTIN_PROFILE_SHA256}")

NODE_PROFILE_KEY = "default-node"
NODE_LANGUAGES = frozenset(language.lower() for language in DEFAULT_LANGUAGES["node"])


def node_profile_document() -> dict[str, Any]:
    return standard_profile(NODE_PROFILE_KEY, "node")


NODE_PROFILE_SHA256 = hashlib.sha256(
    json.dumps(node_profile_document(), sort_keys=True, separators=(",", ":")).encode()
).hexdigest()
NODE_PROFILE_VERSION_ID = uuid.uuid5(_BUILTIN_NAMESPACE, f"profile:{NODE_PROFILE_SHA256}")


def builtin_profile() -> RepositoryProfile:
    return RepositoryProfile.model_validate(builtin_profile_document())


def node_profile() -> RepositoryProfile:
    return RepositoryProfile.model_validate(node_profile_document())


def profile_version_id_for_language(language: str | None) -> uuid.UUID:
    """The built-in profile for a repository's primary language: Node for JavaScript and
    TypeScript, the Python profile for everything else (a repository reporting no language
    included)."""
    if language is not None and language.strip().lower() in NODE_LANGUAGES:
        return NODE_PROFILE_VERSION_ID
    return BUILTIN_PROFILE_VERSION_ID
