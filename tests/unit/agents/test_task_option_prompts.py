"""The "Add tests" task option in the agent's prompts: without it (the default) nothing asks the
agent to write or run tests, in planning, implementation, repair, review revisions and
multi-repository children."""

from dataclasses import replace

from ai_code_change_agent.agents.coding.configuration import MultiRepoBrief
from ai_code_change_agent.agents.coding.prompts import (
    IMPLEMENTATION_SYSTEM,
    PLANNING_SYSTEM,
    implementation_system,
    implementation_task,
    planning_system,
    planning_task,
)
from ai_code_change_agent.domain.changes.models import TaskOption
from tests.support.workflow import PLAN
from tests.unit.agents.test_coding_agent import STORY, outside


def test_by_default_no_prompt_asks_for_tests() -> None:
    system = implementation_system(())
    assert system == IMPLEMENTATION_SYSTEM and planning_system(()) == PLANNING_SYSTEM
    assert "new behaviour has tests" not in system
    assert "is imported (directly or through other modules)" not in system
    assert "build, test and diagnose" not in system
    assert "never create, modify or delete a test file" in system
    assert "do not run the\n   test suite" in system
    assert "py_compile" in system
    plan_system = planning_system(())
    assert "the tests you will add or update" not in plan_system
    assert "EMPTY `tests` list" in plan_system


def test_the_default_task_never_names_the_test_command() -> None:
    story = replace(STORY, validation_commands=("python -m pytest -q",))
    for task in (planning_task(story), implementation_task(story, PLAN, feedback="syntax: x")):
        assert "python -m pytest" not in task
        assert "runs no tests for this Story" in outside(task)


def test_add_tests_asks_for_tests_and_names_the_commands() -> None:
    options = (TaskOption.ADD_TESTS,)
    assert "new behaviour has tests" in implementation_system(options)
    assert "is imported (directly or through other modules)" in implementation_system(options)
    assert "the tests you will add or update" in planning_system(options)
    story = replace(STORY, task_options=options, validation_commands=("python -m pytest -q",))
    assert "python -m pytest -q" in outside(planning_task(story))


def test_by_default_no_prompt_claims_packages_are_installed() -> None:
    plan_system = planning_system(())
    assert "discovers and provisions" not in plan_system
    assert "Leave `dependencies` EMPTY" in plan_system
    system = implementation_system(())
    assert "already importable" not in system
    assert "are NOT installed" in system
    with_tests = (TaskOption.ADD_TESTS,)
    assert "discovers and provisions" in planning_system(with_tests)
    assert "already importable (read-only, under /opt/deps)" in implementation_system(with_tests)


def test_an_untested_upstream_contract_is_marked() -> None:
    story = replace(
        STORY,
        multi_repo=MultiRepoBrief(
            role="web",
            responsibility=None,
            sibling_parts=(("api", None, None),),
            downstream=(),
            upstream_contracts=(("api", "a" * 64, "GET /x"),),
            unvalidated_upstreams=("api",),
        ),
    )
    text = outside(planning_task(story))
    assert "ran NO TESTS" in text and "produced by a validated run" not in text


def test_the_untested_summary_names_the_toolchain_checks_not_python() -> None:
    node = replace(STORY, toolchain="node")
    for task in (planning_task(node), implementation_task(node, PLAN, feedback="syntax: x")):
        text = outside(task)
        assert "Python" not in text
        assert "node --check" in text and "typecheck" in text
    plain = outside(planning_task(STORY))
    assert "compiles every changed Python file" in plain


def test_node_packages_unavailable_does_not_promise_python_compilation() -> None:
    node = replace(STORY, toolchain="node", packages_unavailable="no lockfile")
    text = outside(planning_task(node))
    assert "no lockfile" in text and "Python" not in text and "node --check" in text


def test_the_node_implementation_prompt_names_node_checks_not_python() -> None:
    for options in ((), (TaskOption.ADD_TESTS,)):
        system = implementation_system(options, "node")
        assert "py_compile" not in system and "pip install" not in system
        assert "node --check" in system and "typecheck" in system and "npm install" in system
        assert "tsconfig" in system and ".config." in system
    assert "py_compile" in implementation_system((), "python")  # Python is unchanged
    assert implementation_system((), "python") == IMPLEMENTATION_SYSTEM


def test_by_default_the_node_prompts_never_ask_for_tests() -> None:
    system = implementation_system((), "node")
    assert "new behaviour has tests" not in system and "build, test and diagnose" not in system
    assert "never create, modify or delete a test file" in system
    assert "do not run the\n   test suite" in system
    plan_system = planning_system((), "node")
    assert "the tests you will add or update" not in plan_system
    assert "EMPTY `tests` list" in plan_system
    assert "new behaviour has tests" in implementation_system((TaskOption.ADD_TESTS,), "node")


def test_the_node_planning_prompt_names_the_lockfile_not_python_packages() -> None:
    for options in ((), (TaskOption.ADD_TESTS,)):
        system = planning_system(options, "node")
        assert "importable" not in system and "import fastapi" not in system
        assert "Python" not in system and "pip install" not in system and "/opt/deps" not in system
        assert "package-lock.json" in system and "`dependencies` EMPTY" in system
        assert "adding a package is not supported" in system
        assert "tsconfig" in system and ".config." in system and "package.json" in system
    assert planning_system((), "python") == PLANNING_SYSTEM  # Python is unchanged
    assert "Check which Python packages are importable" in planning_system((TaskOption.ADD_TESTS,))


def test_the_node_implementation_prompt_does_not_point_at_python_package_dirs() -> None:
    for options in ((), (TaskOption.ADD_TESTS,)):
        system = implementation_system(options, "node")
        assert "/opt/deps" not in system and "importable" not in system
        assert "/workspace/node_modules" in system and "never run npm install" in system
