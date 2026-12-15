# Graph Report - ai-code-change-agent

## Corpus Check
- 788 files · ~727,703 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 25 file(s) not represented in the graph (top: (none) 14, .tftpl 3, .example 2)

## Summary
- 16203 nodes · 54994 edges · 444 communities (340 shown, 104 thin omitted)
- Extraction: 84% EXTRACTED · 16% INFERRED · 0% AMBIGUOUS · INFERRED: 8929 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- workspaces/models.py
- steps.py
- Job
- composition.py
- typing
- DockerWorkspaceRuntime
- uuid
- FileChange
- CheckKind
- ListBaseline
- MemoryChanges
- CodeChangeAttempt
- test_coding_agent.py
- subprocess
- dynamodb/__init__.py
- run_issue.py
- test_run_issue.py
- Table
- RepositorySelectionError
- ValidationReport
- revision.py
- Outcome
- ProcessResult
- DockerDependencyPreparer
- test_pipeline_floci.py
- CheckStatus
- agent.py
- publisher.py
- run
- httpx
- test_proxy.py
- BaselineError
- Decision
- Rejection
- test_execution_adapters.py
- keys.py
- test_linux_sandbox_acceptance_script.py
- test_outcome_classification.py
- Rig
- Coordinator
- .build
- pytest
- test_lambda_handler.py
- DestinationPolicy
- make_rig
- Settings
- change_store.py
- DynamoSqsJobQueue
- ReferenceRefusedError
- AwsClients
- workflow.py
- browser/adapter.py
- test_login_adapter.py
- RepositoryProfile
- test_baseline_reader.py
- test_session.py
- test_slice5_security_fixes.py
- ArtifactScope
- test_browser_e2e_local.py
- test_source_coverage.py
- source_coverage.py
- test_dead_jobs.py
- PlaywrightDriver
- ChangeConflictError
- test_multirepo.py
- test_credentials.py
- AttemptStatus
- publish_rig
- ImplementationPlan
- S3ArtifactStore
- node_project.py
- browser/test_evidence.py
- ParentStatus
- StepResult
- redaction.py
- eligibility.py
- json
- test_preflight.py
- receive.py
- test_token.py
- operations.py
- artifacts/models.py
- test_operations.py
- test_dependency_inventory.py
- MetadataVerifier
- test_pytest_env.py
- test_java_image.py
- fake_github.py
- test_browser_e2e_offline.py
- MavenProjectFiles
- test_lambda_package.py
- browser_tools.py
- re
- test_review_fixes.py
- ArtifactMeta
- test_maven_dependency_preparer.py
- ApprovalGate
- AttachmentCollector
- test_llm_provider.py
- pipeline.py
- attachments.py
- LocalFilesystemArtifactStore
- test_node_image.py
- delivered
- BrowserSession
- make_client
- MemoryChangeStore
- test_result_capture.py
- test_dependency_selection.py
- Architecture decisions (owner-approved 2026-11-25)
- JiraIssue
- lambda_handler.py
- env_contract.py
- test_workspace_reaper.py
- test_queue_stubbed.py
- test_collector_hardening.py
- browser_proxy.py
- test_reference_hosts.py
- aws_lambda_function.webhook
- test_revision_slots.py
- test_slice4_config.py
- ManifestError
- test_java_coverage.py
- BudgetGuard
- LlmCallRecord
- test_result_capture_fix_wave2.py
- org.junit.jupiter.api.Test
- LimitBreach
- DynamoRepositoryMappingStore
- run_launcher
- FakeDriver
- ChildStatus
- test_stored_target.py
- test_portable_paths.py
- PriceTable
- test_costs.py
- aws_local_test.py
- test_publisher_revision.py
- test_maven_project.py
- FakeGitHub
- test_java_checks_docker.py
- test_node_dependency_bundle_docker.py
- test_usage_dynamo.py
- test_login_runner.py
- test_makefile.py
- DurableJiraReporter
- _Scanner
- score.py
- test_delivery_eligibility.py
- test_resolver_tls_docker.py
- test_java_image_docker.py
- unit/test_composition.py
- mapper.py
- recorded_prs
- jira/errors.py
- test_branch_format.py
- json_response
- test_execution_image.py
- test_engine_fix_wave.py
- CommentJira
- test_image_identity.py
- dynamo.py
- test_delivery_evidence.py
- test_workspace_limits.py
- test_commit_subject.py
- aws/outputs.tf
- test_bedrock_proxy.py
- test_resolver_tls.py
- MemStore
- test_settings.py
- browser/runner.py
- test_revision_dynamo.py
- reaper.py
- test_browser_release.py
- test_blocked_validation.py
- test_graphify_hook.py
- test_jira_webhook_simulator.py
- issues.py
- jira.py
- test_model_fallback.py
- test_checkpointer_dynamo.py
- main.py
- test_story_and_reporting.py
- FakeContext
- acca_pytest_launcher.py
- test_env_scripts.py
- graphify-validation.yml
- ResumeHandler
- test_execution_release_candidate.py
- test_local_status.py
- test_workflow_browser.py
- result_frames.py
- test_report_attachment_section.py
- to_rich_text
- test_revision_webhook.py
- test_intake_resolution.py
- DockerSandbox
- unique_name
- environment
- test_scrubbing_variants.py
- test_release_enforcement.py
- browser-image-release.yml
- node-image-release.yml
- test_repair_cycles.py
- WorkflowRunner
- test_validation_comment_lines.py
- frame
- test_jira_architecture.py
- GateStatus
- ReportState
- WorkspaceQuota
- ResolverEgress
- test_boundaries.py
- aws/variables.tf
- local_status.py
- extract_targets
- test_receive_webhook.py
- test_teardown_shield.py
- test_pipeline.py
- _env.sh
- targets.py
- test_floci_bootstrap_resources.py
- test_node_checks_docker.py
- test_verify_cli.py
- test_agent_integration.py
- test_safety.py
- BrowserSessionError
- test_browser_login_redirect_docker.py
- MemoryReportStore
- Multi-repository issues
- ._facts
- test_result_capture_runtime.py
- doctor.py
- ChangeStore
- test_workspace_limits_docker.py
- test_architecture.py
- test_node_image_release_workflow.py
- test_execution_references.py
- test_launcher_v2.py
- DynamoDB data model, job model and checkpointer
- Local end-to-end run: one real Jira issue, one command
- test_dynamo_foundations.py
- test_jira_attachments.py
- test_checkpointer.py
- AI Code Change Agent: Low-Level Design
- test_doctor.py
- acceptance/report.py
- test_dependency_bundle_docker.py
- test_browser_image_release_workflow.py
- test_execution_image_release_workflow.py
- worker.tf
- check_execution_image.py
- JiraOutcomeReporter
- SystemClock
- Ctx
- publish
- publish
- test_issue_targets.py
- IgnoreReason
- Page
- _SpaceArbiter
- with
- with
- with
- with
- floci
- Result
- parse_task_options
- test_e2e_support.py
- test_workspace_reaper_dynamo.py
- test_settings_docs.py
- test_usage_items.py
- ADR-010: Dynamic dependency provisioning by trusted infrastructure
- Operations runbook: local commands and troubleshooting
- S2138: dynamic browser access (architecture)
- linux-sandbox-acceptance.yml
- execution/browser/__init__.py
- browser_for_phase
- test_webhook_ingress_policy.py
- steps
- esm/package.json
- issue_status
- safe_prose
- test_crash_recovery.py
- ._generate
- test_composition_floci.py
- Advanced: the default is fine
- Getting started: setup and run
- Code graph (Graphify)
- local/main.tf
- ts/package.json
- test_jira_report_dynamo.py
- tests/conftest.py
- Tally
- test_mappings_cli.py
- TraceRecorder
- test_manifest_generated_output.py
- test_table_schema.py
- _write
- execution-image-release.yml
- java-image-release.yml
- AI Code Change Agent
- Duplex
- _ProcessDuplex
- acceptance/test_runner.py
- test_workflow_attachments.py
- test_the_session_cost_summary_runs_before_the_worker_executor_shuts_down
- 7.5 Dependency provisioning and egress proxy
- Docker debugging
- Node.js execution (JavaScript and TypeScript, npm only)
- GitHub setup (personal access token)
- images
- scripts/__init__.py
- build_attachment_collector
- cjs/package.json
- test_an_unexpected_error_in_a_scan_fails_closed
- test_opaque_entries.py
- _snap
- Architecture
- Automated Jira-to-draft-PR pipeline
- Java execution (Maven only, JDK 21)
- Jira webhook setup
- scripts/package.json
- execution_release_candidate.py
- DeliveryPublishers
- compilerOptions
- Deploy ACCA
- LLM API usage and cost tracking
- How the project works (end to end)
- JavaContainerToolchain
- NodeContainerToolchain
- _Port
- secret_variants
- transient.py
- Handler
- floci
- tree_hash
- .handle
- _crash_naming_the_attempt
- _refused_start
- AWS deployment readiness
- ADR-012: LLM usage and cost ledger
- ADR-014: Floci as the local AWS emulator
- ADR-015: DynamoDB, SQS and S3 as the application's persistence
- ADR-021: Owner-scoped credentials and Jira-field-authoritative repository selection
- ADR-023: The Jira Summary's keywords select repositories through a mapping table
- ADR-024: Platform-owned test result capture
- request_budget
- test_an_overtaken_last_attempt_resumes_the_recorded_attempt
- reference_sources.yaml
- Architecture documentation
- ADR-013-multi-repository-fan-out.md
- ADR-018: Host-bound browser credentials, a single login POST, screenshots the model can see, browser evidence
- ADR-019: Live PAT repository resolution
- ADR-022: Same-PR review revisions triggered by a Jira comment
- .around
- _in_monitor_thread
- FakePullRequests
- ADR-020: Repository registry removed
- provider_override.tf
- aws/.terraform.lock.hcl
- acca-prepare.sh
- webhook-ingress/.terraform.lock.hcl
- Calculator
- TypedJira
- AccaProbeTest.java
- local/.terraform.lock.hcl
- load-secret.sh
- acca.fixture:module-a
- install-uv-macos.sh
- ._comma_separated
- seccomp_profile.NOTICE.md
- sample_service/README.md
- acca.fixture:bound-plugin
- acca.fixture:compile-error
- acca.fixture:failing
- acca.fixture:junit4
- acca.fixture:junit5
- acca.fixture:no-tests
- acca.fixture:parent
- ai-code-change-agent

## God Nodes (most connected - your core abstractions)
1. `Settings` - 273 edges
2. `Table` - 257 edges
3. `FileChange` - 246 edges
4. `DependencyPolicyError` - 228 edges
5. `CheckStatus` - 215 edges
6. `ArtifactScope` - 183 edges
7. `ChangeOp` - 169 edges
8. `Decision` - 167 edges
9. `CodeChangeAttempt` - 156 edges
10. `CodeChangeSteps` - 154 edges

## Surprising Connections (you probably didn't know these)
- `Decision` --references--> `CodingAgent`  [INFERRED]
  docs/decisions/ADR-012-llm-usage-and-cost-ledger.md → src/ai_code_change_agent/agents/coding/agent.py
- `Browser tools in the agent (S2138 slice 3, security close-out)` --references--> `browser_open()`  [INFERRED]
  docs/SECURITY.md → src/ai_code_change_agent/agents/coding/browser_tools.py
- `Optional: investigate a website the issue names` --references--> `browser_login()`  [INFERRED]
  docs/PROJECT-FLOW.md → src/ai_code_change_agent/agents/coding/browser_tools.py
- `20. Combined Python + browser boundary review (policy changes)` --references--> `browser_login()`  [INFERRED]
  docs/S2138-DYNAMIC-BROWSER-ARCHITECTURE.md → src/ai_code_change_agent/agents/coding/browser_tools.py
- `12.1 Fields` --references--> `search_docs()`  [INFERRED]
  docs/architecture/LLD.md → src/ai_code_change_agent/agents/coding/tools.py

## Import Cycles
- None detected.

## Communities (444 total, 104 thin omitted)

### Community 0 - "workspaces/models.py"
Cohesion: 0.02
Nodes (133): 7.4.5 Platform test result capture, 7.8 Execution adapters, storable_text(), current_claim(), CommandBlockedError, InvalidChangeError, ProtectedPathError, UnsafePathError (+125 more)

### Community 1 - "steps.py"
Cohesion: 0.02
Nodes (110): Execution adapters (2026-12-09), canonical_json(), inventory_summary(), PythonDependencyToolchain, DependencyToolchain, compact_inventory(), DirEntry, failed_inventory() (+102 more)

### Community 2 - "Job"
Cohesion: 0.02
Nodes (84): 8.1 State machine, claimed(), Job, JobClaim, JobQueue, backoff_seconds(), _cancelled_by(), _code() (+76 more)

### Community 3 - "composition.py"
Cohesion: 0.02
Nodes (98): Node.js adapter (2026-12-12), 12.2 Cross-field rules (`core/config.py:343-453`), 15. Known code findings, 2.2 Worker (`worker_app`, `composition.py:517-664`), 7.8.1 Sandbox acceptance and execution image identity, 19. Browser image release identity (implemented; the manifest `release/browser-image.json` is committed), open_change_service(), CostReporter (+90 more)

### Community 4 - "typing"
Cohesion: 0.03
Nodes (31): _exact(), wrapper(), _has_exact_case(), DependencyPreparer, bind_log_context(), get_logger(), _is_regular_file(), _docker() (+23 more)

### Community 5 - "DockerWorkspaceRuntime"
Cohesion: 0.03
Nodes (54): Future worker deployment (proposed, not implemented), 7.1 Image, 7.2 Agent sandbox (one per phase), 7.3 Workspace baseline (no git clone), 7.6 Cleanup, 7. Docker execution, Workspace cleanup is a different mechanism, WorkspaceRuntimeError (+46 more)

### Community 6 - "uuid"
Cohesion: 0.03
Nodes (57): Decision, ChangeUnitOfWork, CodeChangeService, retry_concurrent(), wrapper(), retry_delay(), RetryingService, actor_allowed() (+49 more)

### Community 7 - "FileChange"
Cohesion: 0.03
Nodes (118): Platform test result capture (ADR-024), output_prefixes(), ChangeOp, FileChange, is_test_harness_control(), _names_changed_file(), changed_paths(), changeset() (+110 more)

### Community 8 - "CheckKind"
Cohesion: 0.03
Nodes (75): 7.4.6 Source coverage, 7.4 Validation, Decision, 2. Failure: `validation_failed` with `plan_scope: outside the approved plan: <test file>`, is_protected(), plan_test_path(), validate_relative_path(), complete_plan_scope() (+67 more)

### Community 9 - "ListBaseline"
Cohesion: 0.03
Nodes (98): ApprovedCommand, CommandKind, bad(), CommandRule, _rule(), ToolchainPolicy, Finding, ContainerLimits (+90 more)

### Community 10 - "MemoryChanges"
Cohesion: 0.04
Nodes (67): JobFailedError, resolve_summary(), IntakeHandler, test_a_refused_intake_leaves_the_request_item_blocked(), MemoryChanges, annotations(), live_resolver(), mappings_of() (+59 more)

### Community 11 - "CodeChangeAttempt"
Cohesion: 0.04
Nodes (19): 6.2 Steps (`orchestration/steps.py`), load_verified(), CodeChangeAttempt, _blocked_lines(), _code(), CodeChangeSteps, fresh_baseline(), DependencyLockDoc (+11 more)

### Community 12 - "test_coding_agent.py"
Cohesion: 0.05
Nodes (72): AgentRunError, CodingAgent, AgentPhase, CodingAgentConfig, StoryAttachment, transient_cause(), test_the_deep_agent_plans_and_implements_inside_the_real_sandbox(), png() (+64 more)

### Community 13 - "subprocess"
Cohesion: 0.04
Nodes (78): docker(), main(), SubprocessRunner, _empty_directory(), sandbox_run_argv(), SandboxLimits, SandboxManager, _docker() (+70 more)

### Community 14 - "dynamodb/__init__.py"
Cohesion: 0.03
Nodes (35): 4.1 Tables, 4.2 Index usage, 4.4 Conditional writes, `row_version` and transactions, 4.5 Idempotency guards, 4.6 Transactional outbox, 4.8 TTL and retention, 4. Persistence, Classified (+27 more)

### Community 15 - "run_issue.py"
Cohesion: 0.04
Nodes (63): _code(), delete(), deploy(), DeployError, _ensure_api(), _ensure_function(), _ensure_role(), find_api_ids() (+55 more)

### Community 16 - "test_run_issue.py"
Cohesion: 0.05
Nodes (68): attachment_preview(), check_environment(), gh_check(), main(), preflight(), ProviderRepositoryState, RepositoryAccessError, _NoToken (+60 more)

### Community 17 - "Table"
Cohesion: 0.05
Nodes (77): JobStatus, Table, attempt_at_plan_approval(), calls(), collection(), seed_request(), service(), StepClock (+69 more)

### Community 18 - "RepositorySelectionError"
Cohesion: 0.04
Nodes (47): 3.3 Intake job (`code_change.intake`), 3.4 Repository resolution (live, PAT-authorised; no model), 3. Jira intake, RepositoryAccess, ResolutionRetryableError, live_guidance(), _failed(), LiveRepositoryResolver (+39 more)

### Community 19 - "ValidationReport"
Cohesion: 0.04
Nodes (73): 7.4.3 Repair eligibility and routing, 7.4.4 Jira wording, redact_text(), DeliveryManifest, build_pull_request(), _option_labels(), _result(), safe() (+65 more)

### Community 20 - "revision.py"
Cohesion: 0.04
Nodes (26): 6.1 Approval gates, 6.2 Refusal, retry and failure paths, 6. End-to-end workflow, 5.4 Retries and failure, 6.2.1 Review revision job (`code_change.revise`, ADR-022), Failure, retry and idempotency, JobRetryableError, CommentReader (+18 more)

### Community 21 - "Outcome"
Cohesion: 0.05
Nodes (63): 3.2 Dedupe and enqueue (one transaction), revision_id_for(), DeliveryIdReused, Outcome, PersistenceError, ReceivedDelivery, _comment_taken(), _CommentTaken (+55 more)

### Community 22 - "ProcessResult"
Cohesion: 0.05
Nodes (70): WheelVerification, ProcessResult, die(), install_hooks(), freeze_then_die(), rename(), main(), mounts() (+62 more)

### Community 23 - "DockerDependencyPreparer"
Cohesion: 0.04
Nodes (23): Container lifecycle, Dynamic dependency provisioning, Failure codes, Flow, Opaque manifests, Packages that cannot be obtained, Supply chain, DependencyBundle (+15 more)

### Community 24 - "test_pipeline_floci.py"
Cohesion: 0.04
Nodes (56): build_change_service(), docker(), Resources, KillOnFirstCall, main(), all_s3_objects(), assert_token_never_stored(), change_items() (+48 more)

### Community 25 - "CheckStatus"
Cohesion: 0.09
Nodes (80): CheckStatus, FakeRunner, _answer(), test_a_base_run_without_a_verdict_is_blocked_never_passed_or_failed(), test_a_base_tree_that_cannot_be_restored_is_blocked(), broken(), test_a_green_script_never_runs_on_the_base(), test_a_reset_that_leaves_the_tree_different_from_the_base_is_blocked_not_run() (+72 more)

### Community 26 - "agent.py"
Cohesion: 0.03
Nodes (42): _part_size(), request_bytes(), request_size(), task_message(), _without(), StoryAttachmentNote, count_tokens(), media_block() (+34 more)

### Community 27 - "publisher.py"
Cohesion: 0.05
Nodes (28): 8. GitHub integration, DeliveryError, DeliveryReceipt, DeliveryRequest, DeliveryStep, PullRequestState, GitHubTokenAuth, blob_sha() (+20 more)

### Community 28 - "run"
Cohesion: 0.05
Nodes (80): FakePort, good_capture(), make(), make_open(), run(), test_a_click_that_leaves_the_story_site_blocks_reading_until_reopened(), test_a_failed_login_is_reported_and_attempts_are_limited(), test_a_failed_navigation_leaves_the_page_untrusted() (+72 more)

### Community 29 - "httpx"
Cohesion: 0.05
Nodes (61): classify(), GitHubRateLimitedError, http_date_epoch(), RateLimit, requests_left(), retry_after_seconds(), pat_auth(), client() (+53 more)

### Community 30 - "test_proxy.py"
Cohesion: 0.05
Nodes (55): BrowserProxy, host_name_addresses(), HostAddresses, HostLookupError, main(), fake_dns(), fetch(), get() (+47 more)

### Community 31 - "BaselineError"
Cohesion: 0.06
Nodes (33): BaselineReaders, opaque_conflict(), opaque_reason(), OpaqueEntry, ProviderRepository, RepositoryBaselineReader, VerifiedBaseline, BaselineError (+25 more)

### Community 32 - "Decision"
Cohesion: 0.08
Nodes (75): Decision, ClassCounts, summarise(), Answer, red(), test_a_base_run_without_a_verdict_is_baseline_unavailable(), test_a_base_tree_that_cannot_be_restored_is_baseline_unavailable(), test_a_command_that_passes_never_runs_on_the_base() (+67 more)

### Community 33 - "Rejection"
Cohesion: 0.05
Nodes (62): Rejection, gif(), jpeg(), objstm_pdf(), pdf(), png_of_size(), webp(), zip_bomb_pdf() (+54 more)

### Community 34 - "test_execution_adapters.py"
Cohesion: 0.06
Nodes (60): blocking_reason(), python_profile(), honest_response(), bound_tests(), check(), Counting, engine_run(), FakeChecks (+52 more)

### Community 35 - "keys.py"
Cohesion: 0.06
Nodes (56): 4.3 Entities and key patterns, ReportClaim, ReportRecord, approval_delete_statements(), delete_item_permitted(), DynamoJiraReportStore, _record(), _Refused (+48 more)

### Community 36 - "test_linux_sandbox_acceptance_script.py"
Cohesion: 0.06
Nodes (61): _docker(), engine_facts(), fingerprint(), genuineness_reasons(), image_identity(), main(), _options(), Profile (+53 more)

### Community 37 - "test_outcome_classification.py"
Cohesion: 0.06
Nodes (76): _artifacts(), chk(), classify_captured(), classify_run(), _input(), _pytest_result(), rec(), _records() (+68 more)

### Community 38 - "Rig"
Cohesion: 0.05
Nodes (46): TransientStepError, recovery_for(), RetryQueue, worker_for(), Rig, automatic_rig(), failing_validation(), FailingReporter (+38 more)

### Community 39 - "Coordinator"
Cohesion: 0.05
Nodes (18): 8.5 Dead jobs: every DEAD path runs the job kind's hook, clarification_detail(), conflict_line(), _blocked_report(), ChildContext, Coordinator, parent_report_id(), ReportRetryableError (+10 more)

### Community 40 - ".build"
Cohesion: 0.04
Nodes (37): 6.4 The Deep Agent, 6.5 Model providers, 6.7 Tracing, 6. Agent orchestration, Revision slots (2026-12-08), Failure policy, Flow, Known live-provider limits (not verified live) (+29 more)

### Community 41 - "pytest"
Cohesion: 0.05
Nodes (61): discover_repository_dependencies(), _clients(), _require_floci(), test_bootstrapped_floci_stays_on_loopback_and_round_trips(), _ttl(), runtime_image(), discover_dependencies_from_files(), DirectoryBaseline (+53 more)

### Community 42 - "test_lambda_handler.py"
Cohesion: 0.09
Nodes (68): reset(), http_api_event(), body_bytes(), headers(), payload(), InMemoryWebhookRepository, call(), error_code() (+60 more)

### Community 43 - "DestinationPolicy"
Cohesion: 0.05
Nodes (47): _browser_policy(), canonical_host(), DestinationPolicy, _embedded_ipv4(), endpoint_denials(), is_private(), parse_ip(), parse_legacy_ipv4() (+39 more)

### Community 44 - "make_rig"
Cohesion: 0.06
Nodes (57): FakeReporter, make_rig(), _container(), durable(), FakePreparer, jira_reports(), kinds(), plan_with() (+49 more)

### Community 45 - "Settings"
Cohesion: 0.04
Nodes (22): Branch names, Configuration (environment contract), Local only: not settings, Repository mapping and the GitHub token, Settings you set, _configured(), _settings_for_run(), _load_settings() (+14 more)

### Community 46 - "change_store.py"
Cohesion: 0.06
Nodes (45): _approval(), _attempt(), _encode_target(), _listing(), _opt_int(), _opt_str(), _opt_uuid(), _plain() (+37 more)

### Community 47 - "DynamoSqsJobQueue"
Cohesion: 0.06
Nodes (22): decode_json(), encode_json(), encode_timestamp(), new_job(), NewJob, _code(), _Duplicate, DynamoSqsJobQueue (+14 more)

### Community 48 - "ReferenceRefusedError"
Cohesion: 0.05
Nodes (41): ReferenceDocument, ReferenceRefusedError, address_is_public(), HttpReferenceFetcher, _resolve(), _Text, fetcher(), html_to_text() (+33 more)

### Community 49 - "AwsClients"
Cohesion: 0.05
Nodes (34): 7.1 Local (development and test), 7.2 Staging and production, 7. Infrastructure, 2.1 Webhook Lambda (`ingress`), 8.2 Flows, AWS services (DynamoDB, SQS, S3), credentials_are_dummy(), _default_store() (+26 more)

### Community 50 - "workflow.py"
Cohesion: 0.06
Nodes (54): 7.4.7 Tests are opt-in, Do the role and description reach the agent?, MultiRepoBrief, StoryContext, _attachments_text(), _browser_block(), implementation_system(), implementation_task() (+46 more)

### Community 51 - "browser/adapter.py"
Cohesion: 0.05
Nodes (23): 17. Slice 4: credentials, screenshots the model can see, browser evidence (implemented), Credential, CredentialError, CredentialStore, _host(), _parse(), _ports(), _text() (+15 more)

### Community 52 - "test_login_adapter.py"
Cohesion: 0.08
Nodes (65): BrowserToolError, b64(), BrokenArtifacts, corrupted(), FakeSession, new_scope(), opened(), Opened (+57 more)

### Community 53 - "RepositoryProfile"
Cohesion: 0.05
Nodes (50): Tests are opt-in (2026-12-11, replaces the 2026-12-09 task options), Behaviour before this ADR (C2), When it runs, WorkflowPreconditionError, ProfileReader, RepositoryProfile, builtin_profile(), builtin_profile_document() (+42 more)

### Community 54 - "test_baseline_reader.py"
Cohesion: 0.08
Nodes (60): blob_bytes(), commit(), git(), reader_rig(), ReaderRig, add_member(), run(), copy_all() (+52 more)

### Community 55 - "test_session.py"
Cohesion: 0.07
Nodes (58): BrowserLimits, test_a_network_listing_failure_fails_the_session_closed(), test_deeply_nested_runner_output_is_an_invalid_response_not_a_crash(), test_every_docker_network_gateway_and_the_owner_cidrs_reach_the_proxy(), test_more_than_the_inspect_chunk_of_networks_is_covered_and_a_huge_count_fails(), test_session_ids_are_96_bits_and_tmpfs_is_nodev(), test_the_session_passes_only_this_jobs_targets_to_the_proxy_container(), test_a_cleanup_that_raises_is_logged_by_type_and_still_removes_the_network() (+50 more)

### Community 56 - "test_slice5_security_fixes.py"
Cohesion: 0.05
Nodes (48): 14. Slice 2: the browser runtime (implemented and verified on real Docker), driver(), code_of(), decide(), driver_with_context(), entry(), FakeGuard, hop() (+40 more)

### Community 57 - "ArtifactScope"
Cohesion: 0.08
Nodes (41): ArtifactScope, ArtifactService, artifacts(), _att(), _Broken, _collector(), _issue(), _Reader (+33 more)

### Community 58 - "test_browser_e2e_local.py"
Cohesion: 0.09
Nodes (46): tools(), evidence_context(), framed(), non_get(), _nothing_left_behind(), _requirements(), rig_with(), run_agent() (+38 more)

### Community 59 - "test_source_coverage.py"
Cohesion: 0.08
Nodes (54): runs_tests(), work_tree_edited(), answer(), on_run(), run(), run_cli(), failing(), outcome_for() (+46 more)

### Community 60 - "source_coverage.py"
Cohesion: 0.05
Nodes (40): _aliases(), _argument(), _checked(), _dotted(), _hides_failure(), _ignored(), _literal(), _may_not_pass() (+32 more)

### Community 61 - "test_dead_jobs.py"
Cohesion: 0.06
Nodes (33): 5.6 Job kinds, AttemptRecovery, _uuid(), intake_report_id(), _not_started(), attempt_in(), dead(), durable_intake() (+25 more)

### Community 62 - "PlaywrightDriver"
Cohesion: 0.06
Nodes (10): _host_of(), log(), _origin_of(), _origin_path(), PlaywrightDriver, _port_of(), _request_target(), RunnerError (+2 more)

### Community 63 - "ChangeConflictError"
Cohesion: 0.06
Nodes (31): 5.1 Unit of work, ChangeConflictError, ConcurrentModificationError, _attempt_refused(), failure(), DynamoChangeStore, _set_optional(), _write_attempt_fields() (+23 more)

### Community 64 - "test_multirepo.py"
Cohesion: 0.09
Nodes (48): ArtifactKind, artifact_service(), AttemptChanges, begin(), by_key(), complete_with_report(), entry(), expired() (+40 more)

### Community 65 - "test_credentials.py"
Cohesion: 0.10
Nodes (59): load_credentials(), code_of(), doc(), entry(), load_doc(), test_a_directory_instead_of_a_file_is_refused(), test_a_duplicate_host_inside_one_entry_is_refused(), test_a_fifo_is_not_a_regular_file() (+51 more)

### Community 66 - "AttemptStatus"
Cohesion: 0.09
Nodes (49): AttemptStatus, _patch_baseline_files(), _java_rig(), test_a_maven_project_discovers_and_prepares_its_bundle_without_any_task_option(), test_an_unsupported_java_project_is_blocked_before_any_agent_work(), _node_rig(), _plan(), _sandbox_commands() (+41 more)

### Community 67 - "publish_rig"
Cohesion: 0.08
Nodes (54): BaselineEntry, DeliveryTarget, Fault, publish_rig(), test_an_open_pull_request_at_another_commit_is_never_taken_over(), test_the_default_branch_is_never_written_even_if_it_looks_like_ours(), base_request(), NoNetwork (+46 more)

### Community 68 - "ImplementationPlan"
Cohesion: 0.05
Nodes (30): 4.7 Checkpoints and S3 offload, 9.4 Configuration (approved), Compatibility test, AgentRunUsage, ImplementationPlan, ImplementationReport, PlannedChange, Agent (+22 more)

### Community 69 - "S3ArtifactStore"
Cohesion: 0.06
Nodes (27): S3ArtifactStore, S3StorageError, aws(), backdoor(), bucket(), _keys(), store(), test_a_missing_bucket_maps_to_a_fixed_storage_error() (+19 more)

### Community 70 - "node_project.py"
Cohesion: 0.07
Nodes (52): _bound(), _check_engines(), detect_node_project(), has_check_script(), install_script_names(), _json_object(), _lower(), _names() (+44 more)

### Community 71 - "browser/test_evidence.py"
Cohesion: 0.08
Nodes (51): _check_pixel_stream(), _check_png(), _chunk_length_ok(), EvidenceStoreError, _one_line(), safe_page_url(), safe_title(), ScreenshotInvalidError (+43 more)

### Community 72 - "ParentStatus"
Cohesion: 0.10
Nodes (31): ParentStatus, _child(), _child_values(), DynamoMultiRepoStore, _in(), _opt_str(), _parent(), _Refused (+23 more)

### Community 73 - "StepResult"
Cohesion: 0.07
Nodes (13): 6.1 LangGraph workflow graph, Nodes, _out(), checked_thread_id(), GateState, StepResult, WorkflowSteps, after() (+5 more)

### Community 74 - "redaction.py"
Cohesion: 0.06
Nodes (39): A repository that is already red (baseline attribution), Allowed commands, Dependency preparation (ADR-010), Documentation research (harness side), Execution image, Pytest plugins and validation outcomes, Python execution and documentation research, Sandbox (+31 more)

### Community 75 - "eligibility.py"
Cohesion: 0.05
Nodes (33): 7.4.2 Outcomes and aggregation, TaskOptions, add(), _options_line(), _argv_sha256(), delivery_refusals(), evidence_unbound(), evidence_unverified() (+25 more)

### Community 76 - "json"
Cohesion: 0.06
Nodes (39): decode_inputs(), redact_sensitive(), _scrub(), test_a_token_in_any_logged_value_is_masked(), allowed(), run_prepare(), setting_names(), statements() (+31 more)

### Community 77 - "test_preflight.py"
Cohesion: 0.06
Nodes (40): plan_dependencies(), Preflight, preflight_repositories(), problem_line(), _safe_text(), _short(), _clean_ref(), DeclarationError (+32 more)

### Community 78 - "receive.py"
Cohesion: 0.07
Nodes (37): 3.1 Webhook verification (Lambda), adf_text(), _Comment, comment_content_sha256(), comment_event(), _CommentAuthor, CommentEvent, _CommentEvent (+29 more)

### Community 79 - "test_token.py"
Cohesion: 0.06
Nodes (26): _document(), run_github(), _text(), _verify(), SubprocessSpawner, GitHubAuthError, rate_limited(), GitHubAccessVerifier (+18 more)

### Community 80 - "operations.py"
Cohesion: 0.06
Nodes (25): 2.3 Configuration loading, 2. Composition, 6.3 Approvals, _actor(), add_parsers(), _approver(), ApproverIdentityError, _changes() (+17 more)

### Community 81 - "artifacts/models.py"
Cohesion: 0.06
Nodes (23): ArtifactError, ArtifactIntegrityError, ArtifactNotFoundError, ArtifactRedactionError, ArtifactTooLargeError, prepare_for_storage(), decode_meta(), _mapped() (+15 more)

### Community 82 - "test_operations.py"
Cohesion: 0.08
Nodes (29): FakeChanges, FakeQueue, FakeStores, local(), run(), _Sts, test_a_decision_wakes_the_workflow_through_the_dynamodb_job_queue(), test_a_reason_that_is_empty_multi_line_or_too_long_is_refused() (+21 more)

### Community 83 - "test_dependency_inventory.py"
Cohesion: 0.09
Nodes (51): _codes(), _config(), _dump(), _lock(), _manifest(), scan(), test_a_truncated_scan_never_claims_absence(), test_absent_manifest_is_explicit() (+43 more)

### Community 84 - "MetadataVerifier"
Cohesion: 0.07
Nodes (31): corporate_ca_certificates(), attested_files(), _https_fetch(), _is_tls_failure(), MetadataVerifier, published_hashes(), trust_context(), fetcher() (+23 more)

### Community 85 - "test_pytest_env.py"
Cohesion: 0.08
Nodes (40): 7.4.1 Pytest plugins, _bundled_plugins(), _pytest11(), pytest_env(), _release(), _repository_mentions(), container_env(), launcher_argv() (+32 more)

### Community 86 - "test_java_image.py"
Cohesion: 0.07
Nodes (42): _load(), load_java_release_manifest(), _no_duplicates(), _dockerfile(), _inspect(), _manifests(), Probe, _prod() (+34 more)

### Community 87 - "fake_github.py"
Cohesion: 0.05
Nodes (23): GitHubRequestBudgetError, _int_header(), job_grants(), response_message(), _body(), _error(), _forbidden(), _grant_page() (+15 more)

### Community 88 - "test_browser_e2e_offline.py"
Cohesion: 0.09
Nodes (35): anthropic_over_fake_http(), image_sha(), passwords(), scope_of(), status(), store(), test_a_cancellation_mid_phase_closes_the_session(), test_a_model_failure_mid_phase_closes_the_session_and_fails_the_attempt() (+27 more)

### Community 89 - "MavenProjectFiles"
Cohesion: 0.07
Nodes (30): decode_inputs(), encode_inputs(), MavenDependencyToolchain, MavenPreparer, project_digest(), MavenProjectFiles, _listing(), prepared() (+22 more)

### Community 90 - "test_lambda_package.py"
Cohesion: 0.07
Nodes (36): application_files(), archive_contents(), build_package(), check_no_secret_names(), collect_site_files(), _install_dependencies(), main(), module_closure() (+28 more)

### Community 91 - "browser_tools.py"
Cohesion: 0.07
Nodes (38): 15. Slice 3: agent tools, Story targets and worker wiring (implemented), 7. Agent tools (smallest surface), allowed_origins(), build_browser_tools(), browser_click(), browser_console(), render(), lines() (+30 more)

### Community 92 - "re"
Cohesion: 0.05
Nodes (31): _as_list(), _requirements(), test_the_function_environment_passes_every_lambda_setting_it_needs(), test_the_webhook_secret_comes_from_secrets_manager_only(), test_terraform_decodes_the_same_schema_files(), test_java_is_optional_and_off_by_default(), test_java_settings_are_set_only_when_java_is_enabled(), test_node_is_optional_and_off_by_default() (+23 more)

### Community 93 - "test_review_fixes.py"
Cohesion: 0.07
Nodes (34): _body_length(), parse_request(), SecretPort, artifacts(), big(), Captures, chunk(), crafted_png() (+26 more)

### Community 94 - "ArtifactMeta"
Cohesion: 0.08
Nodes (8): ArtifactMeta, ArtifactStore, _prefix(), S3Backdoor, TestS3StoreContract, ArtifactBackdoor, ArtifactStoreContract, FailingArtifacts

### Community 95 - "test_maven_dependency_preparer.py"
Cohesion: 0.09
Nodes (39): project_request(), project_request(), classify_maven_failure(), maven_settings_xml(), classify_npm_failure(), _tree_digest(), mounts(), FakeDocker (+31 more)

### Community 96 - "ApprovalGate"
Cohesion: 0.08
Nodes (29): InvalidTransitionError, ApprovalDecision, ApprovalGate, test_agent_loop_counters_and_repair_evidence_round_trip(), attempt(), test_a_rejection_may_carry_a_bounded_single_line_reason(), test_a_repair_records_its_evidence_and_later_transitions_keep_it(), test_a_working_attempt_may_end_blocked_and_blocked_is_terminal() (+21 more)

### Community 97 - "AttachmentCollector"
Cohesion: 0.06
Nodes (24): ADR-017: Jira Story attachments as multimodal agent input, Alternatives rejected, Consequences, Context, Decision, ScopedArtifacts, AttachmentBundle, AttachmentCollector (+16 more)

### Community 98 - "test_llm_provider.py"
Cohesion: 0.08
Nodes (31): _build(), build_chat_model(), _floci_bedrock(), bedrock(), floci_bedrock(), s(), test_an_empty_bedrock_endpoint_means_real_bedrock(), test_anthropic_builds_the_claude_api_model_without_a_network_call() (+23 more)

### Community 99 - "pipeline.py"
Cohesion: 0.09
Nodes (27): AcceptanceCommandError, AcceptanceError, CommandResult, GitInfo, checkbox_state(), document_hashes(), _block(), _cases() (+19 more)

### Community 100 - "attachments.py"
Cohesion: 0.07
Nodes (29): media_tokens(), Budget, Candidate, check_content(), check_metadata(), context_budget_reason(), _dictionary_top_level(), estimated_tokens() (+21 more)

### Community 101 - "LocalFilesystemArtifactStore"
Cohesion: 0.08
Nodes (22): ArtifactStorageError, encode_meta(), _permanent_read_error(), LocalFilesystemArtifactStore, _read_file(), _write_new(), artifacts(), artifacts() (+14 more)

### Community 102 - "test_node_image.py"
Cohesion: 0.08
Nodes (35): _dockerfile(), _fresh_manifest_cache(), _inspect(), _manifests(), Probe, _prod(), _s(), _start() (+27 more)

### Community 103 - "delivered"
Cohesion: 0.10
Nodes (39): delivered(), test_a_blocked_revision_leaves_the_pull_request_untouched_and_spends_no_repair(), test_a_closed_or_merged_pull_request_is_refused(), test_a_comment_whose_author_differs_from_the_signed_event_is_refused(), test_a_crash_after_the_attempt_started_resumes_it_and_never_starts_another(), test_a_dead_job_after_the_attempt_started_ends_and_reports_it(), test_a_deleted_or_invisible_comment_is_refused(), test_a_duplicate_job_for_a_finished_revision_changes_nothing() (+31 more)

### Community 104 - "BrowserSession"
Cohesion: 0.16
Nodes (40): BrowserCommandError, BrowserSession, connect_via_proxy(), exec_in(), _hits(), _login(), proxy_log(), test_a_browser_crash_is_reported_and_cleaned_up() (+32 more)

### Community 105 - "make_client"
Cohesion: 0.09
Nodes (30): make_client(), _get(), test_backoff_is_capped(), test_connection_error_retried_then_unavailable(), test_logs_never_contain_secrets(), test_malformed_json(), test_non_json_content_type_rejected(), test_non_object_json_rejected() (+22 more)

### Community 106 - "MemoryChangeStore"
Cohesion: 0.06
Nodes (14): AttemptListing, MemoryChangeStore, MemoryChangeUow, _State, assigned(), LosingRaces, lost(), Sleeps (+6 more)

### Community 107 - "test_result_capture.py"
Cohesion: 0.10
Nodes (41): extract_frame(), output(), _remove_frames(), _strip_partial_header(), node_hash(), _base(), _focus(), _node() (+33 more)

### Community 108 - "test_dependency_selection.py"
Cohesion: 0.11
Nodes (42): discover(), _names(), _refused(), test_a_conflict_between_requirements_and_pyproject_groups_surfaces(), test_a_dependency_bearing_or_unparseable_setup_cfg_alone_blocks(), test_a_dev_only_requirements_file_keeps_the_pyproject_selection(), test_a_hostile_setup_cfg_line_is_parsed_in_linear_time(), test_a_huge_dotted_key_is_refused_quickly() (+34 more)

### Community 109 - "Architecture decisions (owner-approved 2026-11-25)"
Cohesion: 0.04
Nodes (47): Architecture (fixed), Browser targets, Code graph, Engineering, Security invariants, Amendments (2026-11-25, owner-approved), Architecture decisions (owner-approved 2026-11-25), Execution sandbox acceptance (2026-12-09) (+39 more)

### Community 110 - "JiraIssue"
Cohesion: 0.08
Nodes (16): JiraAttachment, JiraCommentList, JiraCustomField, JiraIssue, JiraProject, JiraRichText, JiraUser, _Model (+8 more)

### Community 111 - "lambda_handler.py"
Cohesion: 0.07
Nodes (25): 1.1 Package tree, 1.2 Entry points, 1. Repository and module architecture, ADR-016: Native Lambda webhook ingress behind an API Gateway HTTP API, Consequences, Context, Decision, Rejected alternatives (+17 more)

### Community 112 - "env_contract.py"
Cohesion: 0.09
Nodes (21): main(), DotenvFile, empty_is_unset_keys(), Entry, _env_name(), EnvFileError, forbidden_when_deployed(), _markers() (+13 more)

### Community 113 - "test_workspace_reaper.py"
Cohesion: 0.11
Nodes (28): JobLease, Attempts, Clock, Docker, home(), Leases, Ownership, runtime() (+20 more)

### Community 114 - "test_queue_stubbed.py"
Cohesion: 0.14
Nodes (38): serialize_item(), claimed(), _client(), condition_failed(), FixedClock, job_item(), message(), receive() (+30 more)

### Community 115 - "test_collector_hardening.py"
Cohesion: 0.14
Nodes (32): artifacts(), att(), collector(), issue(), limits(), manifest(), Reader, reasons() (+24 more)

### Community 116 - "browser_proxy.py"
Cohesion: 0.07
Nodes (19): _close(), close_response_head(), default_gateways(), _Flow, forward_head(), is_upgrade(), log(), _pipe() (+11 more)

### Community 117 - "test_reference_hosts.py"
Cohesion: 0.09
Nodes (33): host_allowed(), _hosts(), load_reference_sources(), normalize_host(), ReferenceSources, test_compose_pins_the_console_to_loopback(), hop(), _public() (+25 more)

### Community 118 - "aws_lambda_function.webhook"
Cohesion: 0.09
Nodes (43): aws_apigatewayv2_api.webhook, aws_apigatewayv2_integration.webhook, aws_apigatewayv2_route.jira, aws_apigatewayv2_stage.default, aws_cloudwatch_log_group.function, aws_iam_role_policy.webhook, aws_iam_role_policy.webhook_secret, aws_iam_role.webhook (+35 more)

### Community 119 - "test_revision_slots.py"
Cohesion: 0.11
Nodes (32): before_start(), _overlapped(), _set(), test_a_change_before_the_agent_starts_runs_no_model_and_spends_no_slot(), test_a_crash_before_the_record_names_its_attempt_adopts_that_attempt(), test_a_dead_job_before_the_agent_releases_the_reservation_once(), test_a_duplicate_job_of_a_refused_revision_changes_nothing(), test_a_failed_attempt_whose_report_was_lost_is_reported_on_resume() (+24 more)

### Community 120 - "test_slice4_config.py"
Cohesion: 0.10
Nodes (29): build_browser_provider(), settings(), test_a_deployment_that_configured_no_browser_image_starts_without_a_browser(), test_an_issue_without_a_website_never_needs_the_browser_image(), test_the_browser_is_on_by_default(), clean_environment(), settings(), test_a_credentials_file_with_wrong_permissions_stops_start_up() (+21 more)

### Community 121 - "ManifestError"
Cohesion: 0.09
Nodes (28): ErrorCode, redact(), load_release_manifest(), ManifestError, gone(), test_the_committed_browser_manifest_is_valid_digest_pinned_and_matches_the_client(), test_the_committed_manifest_is_valid_and_digest_pinned(), gone() (+20 more)

### Community 122 - "test_java_coverage.py"
Cohesion: 0.11
Nodes (32): classify(), evaluate(), _listed(), mentions(), needs_test_sources(), _paths(), _record(), sources() (+24 more)

### Community 123 - "BudgetGuard"
Cohesion: 0.08
Nodes (18): 6.6 Cost ledger and budget, Capture, Persistence and idempotency, Runaway-cost guards (any model), BudgetExceededError, BudgetGuard, extract_usage(), _int() (+10 more)

### Community 124 - "LlmCallRecord"
Cohesion: 0.09
Nodes (20): CostQuery, CostRow, _line(), session_summary(), task_report(), Totals, totals(), LlmCallRecord (+12 more)

### Community 125 - "test_result_capture_fix_wave2.py"
Cohesion: 0.12
Nodes (35): _baseline(), _collect(), _extract(), _partial(), test_a_baseline_with_collection_errors_keeps_the_files_that_collected(), test_a_change_that_repairs_a_collection_error_passes(), test_a_changed_plugin_file_or_an_incomplete_plugin_list_forces_the_check(), test_a_config_file_or_rootdir_that_differs_from_the_baselines_forces_the_check() (+27 more)

### Community 126 - "org.junit.jupiter.api.Test"
Cohesion: 0.06
Nodes (14): Calculator, CalculatorTest, Calculator, CalculatorTest, Calculator, CalculatorTest, Calculator, CalculatorTest (+6 more)

### Community 127 - "LimitBreach"
Cohesion: 0.08
Nodes (11): LimitBreach, WorkspaceMonitor, test_a_failing_kill_still_stops_the_phase(), test_a_phase_that_finishes_cleanly_returns_its_result(), test_low_free_space_stops_only_the_growing_workspace(), monitor(), test_low_free_space_without_a_growing_workspace_stops_nobody(), test_one_floor_stop_at_a_time_until_its_workspace_is_destroyed() (+3 more)

### Community 128 - "DynamoRepositoryMappingStore"
Cohesion: 0.12
Nodes (21): _run(), run_mappings(), RepositoryMapping, DynamoRepositoryMappingStore, MappingExistsError, _MappingKey, MappingNotFoundError, _now() (+13 more)

### Community 129 - "run_launcher"
Cohesion: 0.15
Nodes (37): LauncherRun, run_launcher(), frame_of(), test_a_collect_only_configuration_executes_nothing(), test_a_fabricated_summary_after_the_session_is_ignored(), test_a_hookwrapper_rewriting_reports_is_a_known_forgery(), test_a_large_output_cannot_push_the_frame_away(), test_a_test_error_is_recorded_as_error() (+29 more)

### Community 130 - "FakeDriver"
Cohesion: 0.14
Nodes (26): FakeDriver, one(), req(), run(), test_bad_arguments(), test_bad_ids_are_invalid_request_with_null_id(), test_close_ends_the_loop_and_later_requests_are_not_answered(), test_driver_errors_keep_their_code() (+18 more)

### Community 131 - "ChildStatus"
Cohesion: 0.11
Nodes (36): 11.5 Multi-repository parent and child, MultiRepoBlockedError, ChildStatus, declare(), ScriptedAccess, finish(), live_coordinator(), make() (+28 more)

### Community 132 - "test_stored_target.py"
Cohesion: 0.08
Nodes (22): sha256_hex(), store_model(), StoredArtifact, ArtifactIntegrityError, WorkflowError, test_a_real_looking_key_in_a_plan_is_stored_unchanged_by_owner_decision(), test_a_manifest_naming_a_report_that_did_not_pass_never_publishes(), RefusingPublisher (+14 more)

### Community 133 - "test_portable_paths.py"
Cohesion: 0.11
Nodes (31): find_repository_root(), ensure_private_root(), _refuse(), storage_root_diagnostic(), checkout(), make_checkout(), notes(), settings() (+23 more)

### Community 135 - "PriceTable"
Cohesion: 0.09
Nodes (15): bedrock_base_model(), CallCost, _from_doc(), ModelPricing, PriceTable, Rates, _rates(), TokenUsage (+7 more)

### Community 136 - "test_costs.py"
Cohesion: 0.11
Nodes (23): AcceptingStore, anthropic_message(), _error_response(), handler(), MemoryQuery, MemoryStore, result(), _scenario() (+15 more)

### Community 137 - "aws_local_test.py"
Cohesion: 0.11
Nodes (19): check(), check_instance(), check_resources(), check_sandbox(), check_webhook_to_worker(), post(), check_worker(), Instance (+11 more)

### Community 138 - "test_publisher_revision.py"
Cohesion: 0.11
Nodes (26): DeliveryOutcome, PublishRig, test_a_branch_of_any_format_is_delivered_retried_and_revised(), commits(), settings(), test_an_invalid_identity_email_is_refused_without_echoing_it(), test_an_unusable_identity_name_is_refused(), test_first_delivery_and_revision_commit_as_the_configured_identity() (+18 more)

### Community 139 - "test_maven_project.py"
Cohesion: 0.13
Nodes (31): _check_well_formed(), _declares_build_extensions(), detect_maven_project(), MavenProject, _pom_paths(), _refuse(), _too_large(), refused() (+23 more)

### Community 141 - "test_java_checks_docker.py"
Cohesion: 0.16
Nodes (31): _aica(), aica_before(), _check(), _codes(), _command(), _docker(), docker_ready(), _exec() (+23 more)

### Community 142 - "test_node_dependency_bundle_docker.py"
Cohesion: 0.10
Nodes (18): encode_inputs(), _names(), NodeDependencyToolchain, NodePreparer, NodeLock, _ok(), prepared(), preparer() (+10 more)

### Community 143 - "test_usage_dynamo.py"
Cohesion: 0.10
Nodes (19): AttemptPointers, _AlreadyRecorded, DynamoUsageStore, test_the_pointer_cache_is_bounded(), all_items(), call(), count_calls(), ledger() (+11 more)

### Community 144 - "test_login_runner.py"
Cohesion: 0.08
Nodes (21): granted(), post(), PostRoute, test_a_route_decision_that_raises_is_a_refusal_never_a_hang(), test_a_valid_login_reaches_the_driver_with_the_default_timeout(), test_credentials_are_scrubbed_from_every_output_the_page_can_influence(), test_get_and_head_still_work_while_a_grant_is_open(), test_login_arguments_are_validated_and_errors_never_echo_values() (+13 more)

### Community 145 - "test_makefile.py"
Cohesion: 0.13
Nodes (30): _cli(), _parsed(), _phony(), _recipe(), _repo_make(), _targets(), test_acceptance_cleans_up_on_any_exit(), test_approval_key_prints_a_new_key_and_writes_nothing() (+22 more)

### Community 146 - "DurableJiraReporter"
Cohesion: 0.08
Nodes (4): 5.7 Dead hooks and maintenance, DurableJiraReporter, JiraReportStore, _Missing

### Community 147 - "_Scanner"
Cohesion: 0.10
Nodes (9): ExcludedPath, _join(), _manifest_root(), _manifest_type(), _parent(), _safe_name(), _Scanner, words() (+1 more)

### Community 148 - "score.py"
Cohesion: 0.13
Nodes (27): _junit(), _terraform(), GateResult, GateSpec, blocked(), Case, _file_of(), _junit_gate() (+19 more)

### Community 149 - "test_delivery_eligibility.py"
Cohesion: 0.14
Nodes (28): CommandSpec, Indexing, Limits, _Strict, _evidence(), passed(), baseline(), refusals() (+20 more)

### Community 150 - "test_resolver_tls_docker.py"
Cohesion: 0.09
Nodes (17): _drain(), _feed(), EgressViaTestNetwork, Index, Pki, _preparer(), RecordingRunner, _request() (+9 more)

### Community 151 - "test_java_image_docker.py"
Cohesion: 0.09
Nodes (24): check_image_present(), _image_missing(), _docker(), docker_ready(), _exec(), sandbox(), test_a_python_image_is_never_taken_for_the_java_image(), test_the_container_environment_is_the_toolchain_environment() (+16 more)

### Community 152 - "unit/test_composition.py"
Cohesion: 0.09
Nodes (19): describe(), floci_settings(), stub_tables(), test_a_failing_workspace_reaper_does_not_abort_worker_startup(), test_intake_builds_the_dynamodb_webhook_repository_and_no_sqs_or_s3_client(), test_startup_warns_when_automatic_mode_cannot_approve_final(), test_the_jira_reader_fetches_the_task_options_field_when_configured(), test_the_resume_handler_reports_through_the_cleanup_step_and_knows_the_coordinator() (+11 more)

### Community 153 - "mapper.py"
Cohesion: 0.12
Nodes (29): _custom_field(), _is_option(), map_attachments(), map_issue(), map_project(), map_user(), _name(), parse_timestamp() (+21 more)

### Community 154 - "recorded_prs"
Cohesion: 0.11
Nodes (24): draft_pr_lines(), final_lines(), Plan, recorded_prs(), RecordedPr, _run(), Snapshot, summary() (+16 more)

### Community 155 - "jira/errors.py"
Cohesion: 0.12
Nodes (15): JiraAuthenticationError, JiraIntegrationError, JiraIssueNotFoundError, JiraPermissionError, JiraRateLimitError, JiraResponseError, JiraServiceUnavailableError, JiraTimeoutError (+7 more)

### Community 156 - "test_branch_format.py"
Cohesion: 0.11
Nodes (25): branch_name(), checked_branch_format(), _fill(), is_delivery_branch(), _valid_ref(), valid_default_branch(), name(), settings() (+17 more)

### Community 157 - "json_response"
Cohesion: 0.15
Nodes (30): comment_payload(), comments_page(), json_response(), user(), _reader(), test_bad_comment_page_shape(), test_comment_total_cap_marks_truncation(), handler() (+22 more)

### Community 158 - "test_execution_image.py"
Cohesion: 0.11
Nodes (24): _dockerfile(), FakeDocker, LabelledDocker, launcher_protocol(), _run(), test_an_image_built_before_the_result_protocol_is_outdated_and_rebuilt(), test_an_image_with_the_current_protocol_is_present_and_not_rebuilt(), test_build_context_is_only_dockerfile_and_requirements() (+16 more)

### Community 159 - "test_engine_fix_wave.py"
Cohesion: 0.15
Nodes (28): _hiding(), test_a_change_that_repairs_a_baseline_collection_error_passes(), answer(), test_a_hook_added_to_a_helper_module_is_compared_with_the_baseline(), test_a_module_named_in_pytest_plugins_is_compared_with_the_baseline(), test_a_plain_source_change_still_needs_no_baseline(), _cmd(), collect() (+20 more)

### Community 160 - "CommentJira"
Cohesion: 0.15
Nodes (26): marker(), report_text(), ReportState, test_a_stale_claim_is_recovered_once_and_concurrent_claims_get_one_winner(), CommentJira, Rig, test_a_200_posts_once_with_the_marker_and_settles_posted(), test_a_429_waits_retry_after_then_posts_after_checking_for_the_marker() (+18 more)

### Community 161 - "test_image_identity.py"
Cohesion: 0.09
Nodes (21): _has_digest(), image_identity_state(), _parse(), Docker, _settings(), test_a_different_image_id_is_a_mismatch(), test_a_digest_reference_must_be_among_the_local_image_repo_digests(), test_a_matching_image_id_is_verified_by_inspecting_the_id_itself() (+13 more)

### Community 162 - "dynamo.py"
Cohesion: 0.09
Nodes (14): _empty_bucket(), pytest_collection_modifyitems(), resources(), pytest_collection_modifyitems(), jobs(), app_table(), create_job_queues(), create_table() (+6 more)

### Community 163 - "test_delivery_evidence.py"
Cohesion: 0.14
Nodes (27): captured(), answer(), honest(), automatic(), awaiting_final(), forge(), kinds(), _legacy() (+19 more)

### Community 164 - "test_workspace_limits.py"
Cohesion: 0.11
Nodes (24): _open_fds(), _sandbox(), _swap_on_open(), test_a_crash_mid_write_leaves_no_partial_file(), test_a_directory_replaced_by_a_file_mid_scan_is_skipped(), test_a_directory_swapped_for_a_symlink_mid_scan_is_never_followed(), test_a_failed_delete_is_quarantined_and_never_reported_clean(), test_a_post_command_breach_refuses_every_later_command() (+16 more)

### Community 165 - "test_commit_subject.py"
Cohesion: 0.09
Nodes (23): Commit subject says what changed (2026-12-15), commit_message(), commit_subject(), _described(), _fallback(), _one_line(), pull_request_title(), _message() (+15 more)

### Community 166 - "aws/outputs.tf"
Cohesion: 0.10
Nodes (32): aws_cloudwatch_log_group.worker, aws_cloudwatch_metric_alarm.jobs_dlq, aws_dynamodb_table.this, aws_iam_role_policy.worker, aws_s3_bucket_lifecycle_configuration.this, aws_s3_bucket_public_access_block.this, aws_s3_bucket_server_side_encryption_configuration.this, aws_s3_bucket.this (+24 more)

### Community 167 - "test_bedrock_proxy.py"
Cohesion: 0.08
Nodes (15): main(), UsageTracker, build_price_table(), build_reference_tools(), usage_tracker(), _docker(), _image(), Proxy (+7 more)

### Community 168 - "test_resolver_tls.py"
Cohesion: 0.13
Nodes (25): classify_resolver_failure(), ca_file(), _env(), FakeDocker, _mounts(), _pem_certificate(), _preparer(), _req() (+17 more)

### Community 169 - "MemStore"
Cohesion: 0.08
Nodes (4): HandlerChanges, MemStore, Paused, target_of()

### Community 170 - "test_settings.py"
Cohesion: 0.13
Nodes (28): s(), test_a_deployed_worker_or_cli_loads_without_the_webhook_keys(), test_a_shells_aws_variables_never_configure_the_application(), test_aws_defaults_name_the_local_resources(), test_aws_resource_names_are_validated(), test_configured_github_outside_development_and_test_requires_a_manual_final_gate(), test_cost_settings_are_read_from_the_environment(), test_cost_settings_default_to_the_documented_values() (+20 more)

### Community 171 - "browser/runner.py"
Cohesion: 0.09
Nodes (19): _changes_state(), _cookie_domain_matches(), _error(), _fixed_point(), _handle(), _key_names(), _line(), _LoginGrant (+11 more)

### Community 172 - "test_revision_dynamo.py"
Cohesion: 0.13
Nodes (17): predecessors(), DynamoRevisionStore, _SlotRefused, items(), record(), repo(), slot(), test_a_concurrent_release_and_start_have_exactly_one_winner() (+9 more)

### Community 173 - "reaper.py"
Cohesion: 0.10
Nodes (14): AttemptGetter, AttemptStatusReader, Clock, decide(), Evidence, LeaseState, OwnerState, quarantine_removable() (+6 more)

### Community 174 - "test_browser_release.py"
Cohesion: 0.17
Nodes (23): load_browser_release_manifest(), _fresh_cache(), _image_of(), _manifest(), Probe, _settings(), _start(), test_a_local_image_that_is_not_the_approved_artifact_is_refused() (+15 more)

### Community 175 - "test_blocked_validation.py"
Cohesion: 0.14
Nodes (21): assert_blocked_without_delivery(), bad(), FailingAfterImplementation, implement(), kinds(), on_test(), run(), rig_with() (+13 more)

### Community 176 - "test_graphify_hook.py"
Cohesion: 0.20
Nodes (22): repo(), Repo, runs(), test_added_renamed_and_deleted_files_are_reflected(), test_check_fails_when_graphify_fails(), test_check_passes_when_fresh_and_fails_when_stale(), test_commit_all_flag_includes_the_refreshed_graph(), test_commit_without_source_changes_does_not_rebuild() (+14 more)

### Community 177 - "test_jira_webhook_simulator.py"
Cohesion: 0.16
Nodes (20): fetch_issue(), main(), _issue(), _settings(), test_a_summary_the_worker_would_block_is_refused_before_sending(), test_an_unreadable_mapping_table_sends_nothing(), test_bad_key_or_remote_url_is_refused(), test_dry_run_sends_nothing() (+12 more)

### Community 178 - "issues.py"
Cohesion: 0.09
Nodes (12): run(), JiraInvalidIssueReferenceError, JiraComment, JiraCloudIssueReader, fetch(), comment_page_items(), _internal_note(), map_comment() (+4 more)

### Community 179 - "jira.py"
Cohesion: 0.12
Nodes (17): signature(), VerificationResult, JiraCloudSignatureVerifier, sign(), test_altered_body_mismatch(), test_malformed_signature(), test_missing_signature(), test_rejects_short_secret() (+9 more)

### Community 180 - "test_model_fallback.py"
Cohesion: 0.14
Nodes (19): tool(), build_fallback_model(), answer(), down(), note(), plan_answer(), provider(), respond() (+11 more)

### Community 181 - "test_checkpointer_dynamo.py"
Cohesion: 0.12
Nodes (11): _blob_graph(), BlobState, _config(), env(), Env, _payload(), test_checkpoints_expire_after_the_configured_retention(), test_floci_enforces_the_dynamodb_item_size_limit() (+3 more)

### Community 182 - "main.py"
Cohesion: 0.09
Nodes (14): add_acceptance_parser(), add_github_parser(), build_parser(), main(), add_mappings_parser(), AppError, run(), _report() (+6 more)

### Community 183 - "test_story_and_reporting.py"
Cohesion: 0.12
Nodes (19): _adf(), _classify(), CommentStatus, ReportOutcome, _retry_after(), reporter(), test_a_permanent_comment_failure_is_reported_as_permanent(), test_a_retryable_comment_failure_is_reported_as_failed_not_raised() (+11 more)

### Community 184 - "FakeContext"
Cohesion: 0.08
Nodes (6): FakeBrowser, FakeContext, _Loc, __aenter__(), _targets(), test_a_second_submit_url_with_another_or_state_changing_query_is_refused()

### Community 185 - "acca_pytest_launcher.py"
Cohesion: 0.10
Nodes (13): encode_frame(), _fail(), _final(), id_hash(), id_key(), ids_digest(), _inside(), main() (+5 more)

### Community 186 - "test_env_scripts.py"
Cohesion: 0.23
Nodes (25): assert_no_values(), files(), run(), test_a_file_that_is_not_utf8_is_reported_by_path_only(), test_an_advanced_setting_is_known_and_survives_a_sync(), test_an_empty_required_key_counts_as_missing(), test_an_unclosed_quote_never_turns_value_lines_into_key_names(), test_apply_backs_up_and_rewrites_with_the_example_comments() (+17 more)

### Community 187 - "graphify-validation.yml"
Cohesion: 0.08
Nodes (30): concurrency, cancel-in-progress, group, if, runs-on, steps, timeout-minutes, jobs (+22 more)

### Community 188 - "ResumeHandler"
Cohesion: 0.10
Nodes (11): RepositoryMappingReader, ResumeHandler, handler(), FakeGraph, paused_rig(), resume_job(), test_a_successful_resume_posts_no_failure_report(), test_an_attempt_waiting_at_a_gate_can_fail() (+3 more)

### Community 189 - "test_execution_release_candidate.py"
Cohesion: 0.15
Nodes (22): build_candidate(), main(), JavaReleaseManifest, browser_docker(), docker(), run(), test_a_browser_image_with_another_playwright_version_is_refused(), test_a_hanging_browser_version_read_is_refused() (+14 more)

### Community 190 - "test_local_status.py"
Cohesion: 0.16
Nodes (20): main(), _client(), _default_queue_name(), _missing(), _outbox_client(), _queue_stub(), _queue_with(), _Stub (+12 more)

### Community 191 - "test_workflow_browser.py"
Cohesion: 0.18
Nodes (23): FakeProvider, rig_for(), status(), test_a_browser_that_cannot_start_also_hides_the_credential_references(), test_a_browser_that_cannot_start_does_not_fail_the_attempt(), test_a_labelled_target_gets_one_fresh_session_per_phase_run(), test_a_phase_timeout_still_closes_the_session(), test_a_story_without_a_website_never_starts_a_browser() (+15 more)

### Community 192 - "result_frames.py"
Cohesion: 0.12
Nodes (18): focus(), id_hashes(), _launcher(), launcher_module(), payload(), leaky(), on_run(), test_over_the_id_cap_only_per_file_counts_are_sent() (+10 more)

### Community 193 - "test_report_attachment_section.py"
Cohesion: 0.12
Nodes (15): AttachmentNote, attachment_report_section(), _shown_type(), branch_exists_line(), branch_rejected_line(), pull_request_exists_line(), safe_line(), _Attachments (+7 more)

### Community 194 - "to_rich_text"
Cohesion: 0.17
Nodes (24): _attr(), _blocks(), _children(), _inline(), _list(), _render(), _State, to_rich_text() (+16 more)

### Community 195 - "test_revision_webhook.py"
Cohesion: 0.18
Nodes (22): adf(), comment_payload(), policy(), send(), story_known(), test_a_comment_event_without_its_issue_or_comment_is_refused(), test_a_comment_in_another_project_is_out_of_scope(), test_a_comment_on_a_story_without_a_request_is_ignored() (+14 more)

### Community 196 - "test_intake_resolution.py"
Cohesion: 0.16
Nodes (16): mapping_item(), Intake, repositories(), test_a_damaged_stored_snapshot_is_refused_once_and_never_re_resolved(), test_a_duplicate_delivery_reuses_the_attempt(), test_a_multi_repository_story_stores_the_snapshot_after_the_preflight(), test_a_retry_after_the_target_was_stored_ignores_a_changed_summary_and_table(), crash() (+8 more)

### Community 197 - "DockerSandbox"
Cohesion: 0.10
Nodes (4): DockerSandbox, _run_capped(), test_a_read_only_sandbox_refuses_uploads_and_reads_safely(), test_only_workspace_paths_are_accepted()

### Community 198 - "unique_name"
Cohesion: 0.11
Nodes (15): 1. What is proven locally, _as_dict(), test_s3_object_lifecycle_and_presigned_get(), test_sqs_dead_letter_redrive_and_move_back(), test_sts_identity_and_iam_role_with_inline_policy(), test_s3_object_round_trip(), test_sts_accepts_dummy_credentials(), require_loopback() (+7 more)

### Community 199 - "environment"
Cohesion: 0.07
Nodes (29): name, FLOCI_DEFAULT_REGION, FLOCI_SERVICES_DOCKER_NETWORK, FLOCI_SERVICES_UI_BIND_ADDRESS, FLOCI_SERVICES_UI_IMAGE, FLOCI_STORAGE_MODE, FLOCI_STORAGE_PERSISTENT_PATH, FLOCI_STORAGE_SERVICES_DYNAMODB_ITEM_LAYOUT (+21 more)

### Community 200 - "test_scrubbing_variants.py"
Cohesion: 0.11
Nodes (13): Browser, Cdp, Context, encoded_forms(), Log, logged_in_driver(), _new_page(), _noop() (+5 more)

### Community 201 - "test_release_enforcement.py"
Cohesion: 0.20
Nodes (18): _fresh_manifest_cache(), _manifest(), _no_manifest(), Probe, _prod(), _start(), test_a_local_image_that_is_not_the_approved_artifact_is_refused(), test_a_manifest_edited_after_start_does_not_change_what_runs() (+10 more)

### Community 202 - "browser-image-release.yml"
Cohesion: 0.07
Nodes (28): concurrency, cancel-in-progress, group, defaults, run, BUILDX_NO_DEFAULT_ATTESTATIONS, REFERENCE, jobs (+20 more)

### Community 203 - "node-image-release.yml"
Cohesion: 0.07
Nodes (28): concurrency, cancel-in-progress, group, defaults, run, BUILDX_NO_DEFAULT_ATTESTATIONS, REFERENCE, jobs (+20 more)

### Community 204 - "test_repair_cycles.py"
Cohesion: 0.19
Nodes (20): assert_not_delivered(), automatic(), bad(), kinds(), run(), test_a_change_that_passes_first_time_spends_no_repair_cycle(), test_a_failed_run_still_records_its_usage(), implement() (+12 more)

### Community 205 - "WorkflowRunner"
Cohesion: 0.15
Nodes (18): 8.3 Outbox evaluated, 8.4 Duplicate safety, 8.6 Jira reports (durable reporting), 8. Job model: DynamoDB state, SQS delivery, transactional outbox, Decision, build_graph(), _config(), WorkflowRunner (+10 more)

### Community 206 - "test_validation_comment_lines.py"
Cohesion: 0.11
Nodes (18): blocked_by_validation(), blocked_notice(), validation_detail(), _blocked_stage(), cmd(), report(), test_a_detail_that_looks_like_a_secret_is_shown_not_withheld(), test_a_validation_block_with_the_dependency_prefix_is_not_a_preparation_failure() (+10 more)

### Community 207 - "frame"
Cohesion: 0.22
Nodes (23): verify_run(), frame(), _baseline(), _extract(), test_1001_created_tests_and_a_600_character_id_pass(), test_a_baseline_frame_keeps_per_file_counts_ids_and_deselection(), test_a_config_change_that_deselects_more_is_blocked(), test_a_config_change_that_drops_an_unchanged_test_file_is_blocked() (+15 more)

### Community 208 - "test_jira_architecture.py"
Cohesion: 0.11
Nodes (16): _imports(), test_application_depends_only_inward(), test_domain_has_no_http_or_web_imports(), test_httpx_is_a_runtime_dependency(), test_no_http_route_exposes_jira_rest(), test_no_http_write_calls_in_jira_integration(), test_the_reporter_only_adds_a_comment(), imports() (+8 more)

### Community 209 - "GateStatus"
Cohesion: 0.21
Nodes (20): decide(), GateStatus, _filled(), _gate(), _replace(), test_a_blocked_mandatory_gate_is_blocked(), test_a_complete_local_pass_is_approved(), test_a_duplicate_gate_is_incomplete() (+12 more)

### Community 210 - "ReportState"
Cohesion: 0.13
Nodes (20): ReportState, CommentResult, finished_parent(), Reporter, test_a_dead_report_job_settles_a_projection_left_in_progress(), test_a_dead_report_job_with_a_pending_report_says_so(), test_auth_and_permission_errors_are_permanent_and_not_retried(), test_duplicate_report_calls_produce_one_comment() (+12 more)

### Community 211 - "WorkspaceQuota"
Cohesion: 0.11
Nodes (15): WorkspaceDiskSpaceLowError, WorkspaceFileCountError, WorkspaceLimitError, evaluate(), measure(), WorkspaceQuota, free_bytes(), TreeUsage (+7 more)

### Community 212 - "ResolverEgress"
Cohesion: 0.15
Nodes (11): ResolverEgress, test_the_resolver_egress_proxy_is_bounded_in_cpu_swap_and_open_files(), Docker, PsDocker, test_a_missing_network_is_created_internal_and_proxy_failure_fails_closed(), test_an_empty_allow_list_is_rejected(), test_an_existing_routable_network_is_never_used(), test_egress_hosts_are_the_index_host_plus_the_pypi_file_host() (+3 more)

### Community 213 - "test_boundaries.py"
Cohesion: 0.12
Nodes (17): 10. Local POC demo on Floci, acceptance_criteria(), Story, story_of(), imports(), story(), test_a_story_without_a_url_is_unchanged(), test_the_agent_package_sees_the_browser_only_through_the_port_and_the_url_rules() (+9 more)

### Community 214 - "aws/variables.tf"
Cohesion: 0.16
Nodes (25): aws_instance.worker, data.aws_ssm_parameter.ubuntu, local.worker_environment, module.webhook, var.ami_id, var.app_env, var.associate_public_ip_address, var.aws_region (+17 more)

### Community 215 - "local_status.py"
Cohesion: 0.15
Nodes (13): Deployment, ngrok_command(), _depths(), floci(), idle(), infra(), job_queue_name(), lambda_status() (+5 more)

### Community 216 - "extract_targets"
Cohesion: 0.19
Nodes (23): extract_targets(), Outcome, test_a_name_the_old_idna_rules_would_turn_into_another_domain_is_refused(), test_ambiguous_description_urls_stay_unbrowsed(), test_an_invalid_environment_url_is_rejected(), test_a_configured_field_is_always_a_target(), test_a_labelled_target_wins_over_unlabelled_urls(), test_a_lone_unlabelled_url_is_the_target() (+15 more)

### Community 217 - "test_receive_webhook.py"
Cohesion: 0.20
Nodes (21): RejectionCode, make(), reject_code(), test_content_type_must_be_json(), test_delivery_id_missing_or_malformed_rejected(), test_duplicate_delivery_is_reported_duplicate(), test_every_issue_type_starts_a_change_request(), test_header_names_are_case_insensitive() (+13 more)

### Community 218 - "test_teardown_shield.py"
Cohesion: 0.15
Nodes (12): drain_teardowns(), tear_down(), _teardown_done(), Runtime, Sandboxes, test_a_second_cancellation_cannot_interrupt_the_teardown(), test_a_teardown_cut_off_by_cancellation_can_be_awaited_before_the_loop_closes(), test_both_steps_run_in_order() (+4 more)

### Community 219 - "test_pipeline.py"
Cohesion: 0.22
Nodes (15): h2_status(), test_a_marked_checkbox_is_still_not_granted_by_the_pipeline(), test_a_passing_report_does_not_authorize_anthropic_github_aws_or_h2(), FakeRunner, git_info(), settings(), test_a_changed_owner_document_blocks_the_run(), test_a_failing_suite_stays_blocked_and_owner_stays_unauthorized() (+7 more)

### Community 220 - "_env.sh"
Cohesion: 0.15
Nodes (20): ensure_queue(), queue_attribute(), 10-sqs.sh script, 20-s3.sh script, create_table(), ensure_table(), gsi_layout(), 60-dynamodb.sh script (+12 more)

### Community 221 - "targets.py"
Cohesion: 0.14
Nodes (18): BrowserTarget, _canonical_target_host(), _label_before(), normalize_url(), NormalizedUrl, _rank(), _redacted(), RejectedUrl (+10 more)

### Community 222 - "test_floci_bootstrap_resources.py"
Cohesion: 0.19
Nodes (15): _delete_bucket(), _delete_queues(), _delete_tables(), _describe(), _queue_attributes(), _run(), _script_env(), _snapshot() (+7 more)

### Community 223 - "test_node_checks_docker.py"
Cohesion: 0.18
Nodes (15): _check(), baseline(), _docker(), docker_ready(), _pkg(), test_a_failing_lint_is_blamed_on_the_change_only_when_the_base_passes(), test_a_js_file_with_jsx_defers_to_the_repository_script(), test_a_jsx_change_is_judged_by_the_repository_lint_script_in_the_sandbox() (+7 more)

### Community 224 - "test_verify_cli.py"
Cohesion: 0.17
Nodes (12): hub(), run(), settings(), test_a_missing_or_invalid_pat_fails_without_echoing_it(), test_a_next_page_on_another_host_is_refused(), test_a_transport_failure_is_sanitised(), test_an_unparseable_next_link_is_a_typed_failure_without_a_traceback(), test_json_output_is_one_document_without_the_token() (+4 more)

### Community 225 - "test_agent_integration.py"
Cohesion: 0.13
Nodes (12): build(), captured(), _Session, settings(), test_a_disabled_browser_builds_nothing_and_there_is_no_website_allowlist(), test_browser_tools_are_added_to_the_same_agent_next_to_the_other_tools(), test_implementation_task_carries_the_browser_block_too(), test_invalid_browser_settings_are_refused() (+4 more)

### Community 226 - "test_safety.py"
Cohesion: 0.21
Nodes (15): inspect_safety(), _load(), _git(), _settings(), test_a_clean_loopback_checkout_may_run(), test_a_developer_profile_is_not_the_session_key(), test_a_dirty_tree_is_local_but_not_a_pass(), test_a_settings_loader_failure_fails_closed() (+7 more)

### Community 227 - "BrowserSessionError"
Cohesion: 0.13
Nodes (4): BrowserSessionError, _finish(), _ro_mount(), test_runner_stderr_is_logged_as_a_size_never_as_text()

### Community 228 - "test_browser_login_redirect_docker.py"
Cohesion: 0.15
Nodes (12): bodies(), login(), _requirements(), test_a_307_or_308_answer_to_the_login_post_never_repeats_the_password(), test_a_get_redirect_chain_to_a_state_changing_path_never_reaches_it(), test_a_redirect_of_the_login_post_to_a_state_changing_path_is_not_followed(), test_a_second_submit_button_with_a_state_changing_query_makes_it_no_login_form(), test_the_plain_login_still_signs_in_with_exactly_one_post() (+4 more)

### Community 230 - "Multi-repository issues"
Cohesion: 0.09
Nodes (23): Choosing repositories: Summary keywords, Create a multi-repository issue, Cross-repository contracts, Declaration format, Description annotations (optional), Design, Example 1: one repository, Example 2: two independent repositories (+15 more)

### Community 231 - "._facts"
Cohesion: 0.17
Nodes (4): _Facts, _load_json(), _requirement_names(), _table()

### Community 232 - "test_result_capture_runtime.py"
Cohesion: 0.15
Nodes (17): _command(), _pairs(), _stdin(), test_a_baseline_collect_only_request_is_marked_in_the_request(), test_a_captured_test_command_runs_through_the_launcher(), test_a_child_that_never_reads_stdin_does_not_hang_the_runner(), test_an_image_without_the_launcher_fails_closed(), test_capture_changes_nothing_in_the_sandbox_hardening() (+9 more)

### Community 233 - "doctor.py"
Cohesion: 0.18
Nodes (11): arch_label(), ca_status(), check_docker(), check_uv(), classify_error(), default_run(), find_python(), find_tool() (+3 more)

### Community 235 - "test_workspace_limits_docker.py"
Cohesion: 0.22
Nodes (13): assert_hardened(), Box, box(), _docker(), docker_ready(), inspect(), make(), sandbox() (+5 more)

### Community 236 - "test_architecture.py"
Cohesion: 0.17
Nodes (14): files(), imports(), test_github_adapters_use_rest_only_and_keep_the_token_out_of_urls_and_processes(), test_github_writes_never_merge_force_or_touch_other_verbs(), test_no_redis_and_no_static_allowlist(), test_nothing_imports_a_sql_driver_orm_or_migration_tool(), test_only_the_anthropic_and_bedrock_providers_exist(), test_sdk_imports_are_confined() (+6 more)

### Community 237 - "test_node_image_release_workflow.py"
Cohesion: 0.14
Nodes (16): _steps(), test_checkout_does_not_keep_the_token(), test_every_third_party_action_is_pinned_to_a_full_commit_sha(), test_exactly_one_published_digest_is_required(), test_it_deploys_nothing_approves_nothing_and_writes_to_no_repository(), test_it_runs_the_existing_harness_unchanged_and_requires_linux(), test_only_the_node_image_is_built_tagged_or_pushed(), test_the_evidence_is_kept_even_when_a_step_fails() (+8 more)

### Community 238 - "test_execution_references.py"
Cohesion: 0.20
Nodes (18): check(), run(), test_a_deleted_module_still_loaded_by_name_is_blocked(), test_a_hidden_assertion_or_an_aliased_block_is_not_evidence(), test_a_launch_inside_a_test_that_cannot_pass_is_not_evidence(), test_a_literal_dynamic_reference_links_the_module(), test_a_load_whose_failure_is_expected_or_swallowed_is_not_evidence(), test_a_test_helper_that_runs_the_command_counts() (+10 more)

### Community 239 - "test_launcher_v2.py"
Cohesion: 0.19
Nodes (14): raw_frame(), test_a_failing_pytest_subtest_fails_its_test(), test_a_failing_unittest_subtest_fails_its_test(), test_a_node_id_over_500_characters_is_hashed(), test_a_path_mode_that_is_not_a_boolean_is_refused(), test_a_test_that_closes_the_frame_descriptor_leaves_no_frame_and_keeps_its_exit(), test_every_collected_file_has_collected_and_passed_counts(), test_more_than_1000_focus_tests_are_listed_as_hashes() (+6 more)

### Community 240 - "DynamoDB data model, job model and checkpointer"
Cohesion: 0.10
Nodes (21): 10.1 DynamoDB (`docs/services/dynamodb.md` at 2.5.0), 10.2 SQS and S3 (used by the job model and artifact store), 10.3 Bedrock Runtime (`docs/services/bedrock-runtime.md` at 2.5.0), 10.4 Gaps to design and test around, 10. Floci 2.5.0 verification, 11. LLM modes, 12. Where data lives, 13. Cost (+13 more)

### Community 241 - "Local end-to-end run: one real Jira issue, one command"
Cohesion: 0.10
Nodes (21): Approval signing key, Approvals, reports and failed jobs, Command reference, Dry run, then the real run, Duplicates, `.env` settings for a real run, Issue Summary, Jira issues, runs and results (+13 more)

### Community 242 - "test_dynamo_foundations.py"
Cohesion: 0.19
Nodes (18): count_calls(), item(), test_100_items_commit_and_the_101st_is_refused_before_any_call(), test_a_token_replay_applies_once(), test_cancellation_at_index_2_of_3_writes_nothing(), test_commit_conditions_every_item_a_decision_read(), test_deletes_are_version_or_existence_conditioned(), test_explicit_checks_and_guarded_creates_map_to_their_errors() (+10 more)

### Community 243 - "test_jira_attachments.py"
Cohesion: 0.17
Nodes (11): _att(), _raw(), _reader(), test_attachment_metadata_is_kept_and_urls_are_dropped(), test_download_errors_map_to_jira_errors(), test_download_refuses_a_non_numeric_id_before_any_request(), test_download_timeouts_are_retried_then_raised_as_retryable(), test_download_uses_the_id_path_redirect_false_and_auth() (+3 more)

### Community 244 - "test_checkpointer.py"
Cohesion: 0.16
Nodes (8): _build(), RecordingSaver, test_a_checkpoint_with_an_implementation_plan_round_trips_without_a_warning(), test_the_built_saver_uses_the_allow_listed_serializer_everywhere(), test_the_checkpoint_ttl_follows_acca_checkpoint_ttl_days(), test_the_local_saver_uses_the_app_session_and_the_floci_endpoint_for_s3(), test_without_an_override_s3_offload_has_no_endpoint(), _warnings()

### Community 245 - "AI Code Change Agent: Low-Level Design"
Cohesion: 0.10
Nodes (20): 10. Artifact storage, 11.1 Request lifecycle, 11.2 Job lifecycle (`JobStatus`), 11.3 Attempt lifecycle (`AttemptStatus`), 11.4 Durable Jira report lifecycle (`ReportState`), 11. State machines, 12.1 Fields, 12. Configuration reference (+12 more)

### Community 246 - "test_doctor.py"
Cohesion: 0.18
Nodes (13): fake_run(), test_ca_status_reports_names_and_never_contents(), test_classify_error(), test_docker_states(), test_main_explain_and_script_runs_with_plain_python(), test_make_doctor_target_exists_and_python_version_pinned(), test_make_guard_reports_missing_uv_instead_of_make_error(), test_python_found_via_uv_then_path_and_wrong_version_rejected() (+5 more)

### Community 247 - "acceptance/report.py"
Cohesion: 0.19
Nodes (13): owner_authorization(), AcceptanceReport, _actual(), build_report(), _focus(), _gate(), _handoff(), _matrix() (+5 more)

### Community 248 - "test_dependency_bundle_docker.py"
Cohesion: 0.16
Nodes (9): dependency_args(), _ok(), preparer(), _requirements(), sandbox(), sandbox_without_bundle(), test_projects_with_very_large_index_pages_are_verified(), test_real_bundle_offline_install_cache_and_tamper_rejection() (+1 more)

### Community 249 - "test_browser_image_release_workflow.py"
Cohesion: 0.15
Nodes (14): _steps(), test_checkout_does_not_keep_the_token(), test_every_third_party_action_is_pinned_to_a_full_commit_sha(), test_exactly_one_published_digest_is_required(), test_it_deploys_nothing_approves_nothing_and_writes_to_no_repository(), test_it_runs_the_existing_harness_unchanged_and_requires_linux(), test_the_evidence_is_kept_even_when_a_step_fails(), test_the_image_is_built_once_and_only_in_the_publish_job() (+6 more)

### Community 250 - "test_execution_image_release_workflow.py"
Cohesion: 0.15
Nodes (14): _steps(), test_checkout_does_not_keep_the_token(), test_every_third_party_action_is_pinned_to_a_full_commit_sha(), test_exactly_one_published_digest_is_required(), test_it_deploys_nothing_approves_nothing_and_writes_to_no_repository(), test_it_runs_the_existing_harness_unchanged_and_requires_linux(), test_the_evidence_is_kept_even_when_a_step_fails(), test_the_image_is_built_once_and_only_in_the_publish_job() (+6 more)

### Community 251 - "worker.tf"
Cohesion: 0.16
Nodes (18): aws_iam_instance_profile.worker, aws_iam_role_policy_attachment.worker_ssm, aws_iam_role.worker, aws_s3_object.source, aws_security_group.worker, aws_vpc_security_group_egress_rule.worker, data.aws_iam_policy_document.assume_ec2, data.aws_partition.current (+10 more)

### Community 252 - "check_execution_image.py"
Cohesion: 0.21
Nodes (9): build_argv(), ca_file(), _dotenv_value(), expected_protocol(), image_protocol(), inspect_image(), main(), resolve_image() (+1 more)

### Community 253 - "JiraOutcomeReporter"
Cohesion: 0.15
Nodes (3): _adf_text(), JiraOutcomeReporter, jira_reporter()

### Community 254 - "SystemClock"
Cohesion: 0.16
Nodes (5): DynamoChangeUnitOfWork, Clock, SystemClock, _default_sleep(), test_default_sleep_and_clock()

### Community 255 - "Ctx"
Cohesion: 0.13
Nodes (7): RecordingReporter, Ctx, paused_at_final(), test_a_revision_never_pushes_a_report_that_did_not_pass(), test_a_revision_whose_report_lacks_verified_evidence_is_never_pushed(), test_a_transient_error_in_the_push_recheck_retries_the_job(), _failing_release()

### Community 256 - "publish"
Cohesion: 0.12
Nodes (18): BUILDX_NO_DEFAULT_ATTESTATIONS, REFERENCE, jobs, publish, verify, reference, contents, packages (+10 more)

### Community 257 - "publish"
Cohesion: 0.12
Nodes (18): BUILDX_NO_DEFAULT_ATTESTATIONS, REFERENCE, jobs, publish, verify, reference, contents, packages (+10 more)

### Community 258 - "test_issue_targets.py"
Cohesion: 0.17
Nodes (10): StoryBrowserTarget, with_browser_targets(), story(), test_a_documentation_link_in_the_environment_field_is_not_a_target(), test_a_url_in_the_environment_field_is_a_target(), test_an_ordinary_international_name_is_still_accepted(), test_every_issue_type_keeps_its_environment_field(), test_targets_of_both_fields_are_merged_and_deduplicated() (+2 more)

### Community 259 - "IgnoreReason"
Cohesion: 0.22
Nodes (8): IgnoreReason, ScopePolicy, test_the_webhook_service_takes_its_policy_from_settings(), issue(), test_allowed_projects_pass(), test_empty_allowlists_reject_everything(), test_every_issue_type_is_in_scope(), test_project_out_of_scope_and_exact_case()

### Community 260 - "Page"
Cohesion: 0.26
Nodes (14): collect_pages(), Page, _fetcher(), fetch(), test_collects_all_pages(), test_empty_first_page(), fetch(), test_exact_boundary_is_not_truncated() (+6 more)

### Community 261 - "_SpaceArbiter"
Cohesion: 0.15
Nodes (7): 7.7 Workspace limits, meta.json and the reaper, _key(), _SpaceArbiter, _disk_bytes(), measure_tree(), scan(), _open_subdir()

### Community 262 - "with"
Cohesion: 0.15
Nodes (17): GITHUB_TOKEN, IMAGE_PIN_SOURCE, steps, env, id, if, name, run (+9 more)

### Community 263 - "with"
Cohesion: 0.15
Nodes (17): GITHUB_TOKEN, IMAGE_PIN_SOURCE, steps, env, id, if, name, run (+9 more)

### Community 264 - "with"
Cohesion: 0.15
Nodes (17): GITHUB_TOKEN, IMAGE_PIN_SOURCE, steps, env, id, if, name, run (+9 more)

### Community 265 - "with"
Cohesion: 0.15
Nodes (17): GITHUB_TOKEN, IMAGE_PIN_SOURCE, steps, env, id, if, name, run (+9 more)

### Community 266 - "floci"
Cohesion: 0.12
Nodes (16): name, name, FLOCI_SERVICES_DOCKER_NETWORK, FLOCI_SERVICES_UI_ENABLED, container_name, environment, networks, ports (+8 more)

### Community 267 - "Result"
Cohesion: 0.27
Nodes (3): BrowserDriver, _dispatch(), _parse_args()

### Community 268 - "parse_task_options"
Cohesion: 0.27
Nodes (10): parse_task_options(), TaskOptionError, checkboxes(), issue_with(), test_a_value_that_is_not_an_option_list_is_refused(), test_an_unknown_label_is_a_typed_refusal(), test_missing_null_or_empty_is_no_option_so_no_tests(), test_the_add_tests_checkbox_is_the_one_option() (+2 more)

### Community 269 - "test_e2e_support.py"
Cohesion: 0.18
Nodes (7): e2e_ready(), skip_reason(), _docker(), ready(), test_a_live_sandbox_is_a_skip_with_a_reason(), test_everything_ready_means_no_skip(), test_missing_prerequisites_are_skips_with_a_reason()

### Community 270 - "test_workspace_reaper_dynamo.py"
Cohesion: 0.32
Nodes (7): now(), test_a_completed_job_removes_and_an_unreadable_state_skips(), test_a_lease_held_by_another_worker_is_kept(), test_an_active_lease_keeps_and_an_expired_one_removes(), test_an_expired_lease_within_the_grace_is_kept(), World, world()

### Community 271 - "test_settings_docs.py"
Cohesion: 0.22
Nodes (13): configuration_rows(), documented_names(), env_name(), example_blocks(), secret_names(), setting_names(), test_env_example_assigns_a_short_list_of_settings_once_each(), test_env_example_offers_the_optional_settings_commented_out() (+5 more)

### Community 272 - "test_usage_items.py"
Cohesion: 0.19
Nodes (9): usage_item(), _call(), _key(), _no_sleep(), stubbed(), test_a_corrupt_item_names_the_attribute_only(), test_items_round_trip_with_sql_column_limits_and_rounding(), test_keys_still_unprocessed_after_the_retries_fail() (+1 more)

### Community 273 - "ADR-010: Dynamic dependency provisioning by trusted infrastructure"
Cohesion: 0.12
Nodes (16): ADR-010: Dynamic dependency provisioning by trusted infrastructure, Alternatives, Amendment: manifest discovery (2026-12-04), Context, Decision, Hardening and verified behaviour (2026-11-26), Implemented form, Interim change already made (within current C2) (+8 more)

### Community 274 - "Operations runbook: local commands and troubleshooting"
Cohesion: 0.12
Nodes (16): 1. Daily commands, 3. How to read a failed issue, 4. Issue attachments: skipped files and attachment failures, 5. Why the draft PR line can be empty in `run-issue`, 6. Workspace limits and the workspace reaper, 7. Agent loop: repair cycles, budgets and retries, 8. Review revisions (`/revise`, ADR-022), Commit identity (+8 more)

### Community 275 - "S2138: dynamic browser access (architecture)"
Cohesion: 0.12
Nodes (16): 10. Downloads and uploads, 11. Events, 12. Limitations (stated up front), 13. Official documentation checked (and what it changed), 16. Security close-out (read-only browsing and denied host addresses), 18. AWS deployment notes (browser), 1. Goal and non-goals, 20. Combined Python + browser boundary review (policy changes) (+8 more)

### Community 276 - "linux-sandbox-acceptance.yml"
Cohesion: 0.12
Nodes (15): runs-on, timeout-minutes, concurrency, cancel-in-progress, group, defaults, run, jobs (+7 more)

### Community 277 - "execution/browser/__init__.py"
Cohesion: 0.16
Nodes (6): test_ordinary_paths_are_not_state_changing(), test_state_changing_paths_are_recognised_after_percent_decoding(), test_the_small_png_chunks_have_fixed_sizes_so_nothing_hides_in_them(), make(), test_a_hostile_value_stays_one_argument(), test_deny_additions_become_flag_value_pairs()

### Community 278 - "browser_for_phase"
Cohesion: 0.20
Nodes (9): browser_for_phase(), _target_hosts(), _events(), test_a_cleanup_failure_after_the_agent_finished_is_still_closed_and_finished(), test_a_finished_run_logs_started_with_sorted_hosts_then_closed(), test_a_session_that_cannot_start_logs_neither_started_nor_closed(), test_an_agent_failure_is_logged_as_not_finished_and_still_propagates(), test_nothing_is_logged_without_a_provider_or_targets() (+1 more)

### Community 279 - "test_webhook_ingress_policy.py"
Cohesion: 0.23
Nodes (10): _actions(), _policy(), _statement(), test_dynamodb_grants_exactly_the_intake_actions_on_the_table_only(), test_dynamodb_is_limited_to_the_intake_partitions(), test_logs_are_limited_to_the_function_log_group(), test_no_other_service_is_granted(), test_policy_has_only_the_dynamodb_and_logs_statements() (+2 more)

### Community 280 - "steps"
Cohesion: 0.13
Nodes (15): steps, IMAGE_PIN_SOURCE, REQUIRE_DOCKER, env, if, name, run, uses (+7 more)

### Community 281 - "esm/package.json"
Cohesion: 0.15
Nodes (11): yocto-queue, ms, q, dependencies, ms@2.1.3, yocto-queue@1.1.1, ms, name (+3 more)

### Community 282 - "issue_status"
Cohesion: 0.16
Nodes (6): issue_status(), _status_stores(), _StatusTable, test_issue_status_reads_job_attempt_and_report_from_dynamodb(), test_issue_status_shows_the_parent_and_every_child(), test_issue_status_without_a_report_or_request()

### Community 283 - "safe_prose"
Cohesion: 0.21
Nodes (10): safe_prose(), shorten(), test_a_dot_inside_a_name_is_not_a_sentence_end(), test_a_long_text_ends_after_its_last_whole_sentence(), test_a_text_that_fits_is_unchanged_apart_from_its_whitespace(), test_one_unbroken_token_is_cut_where_it_must_be(), test_other_sentence_ends_count(), test_secret_looking_text_is_shown_as_written_the_comment_is_not_scanned() (+2 more)

### Community 284 - "test_crash_recovery.py"
Cohesion: 0.30
Nodes (8): entries(), recover(), root(), run_worker(), test_a_crash_after_publication_is_reused_after_verification(), test_a_crash_before_publication_leaves_nothing_usable(), test_a_crashed_partial_bundle_never_verifies_as_a_cache_entry(), test_two_worker_processes_prepare_the_same_set_concurrently()

### Community 285 - "._generate"
Cohesion: 0.15
Nodes (3): _bedrock_error(), _generate(), _generate()

### Community 286 - "test_composition_floci.py"
Cohesion: 0.24
Nodes (7): _count(), handler(), _items(), _settings(), test_a_filled_copy_of_env_example_starts_a_worker(), test_the_worker_app_enters_and_exits_cleanly_against_floci(), worker_settings()

### Community 287 - "Advanced: the default is fine"
Cohesion: 0.15
Nodes (13): Advanced: the default is fine, Agent loop semantics, Budgets and limits, Common (all processes), GitHub, Jira REST, Lambda webhook intake, Model provider and Deep Agent (+5 more)

### Community 288 - "Getting started: setup and run"
Cohesion: 0.15
Nodes (13): 1. Prerequisites, 2. Install and configure, 3. Local AWS (Floci), images and the webhook Lambda, 4. Jira webhook, 5. Choose repositories (no registration), 6. Run the worker, 7. Create an issue, 8. Operate (+5 more)

### Community 289 - "Code graph (Graphify)"
Cohesion: 0.15
Nodes (12): Changing the Graphify version, CI validation (opt-in), Code graph (Graphify), Commands, Limits, Merge conflicts, Normal use, Required check (administrators) (+4 more)

### Community 290 - "local/main.tf"
Cohesion: 0.27
Nodes (9): aws_dynamodb_table.local, aws_s3_bucket.artifacts, aws_sqs_queue.jobs, aws_sqs_queue.jobs_dlq, Terraform module: infra/terraform/local, local.dynamodb_tables, local.prefix, provider.aws (+1 more)

### Community 291 - "ts/package.json"
Cohesion: 0.20
Nodes (11): @types/node, typescript, devDependencies, @types/node@22.9.0, typescript@5.6.3, name, private, scripts (+3 more)

### Community 292 - "test_jira_report_dynamo.py"
Cohesion: 0.26
Nodes (7): rig(), test_a_permanent_failure_is_recorded_once(), test_a_report_is_stored_before_the_post_and_settles_out_of_the_retry_index(), test_cancel_settles_only_a_pending_report(), test_requeue_refuses_a_cancelled_report(), test_requeue_sends_only_a_permanent_failure_back_to_the_retry_index(), test_transient_rounds_are_retried_from_the_index_and_bounded()

### Community 293 - "tests/conftest.py"
Cohesion: 0.24
Nodes (6): _isolated_cwd(), _no_real_github_or_jira(), guarded(), guarded_async(), _refuse_vendors(), settings()

### Community 295 - "test_mappings_cli.py"
Cohesion: 0.44
Nodes (8): listed(), run(), table(), test_a_second_add_fails_and_keeps_the_first(), test_add_list_update_disable_and_enable(), test_an_invalid_keyword_and_an_empty_update_are_refused(), test_an_invalid_repository_is_never_stored(), test_an_unknown_keyword_fails_and_creates_nothing()

### Community 297 - "test_manifest_generated_output.py"
Cohesion: 0.41
Nodes (9): test_a_symlinked_target_still_fails_closed(), test_a_target_the_baseline_tracks_is_walked(), test_a_target_without_a_pom_beside_it_and_other_families_are_walked(), test_build_output_alone_crosses_the_entry_cap_without_the_rule(), test_build_output_is_not_counted_toward_the_byte_cap(), test_build_output_is_not_counted_with_the_rule(), test_without_the_rule_the_manifest_is_unchanged(), _tree() (+1 more)

### Community 298 - "test_table_schema.py"
Cohesion: 0.26
Nodes (7): _index_keys(), projections(), schema(), test_both_tables_are_on_demand_standard_class(), test_indexes_are_sparse(), test_no_index_projects_all_attributes(), test_terraform_and_bootstrap_enable_the_same_ttl_attributes()

### Community 299 - "_write"
Cohesion: 0.32
Nodes (10): _bytes(), _excluded(), inventory_dependency_files(), run(), test_discovery_carries_the_inventory_and_selection_is_unchanged(), test_invalid_root_never_raises(), test_inventory_is_deterministic_and_equal_for_both_readers(), test_symlinks_are_never_followed_and_loops_terminate() (+2 more)

### Community 300 - "execution-image-release.yml"
Cohesion: 0.18
Nodes (10): concurrency, cancel-in-progress, group, defaults, run, name, on, workflow_dispatch (+2 more)

### Community 301 - "java-image-release.yml"
Cohesion: 0.18
Nodes (10): concurrency, cancel-in-progress, group, defaults, run, name, on, workflow_dispatch (+2 more)

### Community 302 - "AI Code Change Agent"
Cohesion: 0.18
Nodes (11): AI Code Change Agent, Documentation, End-to-end flow, Features, Not built yet, Opt-in and opt-out, Pending testing, Quick start (+3 more)

### Community 305 - "acceptance/test_runner.py"
Cohesion: 0.20
Nodes (4): test_a_timeout_is_exit_124(), test_catalog_commands_are_allowed_and_do_not_apply(), test_child_processes_see_no_vendor_credentials(), test_terraform_gate_initialises_each_root_without_a_backend_before_validate()

### Community 306 - "test_workflow_attachments.py"
Cohesion: 0.25
Nodes (4): _JiraWithAttachments, _record(), test_both_phases_receive_the_validated_attachments_downloaded_once(), test_without_a_collector_the_story_is_text_only_as_before()

### Community 307 - "test_the_session_cost_summary_runs_before_the_worker_executor_shuts_down"
Cohesion: 0.18
Nodes (3): _ExecutorCostQuery, test_the_session_cost_summary_runs_before_the_worker_executor_shuts_down(), worker_app()

### Community 308 - "7.5 Dependency provisioning and egress proxy"
Cohesion: 0.24
Nodes (4): 7.5 Dependency provisioning and egress proxy, test_project_status_is_the_index_answer(), fetch(), test_project_status_is_unknown_when_the_index_cannot_be_asked()

### Community 309 - "Docker debugging"
Cohesion: 0.20
Nodes (10): AWS CLI against Floci (read-only checks), Compose: status and logs, ctop (live resource use), dive (image layers), Docker debugging, Floci web console, lazydocker (terminal UI), Sandboxes and other worker containers: safe filters (+2 more)

### Community 310 - "Node.js execution (JavaScript and TypeScript, npm only)"
Cohesion: 0.20
Nodes (10): Acceptance, Command selection (deterministic, nothing invented), Deferred and known limits, Dependencies: `npm ci --ignore-scripts`, never in the sandbox, Image (Node 24), Node.js execution (JavaScript and TypeScript, npm only), Scope, Security (+2 more)

### Community 311 - "GitHub setup (personal access token)"
Cohesion: 0.20
Nodes (10): Classic tokens, Create the token, Diagnosing GitHub permission errors, GitHub setup (personal access token), Give it to the worker, How the platform uses the token, Limitations, Live authorisation (how a repository becomes allowed) (+2 more)

### Community 312 - "images"
Cohesion: 0.20
Nodes (9): defaultDockerImage, images, architecture, creationDate, description, dockerImage, guestRuntime, imageId (+1 more)

### Community 314 - "build_attachment_collector"
Cohesion: 0.29
Nodes (6): model_supports_attachments(), build_attachment_collector(), _settings(), test_an_unknown_allowed_type_is_a_configuration_error(), test_disabled_or_without_jira_rest_there_is_no_collector(), test_limits_come_from_settings_and_never_exceed_the_artifact_limit()

### Community 315 - "cjs/package.json"
Cohesion: 0.22
Nodes (9): dependencies, ms@2.1.3, ms, main, name, private, scripts, lint (+1 more)

### Community 316 - "test_an_unexpected_error_in_a_scan_fails_closed"
Cohesion: 0.20
Nodes (5): broken(), noop(), test_a_stalled_scan_is_a_breach(), test_an_unexpected_error_in_a_scan_fails_closed(), test_the_monitor_still_breaches_with_the_default_executor_saturated()

### Community 317 - "test_opaque_entries.py"
Cohesion: 0.36
Nodes (5): _plan(), _run(), test_a_plan_test_path_under_an_opaque_entry_fails_before_any_agent_work(), test_a_plan_touching_an_opaque_path_fails_before_any_agent_work(), test_a_repository_with_opaque_entries_is_worked_on_and_reaches_final_approval()

### Community 318 - "_snap"
Cohesion: 0.24
Nodes (8): _snap(), test_monitor_prints_changes_and_stops_at_a_terminal_state(), no_sleep(), test_monitor_stops_at_the_timeout_and_on_a_refused_intake(), blocked(), planning(), failed(), monitor()

### Community 319 - "Architecture"
Cohesion: 0.22
Nodes (9): Architecture, Attempt states, Components, Components, Flow, Issue attachments, Multi-repository issues and research, State and persistence (+1 more)

### Community 320 - "Automated Jira-to-draft-PR pipeline"
Cohesion: 0.22
Nodes (9): Automated Jira-to-draft-PR pipeline, Automatic policy gates, Configuration (production-like), Flow, Jira reporting, LLM cost, Onboarding a repository (no registration, no redeploy), Several repositories in one issue (+1 more)

### Community 321 - "Java execution (Maven only, JDK 21)"
Cohesion: 0.22
Nodes (9): Command selection (deterministic, nothing invented), Deferred and known limits, Dependencies: an offline repository bundle, no lockfile, Image (JDK 21, Maven 3.9.16), Java execution (Maven only, JDK 21), Release and acceptance, Scope, Security (+1 more)

### Community 322 - "Jira webhook setup"
Cohesion: 0.22
Nodes (9): Jira webhook setup, Local POC demo on Floci, Reporting (optional), Repository declaration in the Summary, Request contract, Responses and duplicate behaviour, Review revisions (`/revise`), Task option: Add tests (optional) (+1 more)

### Community 323 - "scripts/package.json"
Cohesion: 0.28
Nodes (8): bufferutil, esbuild, dependencies, bufferutil@4.0.8, esbuild@0.24.0, name, private, version

### Community 324 - "execution_release_candidate.py"
Cohesion: 0.36
Nodes (4): _browser_runtime(), CandidateError, _inspect(), _run_chrome()

### Community 325 - "DeliveryPublishers"
Cohesion: 0.28
Nodes (3): DeliveryPublisher, DeliveryPublishers, publishers()

### Community 326 - "compilerOptions"
Cohesion: 0.22
Nodes (8): compilerOptions, module, noEmit, skipLibCheck, strict, target, types, include

### Community 327 - "Deploy ACCA"
Cohesion: 0.25
Nodes (8): 1. Test the whole stack locally on Floci, 2. What you need for AWS, 3. Apply, 4. Set the secrets, 5. Check, 6. Update and destroy, A real run on the local instance (optional; calls Jira, GitHub and a paid model), Deploy ACCA

### Community 328 - "LLM API usage and cost tracking"
Cohesion: 0.25
Nodes (8): Bedrock (staging and production), Bedrock through Floci (local only): provider `bedrock-floci`, Limitations, LLM API usage and cost tracking, Pricing, Provider and model, Reports, Verified run: KAN-7, 2026-11-25

### Community 329 - "How the project works (end to end)"
Cohesion: 0.25
Nodes (8): Components, How the project works (end to end), Local run from a fresh clone, Multi-repository issue, Optional: investigate a website the issue names, Safety in one place, Single-repository issue, Where to go next

### Community 333 - "secret_variants"
Cohesion: 0.29
Nodes (5): secret_variants(), test_a_long_encoded_form_cut_at_the_limit_leaves_no_prefix(), test_a_malformed_request_url_is_aborted(), test_console_text_is_kept_long_enough_to_scrub_a_long_encoded_form(), test_the_runner_scrubs_each_encoded_form_from_output()

### Community 336 - "floci"
Cohesion: 0.33
Nodes (5): FLOCI_SERVICES_EC2_IMAGE_CATALOG_PATH, environment, volumes, services, floci

### Community 339 - "_crash_naming_the_attempt"
Cohesion: 0.33
Nodes (4): start(), _crash_naming_the_attempt(), crash(), test_adopting_an_attempt_the_record_names_never_moves_it_back()

### Community 340 - "_refused_start"
Cohesion: 0.40
Nodes (5): _refused_start(), start_attempt(), test_a_refusal_after_the_claim_releases_the_slot(), test_an_attempt_started_by_the_other_run_meanwhile_is_adopted(), start_attempt()

### Community 341 - "AWS deployment readiness"
Cohesion: 0.40
Nodes (5): 2. Service-to-component map, 3. What a real deployment still needs (needs approval), 4. Floci gaps to remember, AWS deployment readiness, Cost (summary)

### Community 342 - "ADR-012: LLM usage and cost ledger"
Cohesion: 0.40
Nodes (4): ADR-012: LLM usage and cost ledger, Consequences, Context, Decision

### Community 343 - "ADR-014: Floci as the local AWS emulator"
Cohesion: 0.40
Nodes (5): ADR-014: Floci as the local AWS emulator, Consequences, Context, Decision, Rejected alternatives

### Community 344 - "ADR-015: DynamoDB, SQS and S3 as the application's persistence"
Cohesion: 0.40
Nodes (5): ADR-015: DynamoDB, SQS and S3 as the application's persistence, Bedrock through Floci: canary (2026-11-27, owner-approved), Consequences, Context, Rejected alternatives

### Community 345 - "ADR-021: Owner-scoped credentials and Jira-field-authoritative repository selection"
Cohesion: 0.40
Nodes (5): ADR-021: Owner-scoped credentials and Jira-field-authoritative repository selection, Consequences, Context, Decision, GitHub App (future, out of scope)

### Community 346 - "ADR-023: The Jira Summary's keywords select repositories through a mapping table"
Cohesion: 0.40
Nodes (5): ADR-023: The Jira Summary's keywords select repositories through a mapping table, Consequences, Context, Decision, Relation to ADR-020

### Community 347 - "ADR-024: Platform-owned test result capture"
Cohesion: 0.40
Nodes (4): ADR-024: Platform-owned test result capture, Consequences, Context, Threat model and what stays open

### Community 350 - "reference_sources.yaml"
Cohesion: 0.50
Nodes (3): allowed_hosts, secondary_hosts, version

### Community 352 - "Architecture documentation"
Cohesion: 0.50
Nodes (4): Architecture documentation, Diagrams, Last verified, Regenerating the diagrams

### Community 353 - "ADR-013-multi-repository-fan-out.md"
Cohesion: 0.50
Nodes (3): ADR-013: Multi-repository Stories by parent/child fan-out, Decision, Rejected alternatives

### Community 354 - "ADR-018: Host-bound browser credentials, a single login POST, screenshots the model can see, browser evidence"
Cohesion: 0.50
Nodes (4): ADR-018: Host-bound browser credentials, a single login POST, screenshots the model can see, browser evidence, Consequences, Context, Decision

### Community 355 - "ADR-019: Live PAT repository resolution"
Cohesion: 0.50
Nodes (4): ADR-019: Live PAT repository resolution, Consequences, Context, Decision

### Community 356 - "ADR-022: Same-PR review revisions triggered by a Jira comment"
Cohesion: 0.50
Nodes (4): ADR-022: Same-PR review revisions triggered by a Jira comment, Consequences, Context, Decision

### Community 358 - "_in_monitor_thread"
Cohesion: 0.67
Nodes (3): _in_monitor_thread(), body(), settle()

### Community 361 - "ADR-020: Repository registry removed"
Cohesion: 0.67
Nodes (3): ADR-020: Repository registry removed, Consequences, Context

## Knowledge Gaps
- **17 isolated node(s):** `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_DEFAULT_REGION`, `AWS_REGION`, `AWS_CONFIG_FILE` (+12 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 4481 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **104 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Settings` connect `Settings` to `composition.py`, `typing`, `test_portable_paths.py`, `test_publisher_revision.py`, `test_coding_agent.py`, `run_issue.py`, `test_run_issue.py`, `test_usage_items.py`, `test_settings_docs.py`, `Outcome`, `test_webhook_ingress_policy.py`, `test_pipeline_floci.py`, `unit/test_composition.py`, `test_branch_format.py`, `run`, `test_composition_floci.py`, `Rejection`, `dynamo.py`, `test_image_identity.py`, `test_execution_adapters.py`, `tests/conftest.py`, `test_bedrock_proxy.py`, `test_resolver_tls.py`, `pytest`, `test_lambda_handler.py`, `DestinationPolicy`, `test_settings.py`, `test_browser_release.py`, `test_jira_webhook_simulator.py`, `AwsClients`, `test_the_session_cost_summary_runs_before_the_worker_executor_shuts_down`, `test_model_fallback.py`, `test_checkpointer_dynamo.py`, `GitHub setup (personal access token)`, `build_attachment_collector`, `ChangeConflictError`, `S3ArtifactStore`, `test_release_enforcement.py`, `json`, `test_token.py`, `operations.py`, `test_operations.py`, `test_java_image.py`, `fake_github.py`, `test_browser_e2e_offline.py`, `test_pipeline.py`, `re`, `test_maven_dependency_preparer.py`, `test_verify_cli.py`, `test_agent_integration.py`, `test_safety.py`, `pipeline.py`, `test_llm_provider.py`, `test_node_image.py`, `lambda_handler.py`, `env_contract.py`, `test_checkpointer.py`, `test_reference_hosts.py`, `test_slice4_config.py`, `._comma_separated`?**
  _High betweenness centrality (0.031) - this node is a cross-community bridge._
- **Are the 206 inferred relationships involving `Settings` (e.g. with `2.3 Configuration loading` and `Configuration (environment contract)`) actually correct?**
  _`Settings` has 206 INFERRED edges - model-reasoned connections that need verification._
- **What connects `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_DEFAULT_REGION` to the rest of the system?**
  _17 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `workspaces/models.py` be split into smaller, more focused modules?**
  _Cohesion score 0.016014197724188328 - nodes in this community are weakly interconnected._
- **Why does `JiraCloudIssueReader` connect `issues.py` to `composition.py`, `Page`, `MemoryChanges`, `JiraIssue`, `test_jira_attachments.py`, `test_pipeline_floci.py`, `build_attachment_collector`, `jira/errors.py`, `json_response`?**
  _High betweenness centrality (0.019) - this node is a cross-community bridge._
- **Are the 16 inferred relationships involving `Table` (e.g. with `DynamoChangeUnitOfWork` and `DynamoJiraReportStore`) actually correct?**
  _`Table` has 16 INFERRED edges - model-reasoned connections that need verification._
- **Should `steps.py` be split into smaller, more focused modules?**
  _Cohesion score 0.02460411425188693 - nodes in this community are weakly interconnected._