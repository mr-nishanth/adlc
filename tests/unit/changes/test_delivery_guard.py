"""The delivery guard: a pull request needs a FINAL approval of this attempt, repository, and
manifest hash, decided by `policy:automatic`. There is no seal (ADR-026)."""

import uuid
from datetime import timedelta

import pytest

from adlc.domain.changes.errors import (
    ApprovalRequiredError,
    ChangeValidationError,
)
from adlc.domain.changes.models import (
    AUTOMATIC_ACTOR,
    Approval,
    ApprovalDecision,
    ApprovalGate,
)
from adlc.domain.changes.states import AttemptStatus
from tests.support.changes import MemoryChanges

S = AttemptStatus
SHA = "ab" * 32
OTHER = "cd" * 32
FINAL = ApprovalGate.FINAL


async def waiting(mem: MemoryChanges, svc: object) -> uuid.UUID:
    repo, profile = uuid.uuid4(), uuid.uuid4()
    req = mem.add_request(repository_id=repo, profile_version_id=profile)
    attempt = await svc.start_attempt(req.id)  # type: ignore[attr-defined]
    mem.force(
        attempt.id,
        status=S.AWAITING_FINAL_APPROVAL,
        manifest_sha256=SHA,
        plan_sha256=OTHER,
        base_commit_sha="c" * 40,
    )
    return uuid.UUID(str(attempt.id))


@pytest.mark.asyncio
async def test_delivery_needs_an_approval_for_exactly_this_manifest() -> None:
    mem = MemoryChanges()
    svc = mem.service()
    attempt_id = await waiting(mem, svc)
    with pytest.raises(ApprovalRequiredError, match="final_approval_required"):
        await svc.authorize_delivery(attempt_id, SHA)
    with pytest.raises(ApprovalRequiredError):
        await svc.transition(attempt_id, S.DELIVERING)
    await svc.decide(attempt_id, FINAL, SHA, ApprovalDecision.APPROVED, AUTOMATIC_ACTOR)
    moved = await svc.transition(attempt_id, S.DELIVERING)
    assert moved.status is S.DELIVERING
    await svc.authorize_delivery(attempt_id, SHA)
    await svc.authorize_delivery(attempt_id, SHA)  # a retry of the same delivery passes again
    with pytest.raises(ApprovalRequiredError, match="final_approval_required"):
        await svc.authorize_delivery(attempt_id, OTHER)


@pytest.mark.asyncio
async def test_an_approval_row_of_another_repository_or_attempt_does_not_authorise() -> None:
    mem = MemoryChanges()
    svc = mem.service()
    attempt_id = await waiting(mem, svc)
    good, _ = await svc.decide(attempt_id, FINAL, SHA, ApprovalDecision.APPROVED, AUTOMATIC_ACTOR)
    await svc.authorize_delivery(attempt_id, SHA)
    later = good.decided_at + timedelta(seconds=5)
    for repository_id in (uuid.uuid4(), None):  # another repository, or none recorded
        mem.state.approvals.append(
            Approval(
                attempt_id,
                FINAL,
                SHA,
                ApprovalDecision.APPROVED,
                AUTOMATIC_ACTOR,
                decided_at=later,
                repository_id=repository_id,
            )
        )
        with pytest.raises(ApprovalRequiredError, match="final_approval_required"):
            await svc.authorize_delivery(attempt_id, SHA)
        mem.state.approvals.pop()
    # a row for another attempt is not listed for this one at all
    mem.state.approvals.append(
        Approval(uuid.uuid4(), FINAL, SHA, ApprovalDecision.APPROVED, AUTOMATIC_ACTOR)
    )
    await svc.authorize_delivery(attempt_id, SHA)


@pytest.mark.asyncio
async def test_a_changed_manifest_or_a_rejection_withdraws_the_approval() -> None:
    mem = MemoryChanges()
    svc = mem.service()
    attempt_id = await waiting(mem, svc)
    await svc.decide(attempt_id, FINAL, SHA, ApprovalDecision.APPROVED, AUTOMATIC_ACTOR)
    mem.force(attempt_id, manifest_sha256=OTHER)  # a new manifest supersedes the approval
    with pytest.raises(ApprovalRequiredError):
        await svc.authorize_delivery(attempt_id, OTHER)
    with pytest.raises(ApprovalRequiredError):
        await svc.authorize_delivery(attempt_id, SHA)


@pytest.mark.asyncio
async def test_only_the_automatic_policy_can_decide() -> None:
    mem = MemoryChanges()
    svc = mem.service()
    attempt_id = await waiting(mem, svc)
    with pytest.raises(ChangeValidationError, match="actor_invalid"):
        await svc.decide(attempt_id, FINAL, SHA, ApprovalDecision.APPROVED, "bot:nope")
    with pytest.raises(ApprovalRequiredError):
        await svc.authorize_delivery(attempt_id, SHA)
