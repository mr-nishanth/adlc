# Changelog

## Unreleased

### Breaking

- The HMAC approval seal is removed (ADR-026). `APPROVAL_SIGNING_KEY` and `APPROVAL_TTL_SECONDS` are no longer settings, so remove them from `.env` and from the worker secret (`adlc/worker`); `make approval-key`, `make change-revoke` and `adlc changes revoke` are gone. Delivery no longer needs a key, and a principal who can write the approvals table can forge an approval (accepted risk). `authorize_delivery` now always runs and checks the FINAL approval's attempt, repository, manifest hash and actor.

- Distribution name is `adlc`. It was `ai-code-change-agent`. `pyproject.toml` `[project].name` is `adlc`.
- CLI command is `adlc`. It was `ai-code-change`. The console script is `adlc = "adlc.cli.main:main"`. Use `uv run adlc` (for example `uv run adlc worker`). The `ai-code-change` command is gone.
- Local image tags and OCI labels use the `adlc` prefix. Tags were `ai-code-change-agent/execution-python`, `ai-code-change-agent/execution-node`, `ai-code-change-agent/execution-java`, and `ai-code-change-agent/browser`. Label keys were `ai-code-change-agent.test-result-protocol`, `ai-code-change-agent.toolchain`, and `ai-code-change-agent.playwright-version`. Rebuild with `make image-build`, `make image-build-node`, `make image-build-java`, and `make image-build-browser` before starting the worker. Images built before this change do not carry the new labels.
- User-Agent strings are `adlc`, `adlc/<version>`, and `adlc-reference-fetcher`.
- Local image tags are `1.0.0`: `adlc/execution-python`, `adlc/execution-node`, `adlc/execution-java`, and `adlc/browser`. There is no 0.x image to keep. The worker still requires the result-protocol label `v4` on the Python image.
- The project is fully autonomous (ADR-025). Manual approval is gone in every environment: `WORKFLOW_APPROVAL_MODE`, `APPROVAL_AUTHORIZED_ACTORS`, the forced human final gate in staging and production, `adlc changes approve|reject`, `make change-approve|change-reject` and the pause, resume and resume-job machinery. The plan and final gates are decided by the automatic policy. The delivery guard, `changes show|retry-child` and the `/revise` review revision stay.

### Fixed

- A same-PR revision no longer fails with `pr_head_changed` when GitHub's pull request object lags the branch ref after a correct push: a head still equal to the pre-push head is re-read up to 3 times (2, 4 and 6 s). Found by the first live `/revise` run.
- The agent registers its single-agent harness profile once at worker start under the provider key the Deep Agents SDK documents, matches limit errors with `isinstance`, and a gate no longer loops `interrupt()` (LangChain docs alignment).
- A bounded in-place retry of a dropped pip download connection, like `npm ci`.

### Removed

- Approval seal code and data: `ApprovalAuthority`, `open_change_service`, `Approval.seal` and `expires_at`, the `APRX#` revocation and `APRU#` use partitions with their store methods, `access_policy.py` and the Terraform `DenyApprovalControlDeletes` statement.

- Dead code: the unused Jira comment-list reader and the settings `JIRA_COMMENT_PAGE_SIZE` and `JIRA_MAX_COMMENTS`, the STS caller-identity helper, `h2_status`, `requests_left`, `revocation_authentic` and other unused symbols.
- Approval fields nothing can set since manual approval went: `Approval.caller_identity`, `actor_verified` and the operator rejection `reason` (and their `decide` parameters, DynamoDB attributes, `changes show` keys, `CALLER_IDENTITY`/`ACTOR` patterns, the `cli:<name>` operator actor, `actor_allowed`, `AwsClients.sts`). `Approval.actor` must be `policy:automatic`. Old dev rows may keep the unknown attributes; readers ignore them.
