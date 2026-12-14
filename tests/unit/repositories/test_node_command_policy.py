"""The node toolchain policy: a syntax check of one JS file and three fixed npm scripts."""

import pytest

from ai_code_change_agent.domain.repositories.command_policy import CommandKind, CommandPolicy

K = CommandKind


def check(kind: CommandKind, *argv: str, family: str = "node", network: bool = False) -> list[str]:
    findings = CommandPolicy().check(
        field_path="c", family=family, kind=kind, argv=argv, cwd=".", timeout_seconds=60,
        env={}, network_requested=network,
    )  # fmt: skip
    return [f.code for f in findings]


@pytest.mark.parametrize(
    ("kind", "argv"),
    [
        (K.BUILD, ("node", "--check", "src/index.js")),
        (K.BUILD, ("node", "--check", "lib/a.mjs")),
        (K.BUILD, ("node", "--check", "lib/a.cjs")),
        (K.LINT, ("npm", "run", "typecheck")),
        (K.LINT, ("npm", "run", "lint")),
        (K.BUILD, ("npm", "run", "build")),
    ],
)
def test_the_allowed_node_commands(kind: CommandKind, argv: tuple[str, ...]) -> None:
    assert check(kind, *argv) == []


@pytest.mark.parametrize(
    "argv",
    [
        ("node",),
        ("node", "index.js"),
        ("node", "-e", "1"),
        ("node", "--eval", "1"),
        ("node", "--check"),
        ("node", "--check", "src/a.ts"),
        ("node", "--check", "src/a.js", "src/b.js"),
        ("node", "--check", "-"),
        ("node", "--check", "../a.js"),
        ("node", "--check", "/etc/a.js"),
        ("node", "--check", "src/a.js", "--import=x"),
        ("npm",),
        ("npm", "test"),
        ("npm", "run"),
        ("npm", "run", "test"),
        ("npm", "run", "start"),
        ("npm", "run", "typecheck", "--", "--watch"),
        ("npm", "run", "typecheck", "extra"),
        ("npm", "run", "build", "--ignore-scripts"),
        ("npm", "install"),
        ("npm", "ci"),
        ("npm", "exec", "tsc"),
        ("npx", "tsc"),
        ("tsc", "--noEmit"),
        ("yarn", "build"),
        ("pnpm", "run", "build"),
        ("python", "-m", "pytest"),
        ("sh", "-c", "x"),
    ],
)
def test_everything_else_is_refused(argv: tuple[str, ...]) -> None:
    assert check(K.BUILD, *argv) != []


def test_a_script_command_cannot_use_the_network() -> None:
    assert "network_not_allowed" in check(K.LINT, "npm", "run", "lint", network=True)


def test_the_kind_must_match_the_rule() -> None:
    assert "kind_mismatch" in check(K.TEST, "npm", "run", "lint")


def test_the_python_toolchain_does_not_allow_node_commands() -> None:
    assert check(K.BUILD, "node", "--check", "a.js", family="python") != []
    assert check(K.LINT, "npm", "run", "lint", family="python") != []


def test_the_node_toolchain_does_not_allow_python_commands() -> None:
    assert check(K.TEST, "python", "-m", "pytest", "-q") != []


@pytest.mark.parametrize(
    "path",
    [
        "pages/[id].js",
        "pages/api/[...slug].js",
        "app/(auth)/login/page.js",
        "[...slug].js",
        "src/@types/index.js",
        "lib/a+b.mjs",
    ],
)
def test_framework_route_paths_are_allowed_for_the_syntax_check(path: str) -> None:
    assert check(K.BUILD, "node", "--check", path) == []


@pytest.mark.parametrize(
    "path",
    [
        "-[id].js",
        "../[id].js",
        "pages/../../x.js",
        "pages/[id].ts",
        "pages/$(id).js",
        "pages/a b.js",
        "pages/a;b.js",
        "pages/`id`.js",
        "pages/a|b.js",
        "pages/a&b.js",
        "pages/{a,b}.js",
        "pages/a*.js",
        "/abs/[id].js",
    ],
)
def test_route_path_characters_do_not_open_the_policy(path: str) -> None:
    assert check(K.BUILD, "node", "--check", path) != []


def test_brackets_stay_refused_where_a_rule_has_no_use_for_them() -> None:
    assert check(K.LINT, "ruff", "check", "a[1].py", family="python") != []
    assert check(K.TEST, "pytest", "tests/test_a.py[x]", family="python") != []
