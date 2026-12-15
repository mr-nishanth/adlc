"""The java toolchain policy: exactly two fixed Maven commands, nothing else."""

import pytest

from ai_code_change_agent.domain.repositories.command_policy import CommandKind, CommandPolicy

K = CommandKind


def check(kind: CommandKind, *argv: str, family: str = "java", network: bool = False) -> list[str]:
    findings = CommandPolicy().check(
        field_path="c", family=family, kind=kind, argv=argv, cwd=".", timeout_seconds=60,
        env={}, network_requested=network,
    )  # fmt: skip
    return [f.code for f in findings]


@pytest.mark.parametrize(
    ("kind", "argv"),
    [(K.BUILD, ("mvn", "test-compile")), (K.TEST, ("mvn", "test"))],
)
def test_the_allowed_java_commands(kind: CommandKind, argv: tuple[str, ...]) -> None:
    assert check(kind, *argv) == []


@pytest.mark.parametrize(
    "argv",
    [
        ("mvn",),
        ("mvn", "test", "-q"),
        ("mvn", "test", "-DskipTests"),
        ("mvn", "test", "-Dtest=Foo"),
        ("mvn", "test", "-f", "other/pom.xml"),
        ("mvn", "test-compile", "-o"),
        ("mvn", "-B", "test"),
        ("mvn", "-s", "settings.xml", "test"),
        ("mvn", "clean", "test"),
        ("mvn", "verify"),
        ("mvn", "package"),
        ("mvn", "install"),
        ("mvn", "deploy"),
        ("mvn", "compile"),
        ("mvn", "exec:java"),
        ("mvn", "dependency:resolve"),
        ("./mvnw", "test"),
        ("mvnw", "test"),
        ("gradle", "test"),
        ("java", "-jar", "x.jar"),
        ("javac", "A.java"),
        ("sh", "-c", "mvn test"),
        ("python", "-m", "pytest"),
        ("npm", "run", "build"),
    ],
)
def test_everything_else_is_refused(argv: tuple[str, ...]) -> None:
    assert check(K.TEST, *argv) != [] and check(K.BUILD, *argv) != []


def test_a_java_command_cannot_use_the_network() -> None:
    assert "network_not_allowed" in check(K.TEST, "mvn", "test", network=True)


def test_the_kind_must_match_the_rule() -> None:
    assert "kind_mismatch" in check(K.TEST, "mvn", "test-compile")
    assert "kind_mismatch" in check(K.BUILD, "mvn", "test")


def test_other_toolchains_do_not_allow_maven() -> None:
    assert check(K.TEST, "mvn", "test", family="python") != []
    assert check(K.TEST, "mvn", "test", family="node") != []


def test_the_java_toolchain_does_not_allow_other_commands() -> None:
    assert check(K.TEST, "python", "-m", "pytest", "-q") != []
    assert check(K.LINT, "npm", "run", "lint") != []
