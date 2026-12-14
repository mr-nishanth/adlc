"""The language-neutral baseline attribution helper (validation/baseline_attribution.py), driven
by plain fake callables: no toolchain, no workspace. A new language adapter relies on exactly this
contract."""

from collections.abc import Awaitable, Callable

import pytest

from ai_code_change_agent.application.workspaces.errors import WorkspaceError
from ai_code_change_agent.application.workspaces.models import CommandResult, CommandStatus
from ai_code_change_agent.validation.baseline_attribution import (
    BaselineBlock,
    blocked_by_baseline,
)


def result(status: CommandStatus, reason: str | None = None) -> CommandResult:
    return CommandResult(
        command_id="check",
        output_truncated=False,
        status=status,
        exit_code=0 if status is CommandStatus.PASSED else 1,
        stdout=b"",
        stderr=b"",
        duration_ms=1,
        reason=reason,
    )


class Fakes:
    def __init__(self, base: CommandResult | Exception, restored: bool | Exception = True) -> None:
        self.base, self.restored = base, restored
        self.calls: list[str] = []

    async def restore(self) -> bool:
        self.calls.append("restore")
        if isinstance(self.restored, Exception):
            raise self.restored
        return self.restored

    async def run(self) -> CommandResult:
        self.calls.append("run")
        if isinstance(self.base, Exception):
            raise self.base
        return self.base


async def attribute(fakes: Fakes) -> BaselineBlock | None:
    restore: Callable[[], Awaitable[bool]] = fakes.restore
    run: Callable[[], Awaitable[CommandResult]] = fakes.run
    return await blocked_by_baseline("mvn test", restore_base=restore, run_on_base=run)


async def test_green_on_the_base_returns_none_so_the_failure_stays_the_changes() -> None:
    fakes = Fakes(result(CommandStatus.PASSED))
    assert await attribute(fakes) is None
    assert fakes.calls == ["restore", "run"]


async def test_red_on_the_base_is_blocked_before_change() -> None:
    block = await attribute(Fakes(result(CommandStatus.FAILED)))
    assert block is not None and block.reason_code == "check_failed_before_change"
    assert "mvn test was already failing before the change" in block.detail


async def test_a_base_exit_code_that_means_nothing_to_check_is_not_a_red_base() -> None:
    """pytest exits 5 when the base has no tests yet (the change adds the first one): the failure
    stays the change's, repairable, and it is not blamed on the base."""
    base = result(CommandStatus.FAILED).__class__(
        command_id="check", output_truncated=False, status=CommandStatus.FAILED, exit_code=5,
        stdout=b"", stderr=b"", duration_ms=1, reason=None,
    )  # fmt: skip
    fakes = Fakes(base)
    restore: Callable[[], Awaitable[bool]] = fakes.restore
    run: Callable[[], Awaitable[CommandResult]] = fakes.run
    assert (
        await blocked_by_baseline(
            "pytest", restore_base=restore, run_on_base=run, nothing_to_run=frozenset({5})
        )
        is None
    )
    # the same exit code without the opt-in is red, as before
    assert await attribute(Fakes(base)) is not None


@pytest.mark.parametrize(
    "base",
    [
        result(CommandStatus.FAILED, "command_timeout"),
        result(CommandStatus.TIMED_OUT, "command_timeout"),
        result(CommandStatus.ERROR, "container_start_failed"),
    ],
)
async def test_a_base_run_without_a_verdict_is_unavailable(base: CommandResult) -> None:
    block = await attribute(Fakes(base))
    assert block is not None and block.reason_code == "check_baseline_unavailable"
    assert "did not run to a verdict" in block.detail


async def test_an_unconfirmed_base_tree_is_unavailable_and_nothing_runs() -> None:
    fakes = Fakes(result(CommandStatus.FAILED), restored=False)
    block = await attribute(fakes)
    assert block is not None and block.reason_code == "check_baseline_unavailable"
    assert "could not be restored exactly" in block.detail
    assert fakes.calls == ["restore"]


@pytest.mark.parametrize(
    ("error", "expected"),
    [(WorkspaceError("x"), "workspace_error"), (OSError("disk"), "file system error")],
)
async def test_a_restore_or_run_error_is_unavailable(error: Exception, expected: str) -> None:
    for fakes in (Fakes(result(CommandStatus.FAILED), restored=error), Fakes(error)):
        block = await attribute(fakes)
        assert block is not None and block.reason_code == "check_baseline_unavailable"
        assert expected in block.detail
