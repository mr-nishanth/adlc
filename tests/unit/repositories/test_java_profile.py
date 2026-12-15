"""The built-in Java profile, the profile chosen by language, and that Python/Node stay unchanged."""

import uuid

import pytest

from ai_code_change_agent.application.repositories.profile_reader import ProfileReader
from ai_code_change_agent.domain.repositories.command_policy import CommandKind, CommandPolicy
from ai_code_change_agent.domain.repositories.profile import RepositoryProfile
from ai_code_change_agent.domain.repositories.templates import (
    BUILTIN_PROFILE_VERSION_ID,
    DEFAULT_LANGUAGES,
    DEFAULT_TEST_COMMANDS,
    JAVA_PROFILE_KEY,
    JAVA_PROFILE_VERSION_ID,
    NODE_PROFILE_VERSION_ID,
    java_profile,
    java_profile_document,
    node_profile_document,
    profile_version_id_for_language,
    standard_profile,
    untestable,
)

# The ids of the Python and Node documents when Java was added: the extra Java build command must
# not change either document, so neither id may ever move because of Java.
PINNED_PYTHON_PROFILE_VERSION_ID = uuid.UUID("71a5c278-85df-5cf8-a7f0-ca23241312bb")
PINNED_NODE_PROFILE_VERSION_ID = uuid.UUID("4045187c-a303-5d9e-b161-153247479c79")


def test_the_python_and_node_profile_ids_are_unchanged() -> None:
    assert BUILTIN_PROFILE_VERSION_ID == PINNED_PYTHON_PROFILE_VERSION_ID
    assert NODE_PROFILE_VERSION_ID == PINNED_NODE_PROFILE_VERSION_ID


def test_the_python_and_node_documents_have_no_build_command() -> None:
    assert [c["id"] for c in standard_profile("svc")["commands"]] == ["test"]
    assert node_profile_document()["commands"] == []


def test_java_registers_its_language_and_test_command() -> None:
    assert DEFAULT_LANGUAGES["java"] == ("Java",)
    assert DEFAULT_TEST_COMMANDS["java"] == ("mvn", "test")
    assert untestable(("java",)) is False


def test_the_java_profile_has_a_compile_and_a_test_command() -> None:
    profile = java_profile()
    assert profile.repository_key == JAVA_PROFILE_KEY == "default-java"
    assert profile.toolchains == ("java",)
    assert profile.languages == ("Java",)
    assert profile.capabilities == ("test_run",)
    assert [(c.id, c.kind, c.argv, c.network) for c in profile.commands] == [
        ("compile", CommandKind.BUILD, ("mvn", "test-compile"), "none"),
        ("test", CommandKind.TEST, ("mvn", "test"), "none"),
    ]


def test_every_java_profile_command_passes_the_platform_command_policy() -> None:
    policy = CommandPolicy()
    for i, cmd in enumerate(java_profile().commands):
        assert policy.check(
            field_path=f"commands.{i}", family=cmd.toolchain, kind=cmd.kind, argv=cmd.argv,
            cwd=cmd.cwd, timeout_seconds=cmd.timeout_seconds, env=cmd.env,
            network_requested=cmd.network == "package_registry",
        ) == []  # fmt: skip


def test_the_java_profile_document_validates_and_has_its_own_id() -> None:
    RepositoryProfile.model_validate(java_profile_document())
    ids = {BUILTIN_PROFILE_VERSION_ID, NODE_PROFILE_VERSION_ID, JAVA_PROFILE_VERSION_ID}
    assert len(ids) == 3


@pytest.mark.parametrize("language", ["Java", "java", " JAVA "])
def test_java_selects_the_java_profile(language: str) -> None:
    assert profile_version_id_for_language(language) == JAVA_PROFILE_VERSION_ID


@pytest.mark.parametrize("language", ["Kotlin", "JavaScript", "Python", None, ""])
def test_other_languages_do_not_select_the_java_profile(language: str | None) -> None:
    assert profile_version_id_for_language(language) != JAVA_PROFILE_VERSION_ID


async def test_the_profile_reader_returns_the_java_profile_by_its_id() -> None:
    assert (await ProfileReader().get(JAVA_PROFILE_VERSION_ID)).toolchains == ("java",)
