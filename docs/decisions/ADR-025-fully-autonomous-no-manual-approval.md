# ADR-025: Fully autonomous: manual approval removed

Status: accepted (2026-12-19, owner decision). Supersedes the `manual` mode and the staging/production
FINAL override recorded in the C3 amendment of [ARCHITECTURE-DECISIONS.md](../ARCHITECTURE-DECISIONS.md).
The project is still in development: nothing is kept for compatibility.
The approval seal, `APPROVAL_SIGNING_KEY` and `changes revoke` described below were removed afterwards:
see [ADR-026](ADR-026-remove-approval-seal.md).

## Context

The workflow had two hash-bound gates. By default deterministic policy decided them
(`WORKFLOW_APPROVAL_MODE=automatic`, actor `policy:automatic`). A `manual` mode paused the LangGraph
workflow at each gate until an operator ran `adlc changes approve|reject`, and in staging and production with
GitHub credentials the FINAL gate was always a person. That second path needed an interrupt, pending
statuses, a resume job kind, an STS-based approver identity and a startup warning, and it kept a human decision
inside the pipeline.

## Decision

The platform is fully autonomous. There is no manual stage and no person decides a gate, in any environment.

- **Removed.** `WORKFLOW_APPROVAL_MODE`, `APPROVAL_AUTHORIZED_ACTORS`, `Settings.manual_final_approval_required`,
  the `interrupt()` in the gate node, the `*_PENDING` statuses and `GateState.PENDING`, the gate self-routing,
  `WorkflowRunner.resume` and `waiting_for`, the `code_change.resume` job kind and its handler and dead-job hook,
  `CheckpointExpiredError`, `adlc changes approve|reject` and `make change-approve|change-reject`.
- **Kept.** `WorkflowRunner.start` still continues an existing thread from its checkpoint with no input, which is
  how a crashed or re-leased job recovers. `changes show`, `changes revoke` and `changes retry-child` stay as post-hoc
  operations, not workflow stages.
- **A gate** decides at once through the policy (`_plan_policy`, `_final_policy`) and records a hash-bound
  `policy:automatic` decision with its stored reasons. A gate entered with no valid approval and no waiting
  artifact is rejected (fail closed).

## What protects delivery now

The controls that remain are the ones that never depended on a person: the PLAN and FINAL policies and the
shared delivery eligibility rule (a passed validation report with verified test evidence, or an explicit
tests-not-run report), the sealed approvals (`APPROVAL_SIGNING_KEY`, at least 32 bytes, required in staging and
production and whenever a GitHub token is set; expiry from `APPROVAL_TTL_SECONDS`), `authorize_delivery` as the last
check before the pull request (missing, forged, expired, revoked or replayed approvals fail closed), the
`changes revoke` kill switch, draft-only delivery that never merges, the create-only publisher, the live
repository re-authorisation and the sandbox boundaries.

## Consequences

- Evaluating a new model or repository can no longer be done by withholding a FINAL approval. Use a repository
  mapping that is disabled (`adlc mappings disable`) or a non-delivering token instead.
- The story-needs-clarification refusal, the same-PR review revision flow (ADR-022) and its
  `AWAITING_HUMAN_INTERVENTION` refusal state are unchanged: they refuse or respond autonomously and report on Jira.
- The `AWAITING_PLAN_APPROVAL` and `AWAITING_FINAL_APPROVAL` attempt statuses remain as the points where the
  automatic gate decides; they are not waits.
