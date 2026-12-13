"""The built-in Node profile and the profile chosen by a repository's primary language."""

import pytest

from ai_code_change_agent.application.errors import WorkflowPreconditionError
from ai_code_change_agent.application.repositories.profile_reader import ProfileReader
from ai_code_change_agent.domain.repositories.command_policy import CommandPolicy
from ai_code_change_agent.domain.repositories.profile import RepositoryProfile
from ai_code_change_agent.domain.repositories.templates import (
    BUILTIN_PROFILE_VERSION_ID,
    NODE_PROFILE_VERSION_ID,
    builtin_profile,
    node_profile,
    profile_version_id_for_language,
    standard_profile,
)


def test_the_node_profile_is_valid_and_names_the_node_toolchain() -> None:
    profile = node_profile()
    assert profile.toolchains == ("node",)
    assert profile.languages == ("JavaScript", "TypeScript")
    assert profile.repository_key == "default-node"


def test_the_node_profile_has_no_test_command_tests_are_not_run() -> None:
    profile = RepositoryProfile.model_validate(standard_profile("svc", "node"))
    assert [c for c in profile.commands if c.kind.value == "test"] == []
    assert "test_run" not in profile.capabilities


def test_every_node_profile_command_passes_the_platform_command_policy() -> None:
    policy = CommandPolicy()
    for i, cmd in enumerate(node_profile().commands):
        assert policy.check(
            field_path=f"commands.{i}", family=cmd.toolchain, kind=cmd.kind, argv=cmd.argv,
            cwd=cmd.cwd, timeout_seconds=cmd.timeout_seconds, env=cmd.env,
            network_requested=cmd.network == "package_registry",
        ) == []  # fmt: skip


def test_the_two_builtin_profiles_have_distinct_ids() -> None:
    assert NODE_PROFILE_VERSION_ID != BUILTIN_PROFILE_VERSION_ID
    assert builtin_profile().toolchains == ("python",)


@pytest.mark.parametrize("language", ["JavaScript", "TypeScript", "javascript", "TYPESCRIPT"])
def test_javascript_and_typescript_select_the_node_profile(language: str) -> None:
    assert profile_version_id_for_language(language) == NODE_PROFILE_VERSION_ID


@pytest.mark.parametrize("language", ["Python", "python", None, "", "Go"])
def test_every_other_language_selects_the_python_profile(language: str | None) -> None:
    assert profile_version_id_for_language(language) == BUILTIN_PROFILE_VERSION_ID


async def test_the_profile_reader_returns_each_builtin_by_its_id() -> None:
    reader = ProfileReader()
    assert (await reader.get(BUILTIN_PROFILE_VERSION_ID)).toolchains == ("python",)
    assert (await reader.get(NODE_PROFILE_VERSION_ID)).toolchains == ("node",)


async def test_an_unknown_profile_id_still_fails_closed() -> None:
    import uuid

    with pytest.raises(WorkflowPreconditionError, match="profile_version_unknown"):
        await ProfileReader().get(uuid.uuid4())


async def _resolve(language: str | None, families: tuple[str, ...]) -> tuple[str | None, object]:
    from ai_code_change_agent.application.repositories.live_resolver import LiveRepositoryResolver
    from ai_code_change_agent.domain.repositories.selection import parse_reference
    from ai_code_change_agent.execution_adapters import accepted_languages
    from tests.support.live_repos import ScriptedAccess, repo_state

    resolver = LiveRepositoryResolver(
        ScriptedAccess(repo_state("acme", "web", language=language)),
        languages=accepted_languages(families),
    )
    result = await resolver.authorise(parse_reference("acme/web"))
    return result.code, result.profile_version_id


@pytest.mark.parametrize("language", ["JavaScript", "TypeScript"])
async def test_a_node_repository_is_accepted_with_the_node_profile(language: str) -> None:
    code, profile_id = await _resolve(language, ("python", "node"))
    assert (code, profile_id) == (None, NODE_PROFILE_VERSION_ID)


async def test_a_python_or_unlabelled_repository_keeps_the_python_profile() -> None:
    for language in ("Python", None):
        assert await _resolve(language, ("python", "node")) == (None, BUILTIN_PROFILE_VERSION_ID)


async def test_javascript_is_still_refused_without_a_node_adapter() -> None:
    code, profile_id = await _resolve("JavaScript", ("python",))
    assert code == "repository_profile_unsupported" and profile_id is None
