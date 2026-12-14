"""Baseline attribution: who is to blame when a repository's own check is red after the change?

A check the agent cannot fix within the plan (the repository's own tests, lint, typecheck or build
script) can be red for a reason outside the change. This helper is the one language-neutral answer,
shared by every ValidationToolchain: the same check runs ONCE on the untouched base tree (the work
tree reset to the baseline and verified by its tree hash; same image, sandbox and timeout; only the
exit code is read), and only when the check is already red after the change (lazy: a pass never
costs a base run).

- green on the base: the change broke it, None is returned and the caller keeps its FAILED outcome
  (repairable).
- red on the base too: BLOCKED `check_failed_before_change` (the repository is red, never repaired).
- no verdict on the base (timeout, tool, sandbox, a tree that cannot be restored exactly):
  BLOCKED `check_baseline_unavailable`, never a pass and never a failure.

Adding a language (Java next): in the new ValidationToolchain, call `failed_before_change(ctx,
command, label)` with the ApprovedCommand of the check that just failed (a non-zero exit, not a
timeout or a missing tool, and not a failure the agent can only have caused, such as a compile
error in a changed file), and turn a returned BaselineBlock into the toolchain's BLOCKED record.
Nothing else is registered: `blocked_by_baseline` takes plain callables, so a check that is not
one ApprovedCommand can supply its own `restore_base` and `run_on_base`.
"""

from collections.abc import Awaitable, Callable
from dataclasses import dataclass

from ai_code_change_agent.application.workspaces.errors import WorkspaceError
from ai_code_change_agent.application.workspaces.models import (
    ApprovedCommand,
    CommandResult,
    CommandStatus,
)
from ai_code_change_agent.validation.adapter import ChecksContext
from ai_code_change_agent.validation.classification import ReasonCode


@dataclass(frozen=True)
class BaselineBlock:
    """The failure cannot be pinned on the change: the BLOCKED reason code and its detail."""

    reason_code: str
    detail: str


async def blocked_by_baseline(
    label: str,
    *,
    restore_base: Callable[[], Awaitable[bool]],
    run_on_base: Callable[[], Awaitable[CommandResult]],
    nothing_to_run: frozenset[int] = frozenset(),
) -> BaselineBlock | None:
    """`label` names the check that failed after the change. `restore_base` resets the work tree
    to the baseline and returns whether it is exactly the baseline tree; `run_on_base` then runs
    the same check there. None when the check passes on the base (the change made it fail), or
    when it exits with one of `nothing_to_run` (the tool's "found nothing to check", for example
    pytest's 5 when the base has no tests yet: that is not a red base)."""
    unavailable = ReasonCode.CHECK_BASELINE_UNAVAILABLE.value
    try:
        if not await restore_base():
            return BaselineBlock(
                unavailable,
                f"{label} failed after the change and the tree before the change could not be "
                "restored exactly, so it was not run there",
            )
        result = await run_on_base()
    except WorkspaceError as exc:
        return BaselineBlock(
            unavailable,
            f"{label} failed after the change and could not be run on the tree before the "
            f"change ({exc.code})",
        )
    except OSError:
        return BaselineBlock(
            unavailable,
            f"{label} failed after the change and the tree before the change could not be "
            "restored (a file system error)",
        )
    if result.status is CommandStatus.PASSED:
        return None
    if result.exit_code in nothing_to_run:
        return None
    if result.status is CommandStatus.FAILED and result.reason is None:
        return BaselineBlock(
            ReasonCode.CHECK_FAILED_BEFORE_CHANGE.value,
            f"{label} was already failing before the change (it fails on the untouched base "
            "commit too), so ACCA cannot tell whether the change made it worse",
        )
    return BaselineBlock(
        unavailable,
        f"{label} failed after the change and did not run to a verdict on the tree before the "
        f"change ({result.reason or result.status.value})",
    )


async def failed_before_change(
    ctx: ChecksContext,
    command: ApprovedCommand,
    label: str,
    nothing_to_run: frozenset[int] = frozenset(),
) -> BaselineBlock | None:
    """`blocked_by_baseline` for one approved command on the validation workspace. The work
    tree is left as the baseline: nothing that needs the change applied may run after it."""

    async def restore_base() -> bool:
        await ctx.runtime.reset_work(ctx.handle)
        restored = await ctx.runtime.manifest(ctx.handle, "work")
        return restored.tree_hash == ctx.handle.baseline_tree_hash

    return await blocked_by_baseline(
        label,
        restore_base=restore_base,
        run_on_base=lambda: ctx.runtime.run_command(ctx.handle, command),
        nothing_to_run=nothing_to_run,
    )
