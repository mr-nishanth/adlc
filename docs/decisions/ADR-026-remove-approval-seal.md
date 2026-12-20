# ADR-026: Remove the HMAC approval seal

Status: accepted (2026-12-20, owner decision). Narrows the delivery controls listed in
[ADR-025](ADR-025-fully-autonomous-no-manual-approval.md). The project is still in development: nothing is
kept for compatibility.

## Context

Approvals used to carry an HMAC-SHA256 seal made with `APPROVAL_SIGNING_KEY` (at least 32 bytes, required in
staging, production and whenever GitHub credentials were configured). The seal bound the attempt, repository,
gate, actor, artifact hash and an expiry (`APPROVAL_TTL_SECONDS`). Operator revocations and "this approval was
used for this manifest" claims were sealed and stored in their own partitions (`APRX#`, `APRU#`), and the
worker role was denied `DeleteItem` there. `adlc changes revoke` and `make change-revoke` wrote a revocation.

The seal was designed when a person could approve a gate, so a forged "approved" row was a way around a human
decision. ADR-025 made both gates automatic: the only actor is `policy:automatic`, and the policy decision
is recorded by the same worker that delivers. What the seal still guarded was a forged DynamoDB row written by
a principal who can write the application table but does not hold the key. That principal can already do far
more harm with the same permission (rewrite the attempt, its manifest hash or its artifacts' references).

## Decision

Remove the seal, the signing key and everything that existed only to support it.

- **Removed.** `APPROVAL_SIGNING_KEY`, `APPROVAL_TTL_SECONDS`, `Settings.approval_seal_required`, the
  `ApprovalAuthority` (approval, revocation and use seals), `open_change_service` (the service is built
  directly), the `seal` and `expires_at` approval attributes, the revocation and use rows (`APRX#`, `APRU#`) with
  their store methods and the `access_policy.py` deny statement, `adlc changes revoke`, `make change-revoke`
  and `make approval-key`.
- **Kept.** `authorize_delivery` runs immediately before the pull request, in every environment (it used to be
  skipped without a key). It requires a FINAL approval of this attempt that is the latest decision for the
  current manifest hash, that equals the manifest being delivered, whose repository is the attempt's
  repository, and whose actor is `policy:automatic`. A new plan or manifest supersedes earlier approvals. The
  other delivery controls are unchanged: the PLAN and FINAL policies, the delivery eligibility rule, the live
  repository re-check, draft-only create-only delivery and the sandbox. `changes show`, `changes retry-child`
  and the `/revise` flow stay.
- **Dropped with the seal.** The approval lifetime and the single use of an approval existed only as parts of the
  seal. A retry of one delivery now passes the guard again, which is what a crash-recovered job needs. The
  guard does not stop a second delivery by itself: that stays with the create-only publisher and the attempt's
  state machine.

## Consequences

- A principal with `PutItem` on the application table can forge an approval row that the delivery guard accepts.
  The owner accepted this risk. The controls that remain are IAM: limit write access to the table to the worker
  and the webhook Lambda, and keep the worker's `DeleteItem` limited to the `REQ#*` and `CHILDATT#*` partitions.
- No key has to be created, stored in Secrets Manager or rotated, and the worker no longer refuses to start
  without it.
- There is no operator kill switch for a single approval. To stop deliveries remove the repository from the
  token's selected repositories (the live check then refuses it) or stop the worker.
- Existing development rows with `seal`, `expires_at`, `APRX#` or `APRU#` data are ignored by the readers.
