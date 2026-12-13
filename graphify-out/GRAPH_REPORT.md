# Graph Report - ai-code-change-agent

## Corpus Check
- 723 files · ~680,393 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 23 file(s) not represented in the graph (top: (none) 12, .tftpl 3, .example 2)

## Summary
- 15182 nodes · 51304 edges · 429 communities (332 shown, 97 thin omitted)
- Extraction: 84% EXTRACTED · 16% INFERRED · 0% AMBIGUOUS · INFERRED: 8339 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- typing
- CheckKind
- CodeChangeAttempt
- workspaces/models.py
- uuid
- test_coding_agent.py
- FileChange
- change_store.py
- test_multirepo.py
- Table
- test_run_issue.py
- DependencyPolicyError
- ListBaseline
- Job
- Coordinator
- deploy_webhook_lambda_floci.py
- orchestration/intake.py
- test_workspace_limits.py
- ApprovalGate
- receive.py
- live_resolver.py
- CheckStatus
- inventory.py
- workspaces/errors.py
- browser/test_evidence.py
- RepositorySelectionError
- ProcessResult
- DynamoUnitOfWork
- test_agent_tools.py
- ArtifactScope
- BaselineError
- test_rate_limits.py
- JobFailedError
- Rig
- test_session.py
- ReferenceRefusedError
- make_rig
- test_dependency_preparer.py
- worker_app
- test_linux_sandbox_acceptance_script.py
- GitHubTokenAuth
- test_login_adapter.py
- publish_rig
- test_outcome_classification.py
- ArtifactService
- ReviseHandler
- publisher.py
- test_browser_e2e_local.py
- run_launcher
- DockerDependencyPreparer
- MemoryChanges
- DynamoSqsJobQueue
- test_dependency_inventory.py
- test_result_capture.py
- browser_proxy.py
- source_coverage.py
- test_baseline_reader.py
- operations.py
- test_credentials.py
- Worker
- test_operations.py
- test_revision_slots.py
- agent.py
- Settings
- ChangeConflictError
- release_manifest.py
- test_slice5_security_fixes.py
- base64
- test_token.py
- destinations.py
- DestinationPolicy
- S3ArtifactStore
- MetadataVerifier
- AttemptStatus
- keys.py
- test_source_coverage.py
- test_workspace_reaper.py
- Decision
- test_browser_e2e_offline.py
- browser/runner.py
- attachments.py
- delivered
- AI Code Change Agent: Low-Level Design
- test_reference_search.py
- run_issue.py
- NodeDependencyToolchain
- DependencyFailureCode
- httpx
- JiraIssue
- test_review_fixes.py
- subprocess
- test_lambda_package.py
- coordinator.py
- DockerWorkspaceRuntime
- test_a_multi_repository_story_in_manual_mode_completes_its_parent_once
- ImplementationPlan
- test_node_image.py
- BrowserSession
- shutil
- templates.py
- CommandPolicy
- test_makefile.py
- test_lambda_handler.py
- session.py
- test_jira_webhook_simulator.py
- ValidationReport
- test_job_queue_dynamo.py
- test_linux_sandbox_acceptance.py
- PlaywrightDriver
- config.py
- test_llm_provider.py
- test_collector_hardening.py
- test_architecture.py
- targets.py
- test_dependency_selection.py
- pytest
- env_contract.py
- StoryContext
- test_portable_paths.py
- test_queue_stubbed.py
- fake_github.py
- s3_artifacts.py
- AttemptPointers
- make_client
- test_intake_resolution.py
- test_result_capture_fix_wave2.py
- test_login_runner.py
- aws_lambda_function.webhook
- test_pipeline_floci.py
- DurableJiraReporter
- WorkspaceHandle
- test_pytest_env.py
- FakeDriver
- test_provider_payloads.py
- CliStores
- ResolverEgress
- test_dependency_manifests.py
- dynamo.py
- AttachmentGuard
- score.py
- DynamoMultiRepoStore
- SandboxLimits
- test_image_identity.py
- FakeGitHub
- safety.py
- test_webhook_ingress_policy.py
- aws_local_test.py
- test_docker_workspace.py
- test_preflight.py
- test_execution_adapters.py
- CommentJira
- test_reference_hosts.py
- test_resolver_tls.py
- test_change_store_dynamo.py
- unit/test_composition.py
- pipeline.py
- test_execution_release_candidate.py
- ArtifactStore
- test_execution_image.py
- ConfigurationError
- json
- test_multirepo_dynamo.py
- test_delivery_evidence.py
- test_blocked_validation.py
- test_settings.py
- test_aws_terraform.py
- costs/report.py
- test_slice4_config.py
- json_response
- test_graphify_hook.py
- FakeContext
- test_workflow_browser.py
- PriceTable
- test_browser_release.py
- 2.2 Worker (`worker_app`, `composition.py:517-664`)
- build_browser_tools
- test_env_scripts.py
- graphify-validation.yml
- test_model_fallback.py
- aws/outputs.tf
- test_local_status.py
- test_a_rate_limited_reference_stores_nothing_and_retries_the_intake_job
- test_delivery_eligibility.py
- environment
- WorkflowState
- test_costs.py
- acca_pytest_launcher.py
- browser-image-release.yml
- execution-image-release.yml
- node-image-release.yml
- GateStatus
- Architecture decisions (owner-approved 2026-11-25)
- test_agent_integration.py
- headers
- InMemoryWebhookRepository
- mapper.py
- jira.py
- support/crash_worker.py
- test_paths_fs_policy.py
- test_repair_cycles.py
- logged_in_driver
- map_issue
- test_webhook_items.py
- lambda_handler.py
- _SafeRepoReader
- MemoryReportStore
- build_github_auth
- DynamoDB data model, job model and checkpointer
- test_teardown_shield.py
- test_pipeline.py
- _env.sh
- test_node_checks_docker.py
- test_stored_target.py
- aws_instance.worker
- ChangeStore
- test_private_policy.py
- JiraOutcomeReporter
- test_resolver_tls_docker.py
- test_verify_cli.py
- aws/variables.tf
- ResumeHandler
- test_node_dependency_preparer.py
- test_workspace_reaper_dynamo.py
- test_workspace_limits_docker.py
- test_node_image_release_workflow.py
- test_execution_references.py
- Local end-to-end run: one real Jira issue, one command
- browser_tools.py
- doctor.py
- test_report_attachment_section.py
- browser_app.py
- acceptance/report.py
- task_options.py
- test_browser_image_release_workflow.py
- test_execution_image_release_workflow.py
- test_linux_sandbox_workflow.py
- Advanced: the default is fine
- check_execution_image.py
- acceptance/runner.py
- ._start
- to_rich_text
- test_browser_login_redirect_docker.py
- MemoryChangeStore
- RepositoryTarget
- test_sandbox_cleanup.py
- CostReporter
- python_toolchain.py
- Page
- test_bedrock_proxy.py
- test_node_image_docker.py
- lambda_handler
- S2138: dynamic browser access (architecture)
- with
- with
- with
- floci
- parse_task_options
- test_settings_docs.py
- ADR-010: Dynamic dependency provisioning by trusted infrastructure
- Operations runbook: local commands and troubleshooting
- linux-sandbox-acceptance.yml
- Result
- LlmCallRecord
- test_command_policy.py
- DockerSandbox
- steps
- esm/package.json
- UUID
- branch.py
- test_composition_floci.py
- test_node_lock.py
- ._generate
- Getting started: setup and run
- Multi-repository issues
- test_default_on.py
- Code graph (Graphify)
- require_browser_image
- DeliveryOutcomeUnknownError
- local/main.tf
- ts/package.json
- egress_proxy.py
- test_jira_report_dynamo.py
- main
- adf.py
- tests/conftest.py
- Tally
- test_e2e_support.py
- test_mappings_cli.py
- test_issue_targets.py
- test_table_schema.py
- execution_families
- Docker debugging
- LoginAttempts
- .execute
- AI Code Change Agent
- UUID
- extract_usage
- build_delivery_publishers
- redact_sensitive
- MemoryRevisionStore
- Node.js execution (JavaScript and TypeScript, npm only)
- GitHub setup (personal access token)
- images
- scripts/__init__.py
- cjs/package.json
- TraceRecorder
- job_crash_worker.py
- Architecture
- Automated Jira-to-draft-PR pipeline
- Jira webhook setup
- scripts/package.json
- compilerOptions
- test_a_validation_command_over_the_entry_cap_fails_without_a_repair
- FakeDependencies
- Deploy ACCA
- Dynamic dependency provisioning
- test_review_fixes2.py
- specifiers_compatible
- NodeContainerToolchain
- _Port
- AGENTS.md
- How the project works (end to end)
- sitecustomize.py
- diagnostics.py
- MultiHub
- stubbed
- AWS deployment readiness
- floci
- .__init__
- Rates
- .handle
- _NoSend
- test_session_deny_args.py
- test_check_image_present_reads_the_result_protocol_label
- ADR-012: LLM usage and cost ledger
- ADR-014: Floci as the local AWS emulator
- ADR-016: Native Lambda webhook ingress behind an API Gateway HTTP API
- ADR-017: Jira Story attachments as multimodal agent input
- ADR-021: Owner-scoped credentials and Jira-field-authoritative repository selection
- ADR-023: The Jira Summary's keywords select repositories through a mapping table
- ADR-024: Platform-owned test result capture
- commit_message
- inventory_summary
- protocol.py
- apigw.py
- reference_sources.yaml
- Architecture documentation
- ADR-013-multi-repository-fan-out.md
- ADR-019: Live PAT repository resolution
- ADR-020: Repository registry removed
- ADR-022: Same-PR review revisions triggered by a Jira comment
- S2114-DEPLOYMENT-READINESS-REPORT.md
- StdinProcessRunner
- _in_monitor_thread
- _RetryAfter
- Tracker
- provider_override.tf
- aws/.terraform.lock.hcl
- acca-prepare.sh
- webhook-ingress/.terraform.lock.hcl
- local/.terraform.lock.hcl
- load-secret.sh
- install-uv-macos.sh
- seccomp_profile.NOTICE.md
- sample_service/README.md
- ai-code-change-agent

## God Nodes (most connected - your core abstractions)
1. `Settings` - 260 edges
2. `Table` - 257 edges
3. `FileChange` - 202 edges
4. `DependencyPolicyError` - 195 edges
5. `ArtifactScope` - 181 edges
6. `CheckStatus` - 163 edges
7. `CodeChangeAttempt` - 153 edges
8. `CodeChangeSteps` - 150 edges
9. `make_rig()` - 144 edges
10. `ChangeOp` - 132 edges

## Surprising Connections (you probably didn't know these)
- `Decision` --references--> `CodingAgent`  [INFERRED]
  docs/decisions/ADR-012-llm-usage-and-cost-ledger.md → src/ai_code_change_agent/agents/coding/agent.py
- `Browser tools in the agent (S2138 slice 3, security close-out)` --references--> `browser_open()`  [INFERRED]
  docs/SECURITY.md → src/ai_code_change_agent/agents/coding/browser_tools.py
- `9. Evidence and redaction` --references--> `ArtifactService`  [INFERRED]
  docs/S2138-DYNAMIC-BROWSER-ARCHITECTURE.md → src/ai_code_change_agent/application/artifacts/service.py
- `7.4.4 Jira wording` --references--> `evidence_summary()`  [INFERRED]
  docs/architecture/LLD.md → src/ai_code_change_agent/application/jira/comment_lines.py
- `11.2 Job lifecycle (`JobStatus`)` --references--> `JobStatus`  [INFERRED]
  docs/architecture/LLD.md → src/ai_code_change_agent/application/jobs/queue.py

## Import Cycles
- None detected.

## Communities (429 total, 97 thin omitted)

### Community 0 - "typing"
Cohesion: 0.03
Nodes (35): Execution adapters (2026-12-09), MultiRepoBrief, StoryAttachmentNote, StoryBrowserTarget, model_supports_attachments(), BrowserProvider, DependencyPreparer, JobLeaseReader (+27 more)

### Community 1 - "CheckKind"
Cohesion: 0.02
Nodes (101): 7.1 Image, 7.2 Agent sandbox (one per phase), 7.3 Workspace baseline (no git clone), 7.4.2 Outcomes and aggregation, 7.4.3 Repair eligibility and routing, 7.4.4 Jira wording, 7.4.6 Source coverage, 7.4.7 Tests are opt-in (+93 more)

### Community 2 - "CodeChangeAttempt"
Cohesion: 0.03
Nodes (44): 6.2 Steps (`orchestration/steps.py`), load_verified(), sha256_hex(), store_model(), DeliveryManifest, BaselineEntry, blocked_by_validation(), CodeChangeAttempt (+36 more)

### Community 3 - "workspaces/models.py"
Cohesion: 0.03
Nodes (70): 7.4.5 Platform test result capture, storable_text(), current_claim(), ApprovedCommand, CommandResult, ResultCapture, TreeEntry, CommandKind (+62 more)

### Community 4 - "uuid"
Cohesion: 0.04
Nodes (59): ChangeUnitOfWork, CodeChangeService, retry_concurrent(), ActiveAttemptError, ApprovalRequiredError, ChangeError, ChangeNotFoundError, ChangeValidationError (+51 more)

### Community 5 - "test_coding_agent.py"
Cohesion: 0.05
Nodes (78): Revision slots (2026-12-08), Review revisions (ADR-022), main(), AgentRunError, CodingAgent, _without(), AgentPhase, CodingAgentConfig (+70 more)

### Community 6 - "FileChange"
Cohesion: 0.04
Nodes (96): Platform test result capture (ADR-024), ChangeOp, FileChange, _names_changed_file(), changed_paths(), changeset(), ChangesetDocument, touches_test_config() (+88 more)

### Community 7 - "change_store.py"
Cohesion: 0.04
Nodes (57): _approval(), _attempt(), _encode_target(), _listing(), _opt_int(), _opt_str(), _opt_uuid(), _plain() (+49 more)

### Community 8 - "test_multirepo.py"
Cohesion: 0.05
Nodes (99): 11.5 Multi-repository parent and child, MultiRepoBlockedError, ChildStatus, ParentStatus, ReportState, CommentResult, declare(), artifact_service() (+91 more)

### Community 9 - "Table"
Cohesion: 0.05
Nodes (73): 3.2 Dedupe and enqueue (one transaction), revision_id_for(), CommentRef, DeliveryIdReused, IssueRef, Outcome, PersistenceError, ProcessingStatus (+65 more)

### Community 10 - "test_run_issue.py"
Cohesion: 0.04
Nodes (74): describe_response(), attachment_preview(), check_environment(), issue_status(), main(), preflight(), send(), keyword_for() (+66 more)

### Community 11 - "DependencyPolicyError"
Cohesion: 0.04
Nodes (66): PythonDependencyToolchain, DependencyToolchain, _agreeing(), _apply_constraints(), CategorizedDependencies, _check_lock_source(), _discover(), _evaluate_marker() (+58 more)

### Community 12 - "ListBaseline"
Cohesion: 0.04
Nodes (79): CommandStatus, WorkspaceStatus, _drain(), SubprocessRunner, ContainerLimits, RecordingRunner, baseline(), created() (+71 more)

### Community 13 - "Job"
Cohesion: 0.04
Nodes (60): Job, BeatScriptQueue, _dead(), FlakyQueue, HangingBeatQueue, job(), MemoryQueue, _ok() (+52 more)

### Community 14 - "Coordinator"
Cohesion: 0.04
Nodes (20): 5.6 Job kinds, 8.5 Dead jobs: every DEAD path runs the job kind's hook, _blocked_report(), ChildContext, Coordinator, parent_report_id(), ReportRetryableError, UpstreamContract (+12 more)

### Community 15 - "deploy_webhook_lambda_floci.py"
Cohesion: 0.04
Nodes (61): post(), _code(), delete(), deploy(), DeployError, Deployment, _ensure_api(), _ensure_function() (+53 more)

### Community 16 - "orchestration/intake.py"
Cohesion: 0.04
Nodes (42): run(), JiraAuthenticationError, JiraIntegrationError, JiraInvalidIssueReferenceError, JiraIssueNotFoundError, JiraPermissionError, JiraRateLimitError, JiraResponseError (+34 more)

### Community 17 - "test_workspace_limits.py"
Cohesion: 0.04
Nodes (50): WorkspaceDiskSpaceLowError, WorkspaceFileCountError, kill(), evaluate(), _key(), LimitBreach, measure(), _SpaceArbiter (+42 more)

### Community 18 - "ApprovalGate"
Cohesion: 0.04
Nodes (48): WorkerApp, ApprovalGate, build_graph(), checked_thread_id(), after(), after_validate(), _config(), WorkflowRunner (+40 more)

### Community 19 - "receive.py"
Cohesion: 0.05
Nodes (67): 2.1 Webhook Lambda (`ingress`), 3.1 Webhook verification (Lambda), 3. Jira intake, adf_text(), _Comment, comment_content_sha256(), comment_event(), _CommentAuthor (+59 more)

### Community 20 - "live_resolver.py"
Cohesion: 0.04
Nodes (49): 3.3 Intake job (`code_change.intake`), 3.4 Repository resolution (live, PAT-authorised; no model), resolve_declared(), RepositoryAccess, named_reference(), plan_dependencies(), Preflight, preflight_repositories() (+41 more)

### Community 21 - "CheckStatus"
Cohesion: 0.09
Nodes (83): CheckStatus, _answer(), test_a_base_run_without_a_verdict_is_blocked_never_passed_or_failed(), test_a_base_tree_that_cannot_be_restored_is_blocked(), broken(), test_a_green_script_never_runs_on_the_base(), test_a_reset_that_leaves_the_tree_different_from_the_base_is_blocked_not_run(), test_a_script_already_red_on_the_base_is_blocked_not_failed() (+75 more)

### Community 22 - "inventory.py"
Cohesion: 0.05
Nodes (34): canonical_json(), compact_inventory(), ExcludedPath, _Facts, failed_inventory(), InventoryNotice, InventoryReader, _join() (+26 more)

### Community 23 - "workspaces/errors.py"
Cohesion: 0.04
Nodes (45): 7.7 Workspace limits, meta.json and the reaper, 2. Failure: `validation_failed` with `plan_scope: outside the approved plan: <test file>`, _as_list(), _requirements(), InvalidChangeError, ProtectedPathError, UnsafePathError, UnsupportedEntryError (+37 more)

### Community 24 - "browser/test_evidence.py"
Cohesion: 0.05
Nodes (60): BrowserEvidenceContext, BrowserEvidenceSink, _check_pixel_stream(), _check_png(), _chunk_length_ok(), EvidenceStoreError, _one_line(), safe_page_url() (+52 more)

### Community 25 - "RepositorySelectionError"
Cohesion: 0.05
Nodes (43): _default_store(), _run(), run_mappings(), build_repository_mappings(), normalise_keyword(), parse_declaration(), map_keywords(), MappedRepository (+35 more)

### Community 26 - "ProcessResult"
Cohesion: 0.06
Nodes (67): ProcessResult, captured(), answer(), focus(), honest_response(), _launcher(), launcher_module(), payload() (+59 more)

### Community 27 - "DynamoUnitOfWork"
Cohesion: 0.04
Nodes (25): 4.1 Tables, 4.2 Index usage, 4.4 Conditional writes, `row_version` and transactions, 4.5 Idempotency guards, 4.6 Transactional outbox, 4.8 TTL and retention, 4. Persistence, resolve_failure() (+17 more)

### Community 28 - "test_agent_tools.py"
Cohesion: 0.05
Nodes (73): FakePort, good_capture(), make(), make_open(), run(), test_a_click_that_leaves_the_story_site_blocks_reading_until_reopened(), test_a_failed_login_is_reported_and_attempts_are_limited(), test_a_failed_navigation_leaves_the_page_untrusted() (+65 more)

### Community 29 - "ArtifactScope"
Cohesion: 0.05
Nodes (27): ArtifactMeta, ArtifactScope, ScopedArtifacts, _list(), _records(), _prefix(), S3Backdoor, FailingArtifacts (+19 more)

### Community 30 - "BaselineError"
Cohesion: 0.06
Nodes (30): BaselineReaders, ProviderRepository, RepositoryBaselineReader, VerifiedBaseline, BaselineError, BaselineFile, BaselineSource, TargetBaselineProvider (+22 more)

### Community 31 - "test_rate_limits.py"
Cohesion: 0.05
Nodes (43): _Budget, classify(), gate_key(), GitHubRateLimitedError, GitHubRequestBudgetError, GitHubRequestPolicy, _int_header(), RateLimit (+35 more)

### Community 32 - "JobFailedError"
Cohesion: 0.06
Nodes (43): 6.1 LangGraph workflow graph, JobFailedError, IntakeHandler, _not_started(), CheckpointExpiredError, test_a_refused_intake_leaves_the_request_item_blocked(), RepositoryJira, FakeMappings (+35 more)

### Community 33 - "Rig"
Cohesion: 0.05
Nodes (51): recovery_for(), RetryQueue, worker_for(), Rig, automatic_rig(), failing_validation(), FailingReporter, status() (+43 more)

### Community 34 - "test_session.py"
Cohesion: 0.07
Nodes (64): secret_variants(), BrowserSessionError, test_a_network_listing_failure_fails_the_session_closed(), test_deeply_nested_runner_output_is_an_invalid_response_not_a_crash(), test_every_docker_network_gateway_and_the_owner_cidrs_reach_the_proxy(), test_more_than_the_inspect_chunk_of_networks_is_covered_and_a_huge_count_fails(), test_session_ids_are_96_bits_and_tmpfs_is_nodev(), test_the_session_passes_only_this_jobs_targets_to_the_proxy_container() (+56 more)

### Community 35 - "ReferenceRefusedError"
Cohesion: 0.04
Nodes (42): build_reference_tool(), ReferenceDocument, ReferenceFetcher, ReferenceRefusedError, address_is_public(), HttpReferenceFetcher, _resolve(), _Text (+34 more)

### Community 36 - "make_rig"
Cohesion: 0.06
Nodes (54): ArtifactKind, python_profile(), FakeReporter, make_rig(), test_every_skip_reason_reaches_the_prompt_input_and_the_jira_report(), _record(), test_both_phases_receive_the_validated_attachments_downloaded_once(), test_without_a_collector_the_story_is_text_only_as_before() (+46 more)

### Community 37 - "test_dependency_preparer.py"
Cohesion: 0.07
Nodes (56): WheelVerification, PublishedVerifier, StaticEgress, test_every_dependency_container_shares_the_limits_including_the_ca_reader(), test_resolver_and_installer_carry_cpu_nofile_and_fsize_limits(), test_the_dependency_containers_run_by_the_image_id_they_were_keyed_under(), test_the_installer_may_write_files_larger_than_the_wheel_download_cap(), value_after() (+48 more)

### Community 38 - "worker_app"
Cohesion: 0.04
Nodes (37): 8.2 Flows, AWS services (DynamoDB, SQS, S3), build_artifact_service(), build_github_policy(), build_job_queue(), build_usage_store(), require_tables(), worker_app() (+29 more)

### Community 39 - "test_linux_sandbox_acceptance_script.py"
Cohesion: 0.06
Nodes (58): 7.8.1 Sandbox acceptance and execution image identity, _docker(), engine_facts(), fingerprint(), genuineness_reasons(), image_identity(), main(), _options() (+50 more)

### Community 40 - "GitHubTokenAuth"
Cohesion: 0.04
Nodes (27): ProviderRepositoryState, RepositoryAccessError, _NoToken, build_live_repository_resolver(), GitHubTokenAuth, http_date_epoch(), job_grants(), _body() (+19 more)

### Community 41 - "test_login_adapter.py"
Cohesion: 0.07
Nodes (66): BrowserToolError, b64(), BrokenArtifacts, corrupted(), FakeSession, new_scope(), opened(), Opened (+58 more)

### Community 42 - "publish_rig"
Cohesion: 0.07
Nodes (64): DeliveryOutcome, DeliveryTarget, Fault, publish_rig(), name(), settings(), someone_elses_branch(), test_a_bad_format_stops_the_start_with_the_reason() (+56 more)

### Community 43 - "test_outcome_classification.py"
Cohesion: 0.06
Nodes (71): _artifacts(), classify_captured(), classify_run(), _input(), baseline(), _pytest_result(), rec(), _records() (+63 more)

### Community 44 - "ArtifactService"
Cohesion: 0.07
Nodes (48): ArtifactService, AttachmentCollector, _blob_key(), _blobs(), _issue(), Reader, test_a_missing_or_wrong_blob_is_fetched_again_once(), test_a_second_phase_reloads_the_manifest_with_zero_downloads() (+40 more)

### Community 45 - "ReviseHandler"
Cohesion: 0.06
Nodes (14): 6.2.1 Review revision job (`code_change.revise`, ADR-022), JobRetryableError, CommentReader, RevisionConflictError, RevisionStore, can_transition(), predecessors(), Revision (+6 more)

### Community 46 - "publisher.py"
Cohesion: 0.08
Nodes (27): 8. GitHub integration, DeliveryError, DeliveryReceipt, DeliveryRequest, DeliveryStep, PullRequestState, tree_hash(), blob_sha() (+19 more)

### Community 47 - "test_browser_e2e_local.py"
Cohesion: 0.09
Nodes (46): tools(), evidence_context(), framed(), non_get(), _nothing_left_behind(), _requirements(), rig_with(), run_agent() (+38 more)

### Community 48 - "run_launcher"
Cohesion: 0.07
Nodes (60): LauncherRun, node_hash(), run_launcher(), frame_of(), test_a_collect_only_configuration_executes_nothing(), test_a_fabricated_summary_after_the_session_is_ignored(), test_a_hookwrapper_rewriting_reports_is_a_known_forgery(), test_a_large_output_cannot_push_the_frame_away() (+52 more)

### Community 49 - "DockerDependencyPreparer"
Cohesion: 0.05
Nodes (13): DependencyBundle, LockedPackage, _reap_dependency_orphans(), DockerDependencyPreparer, _freeze(), ResolverEgressPort, _sha256(), _tree_digest() (+5 more)

### Community 50 - "MemoryChanges"
Cohesion: 0.06
Nodes (40): intake_report_id(), MemoryChanges, MemoryChangeUow, assigned(), LosingRaces, lost(), Sleeps, test_a_lost_race_reruns_start_attempt_in_a_new_unit_of_work() (+32 more)

### Community 51 - "DynamoSqsJobQueue"
Cohesion: 0.07
Nodes (19): encode_timestamp(), _code(), _Duplicate, DynamoSqsJobQueue, _ids(), _job_id(), job_id_of_message(), _owned_by() (+11 more)

### Community 52 - "test_dependency_inventory.py"
Cohesion: 0.07
Nodes (63): inventory_repository_tree(), toml_keys_too_deep(), _bytes(), _codes(), _config(), _dump(), _excluded(), inventory_dependency_files() (+55 more)

### Community 53 - "test_result_capture.py"
Cohesion: 0.07
Nodes (64): extract_frame(), output(), _remove_frames(), _strip_partial_header(), verify_run(), frame(), _base(), _focus() (+56 more)

### Community 54 - "browser_proxy.py"
Cohesion: 0.05
Nodes (31): BrowserProxy, _close(), close_response_head(), default_gateways(), _Flow, forward_head(), host_name_addresses(), HostAddresses (+23 more)

### Community 55 - "source_coverage.py"
Cohesion: 0.05
Nodes (40): _aliases(), _argument(), _checked(), _dotted(), _hides_failure(), _ignored(), _literal(), _may_not_pass() (+32 more)

### Community 56 - "test_baseline_reader.py"
Cohesion: 0.08
Nodes (57): blob_bytes(), commit(), git(), reader_rig(), ReaderRig, add_member(), run(), copy_all() (+49 more)

### Community 57 - "operations.py"
Cohesion: 0.04
Nodes (22): 6.3 Approvals, _actor(), add_parsers(), _approver(), ApproverIdentityError, _hard_exit(), _reason(), _Signals (+14 more)

### Community 58 - "test_credentials.py"
Cohesion: 0.10
Nodes (59): load_credentials(), code_of(), doc(), entry(), load_doc(), test_a_directory_instead_of_a_file_is_refused(), test_a_duplicate_host_inside_one_entry_is_refused(), test_a_fifo_is_not_a_regular_file() (+51 more)

### Community 59 - "Worker"
Cohesion: 0.05
Nodes (14): 8.1 State machine, JobQueue, backoff_seconds(), _cancelled_by(), _code(), _correlation_ids(), _lost(), retry_delay_seconds() (+6 more)

### Community 60 - "test_operations.py"
Cohesion: 0.06
Nodes (33): _ExecutorCostQuery, FakeChanges, FakeQueue, FakeStores, local(), run(), _Sts, test_a_decision_wakes_the_workflow_through_the_dynamodb_job_queue() (+25 more)

### Community 61 - "test_revision_slots.py"
Cohesion: 0.06
Nodes (45): Ctx, before_start(), start(), _crash_naming_the_attempt(), _failing_release(), _overlapped(), _refused_start(), start_attempt() (+37 more)

### Community 62 - "agent.py"
Cohesion: 0.05
Nodes (26): _part_size(), request_bytes(), request_size(), count_tokens(), media_block(), summarization_token_counter(), request_limit(), pdf() (+18 more)

### Community 63 - "Settings"
Cohesion: 0.05
Nodes (19): Configuration (environment contract), Local only: not settings, Repository mapping and the GitHub token, Bedrock through Floci (local only): provider `bedrock-floci`, _load_settings(), _create_checkout_storage_parent(), _local_endpoint(), repository_root() (+11 more)

### Community 64 - "ChangeConflictError"
Cohesion: 0.06
Nodes (33): 5.1 Unit of work, AttemptListing, ChangeConflictError, ConcurrentModificationError, _attempt_refused(), failure(), DynamoChangeStore, _set_optional() (+25 more)

### Community 65 - "release_manifest.py"
Cohesion: 0.06
Nodes (39): _node_release_manifest(), _release_manifest(), _require_release_identity(), image_label(), _ImageManifest, _load(), load_browser_release_manifest(), load_node_release_manifest() (+31 more)

### Community 66 - "test_slice5_security_fixes.py"
Cohesion: 0.06
Nodes (46): driver(), code_of(), decide(), driver_with_context(), entry(), FakeGuard, hop(), nav() (+38 more)

### Community 67 - "base64"
Cohesion: 0.07
Nodes (50): Rejection, gif(), jpeg(), objstm_pdf(), webp(), _stream_pdf(), test_a_hidden_101_page_pdf_is_refused_by_the_page_limit(), test_a_neighbouring_outline_count_is_not_read_as_pages() (+42 more)

### Community 68 - "test_token.py"
Cohesion: 0.06
Nodes (27): _document(), run_github(), _text(), _verify(), GitHubAuthError, rate_limited(), valid_token(), GitHubAccessVerifier (+19 more)

### Community 69 - "destinations.py"
Cohesion: 0.06
Nodes (32): Credential, CredentialError, CredentialStore, _host(), _parse(), _ports(), _text(), canonical_host() (+24 more)

### Community 70 - "DestinationPolicy"
Cohesion: 0.07
Nodes (41): _browser_policy(), DestinationPolicy, decide(), _policy(), test_an_owner_denied_host_also_denies_its_subdomains_and_cidrs_are_honoured(), test_the_host_addresses_the_runtime_gives_the_container_are_collected(), test_naming_a_gateway_or_an_owner_denied_network_never_unblocks_it(), fake_dns() (+33 more)

### Community 71 - "S3ArtifactStore"
Cohesion: 0.06
Nodes (23): S3ArtifactStore, S3StorageError, _keys(), test_a_missing_bucket_maps_to_a_fixed_storage_error(), test_a_second_put_under_the_same_id_is_refused_and_keeps_the_original(), test_listing_follows_pages_in_creation_order(), test_objects_use_the_documented_layout(), test_the_metadata_object_is_write_once_too() (+15 more)

### Community 72 - "MetadataVerifier"
Cohesion: 0.06
Nodes (33): attested_files(), _https_fetch(), _is_tls_failure(), MetadataVerifier, published_hashes(), trust_context(), fetcher(), json_page() (+25 more)

### Community 73 - "AttemptStatus"
Cohesion: 0.10
Nodes (45): AttemptStatus, _patch_baseline_files(), FakeNodePreparer, _node_rig(), _plan(), _sandbox_commands(), test_a_check_already_red_before_the_change_ends_blocked_without_a_repair(), test_a_check_green_before_the_change_is_failed_and_repaired() (+37 more)

### Community 74 - "keys.py"
Cohesion: 0.09
Nodes (49): 4.3 Entities and key patterns, encode_uuid(), active_attempt_guard(), agent_thread(), approval(), approval_prefix(), approval_revocation(), approval_revocation_pk() (+41 more)

### Community 75 - "test_source_coverage.py"
Cohesion: 0.10
Nodes (48): runs_tests(), answer(), on_run(), coverage(), delete(), mod(), new(), passing() (+40 more)

### Community 76 - "test_workspace_reaper.py"
Cohesion: 0.08
Nodes (39): JobLease, decide(), Evidence, LeaseState, OwnerState, quarantine_removable(), ReapDecision, Attempts (+31 more)

### Community 77 - "Decision"
Cohesion: 0.07
Nodes (38): TaskOptions, decide(), _argv_sha256(), delivery_refusals(), evidence_unbound(), _inconsistent(), _options_differ(), _profile_mismatch() (+30 more)

### Community 78 - "test_browser_e2e_offline.py"
Cohesion: 0.08
Nodes (37): anthropic_over_fake_http(), image_sha(), passwords(), RealPlanner, scope_of(), status(), store(), test_a_cancellation_mid_phase_closes_the_session() (+29 more)

### Community 79 - "browser/runner.py"
Cohesion: 0.06
Nodes (26): _changes_state(), _cookie_domain_matches(), _error(), _fixed_point(), _handle(), _host_of(), _key_names(), _line() (+18 more)

### Community 80 - "attachments.py"
Cohesion: 0.06
Nodes (34): media_tokens(), AttachmentBundle, AttachmentInput, _note(), Budget, Candidate, check_content(), check_metadata() (+26 more)

### Community 81 - "delivered"
Cohesion: 0.08
Nodes (43): FakePullRequests, RecordingReporter, delivered(), paused_at_final(), test_a_blocked_revision_leaves_the_pull_request_untouched_and_spends_no_repair(), test_a_closed_or_merged_pull_request_is_refused(), test_a_comment_whose_author_differs_from_the_signed_event_is_refused(), test_a_crash_after_the_attempt_started_resumes_it_and_never_starts_another() (+35 more)

### Community 82 - "AI Code Change Agent: Low-Level Design"
Cohesion: 0.04
Nodes (56): Amendments (2026-11-25, owner-approved), 10. Known limitations, 11. Deferred decisions (not implemented), 12. Last verified, 1. Purpose, 2. Scope, 3. System overview, 4. System context (+48 more)

### Community 83 - "test_reference_search.py"
Cohesion: 0.06
Nodes (35): Multi-repository, research and cost guards (2026-11-26), Allowed commands, Dependency preparation (ADR-010), Documentation research (harness side), Execution image, Pytest plugins and validation outcomes, Python execution and documentation research, Sandbox (+27 more)

### Community 84 - "run_issue.py"
Cohesion: 0.07
Nodes (38): draft_pr_lines(), final_lines(), monitor(), Plan, recorded_prs(), RecordedPr, run(), _run() (+30 more)

### Community 85 - "NodeDependencyToolchain"
Cohesion: 0.07
Nodes (30): decode_inputs(), encode_inputs(), _names(), NodeDependencyToolchain, NodePreparer, NodeProjectFiles, NodeLock, prepared() (+22 more)

### Community 86 - "DependencyFailureCode"
Cohesion: 0.10
Nodes (43): _bound(), _check_engines(), detect_node_project(), has_check_script(), install_script_names(), _json_object(), _lower(), _names() (+35 more)

### Community 87 - "httpx"
Cohesion: 0.07
Nodes (37): CommentStatus, ReportOutcome, pat_auth(), client(), handle(), body(), _connect(), _no_sleep() (+29 more)

### Community 88 - "JiraIssue"
Cohesion: 0.07
Nodes (26): JiraAttachment, JiraCustomField, JiraIssue, JiraProject, JiraRichText, JiraUser, _Model, acceptance_criteria() (+18 more)

### Community 89 - "test_review_fixes.py"
Cohesion: 0.07
Nodes (36): _body_length(), parse_request(), split_authority(), artifacts(), big(), Captures, chunk(), crafted_png() (+28 more)

### Community 90 - "subprocess"
Cohesion: 0.06
Nodes (31): docker(), main(), default_run(), docker_ready(), runtime_image(), _ok(), preparer(), _requirements() (+23 more)

### Community 91 - "test_lambda_package.py"
Cohesion: 0.08
Nodes (36): application_files(), archive_contents(), build_package(), check_no_secret_names(), collect_site_files(), _install_dependencies(), main(), module_closure() (+28 more)

### Community 92 - "coordinator.py"
Cohesion: 0.06
Nodes (27): find_secrets(), SecretFinding, build_pull_request(), _option_labels(), pull_request_title(), _result(), safe(), tests_not_run_line() (+19 more)

### Community 93 - "DockerWorkspaceRuntime"
Cohesion: 0.09
Nodes (7): OwnershipReader, ReapPolicy, DockerWorkspaceRuntime, _lexists(), _uuid_or_none(), _workspace_dirs(), workspace_root_label()

### Community 94 - "test_a_multi_repository_story_in_manual_mode_completes_its_parent_once"
Cohesion: 0.06
Nodes (28): build_change_service(), child_implementation_script(), cli(), deliver_twice(), depth(), running_worker(), scan(), small_planning_script() (+20 more)

### Community 95 - "ImplementationPlan"
Cohesion: 0.06
Nodes (25): 4.7 Checkpoints and S3 offload, 6.4 The Deep Agent, 9.4 Configuration (approved), Compatibility test, AgentRunUsage, ImplementationPlan, ImplementationReport, PlannedChange (+17 more)

### Community 96 - "test_node_image.py"
Cohesion: 0.08
Nodes (35): _image(), _dockerfile(), _fresh_manifest_cache(), _inspect(), _manifests(), Probe, _prod(), _s() (+27 more)

### Community 97 - "BrowserSession"
Cohesion: 0.15
Nodes (40): BrowserCommandError, BrowserSession, connect_via_proxy(), exec_in(), _hits(), _login(), proxy_log(), test_a_browser_crash_is_reported_and_cleaned_up() (+32 more)

### Community 98 - "shutil"
Cohesion: 0.08
Nodes (30): gh_check(), _delete_bucket(), _delete_queues(), _delete_tables(), _describe(), _queue_attributes(), _run(), _script_env() (+22 more)

### Community 99 - "templates.py"
Cohesion: 0.07
Nodes (28): StoredArtifact, ArtifactIntegrityError, WorkflowError, WorkflowPreconditionError, ProfileReader, builtin_profile(), builtin_profile_document(), node_profile() (+20 more)

### Community 100 - "CommandPolicy"
Cohesion: 0.06
Nodes (29): CommandBlockedError, authorise_command(), CommandPolicy, bad(), CommandRule, _rule(), ToolchainPolicy, Finding (+21 more)

### Community 101 - "test_makefile.py"
Cohesion: 0.08
Nodes (36): add_acceptance_parser(), add_github_parser(), build_parser(), add_mappings_parser(), test_the_json_flag_is_parsed_and_strict_is_gone(), _cli(), _parsed(), _phony() (+28 more)

### Community 102 - "test_lambda_handler.py"
Cohesion: 0.13
Nodes (42): http_api_event(), payload(), call(), error_code(), _malformed(), _NoEncode, test_a_re_serialised_body_fails_the_signature(), test_a_reused_delivery_id_with_another_body_is_422_and_changes_nothing() (+34 more)

### Community 103 - "session.py"
Cohesion: 0.06
Nodes (16): DockerBrowserProvider, BrowserLimits, _docker(), Duplex, _ProcessDuplex, reap_orphans(), dead(), _remove() (+8 more)

### Community 104 - "test_jira_webhook_simulator.py"
Cohesion: 0.09
Nodes (29): build_event(), check_repositories(), check_story(), fetch_issue(), main(), printable(), RefusedError, repository_mappings() (+21 more)

### Community 105 - "ValidationReport"
Cohesion: 0.08
Nodes (31): redact_text(), _check_detail(), error_head(), _failed_commands(), failing_tests(), failure_fingerprint(), is_actionable(), _names() (+23 more)

### Community 106 - "test_job_queue_dynamo.py"
Cohesion: 0.12
Nodes (35): JobStatus, item(), job_id_of(), make(), messages(), _outbox_only(), send(), ShiftedClock (+27 more)

### Community 107 - "test_linux_sandbox_acceptance.py"
Cohesion: 0.11
Nodes (36): _docker_run(), inspect(), mounts(), networks(), _node_sandbox(), test_a_browser_failure_leaves_nothing_of_either_runtime_behind(), test_a_python_failure_leaves_no_browser_resources_behind(), test_concurrent_browser_sessions_share_nothing_and_repeats_do_not_accumulate() (+28 more)

### Community 108 - "PlaywrightDriver"
Cohesion: 0.07
Nodes (8): ADR-018: Host-bound browser credentials, a single login POST, screenshots the model can see, browser evidence, Consequences, Context, Decision, PlaywrightDriver, RunnerError, test_a_header_value_is_reduced_to_a_plain_code(), test_the_proxy_refusal_headers_become_clear_errors()

### Community 109 - "config.py"
Cohesion: 0.07
Nodes (14): open_change_service(), build_attachment_collector(), actor_allowed(), _approval_payload(), ApprovalAuthority, format_timestamp(), _mac(), _settings() (+6 more)

### Community 110 - "test_llm_provider.py"
Cohesion: 0.09
Nodes (33): require_worker_environment(), _build(), build_chat_model(), _floci_bedrock(), bedrock(), floci_bedrock(), s(), test_an_empty_bedrock_endpoint_means_real_bedrock() (+25 more)

### Community 111 - "test_collector_hardening.py"
Cohesion: 0.13
Nodes (33): png_of_size(), artifacts(), att(), collector(), issue(), limits(), manifest(), Reader (+25 more)

### Community 112 - "test_architecture.py"
Cohesion: 0.07
Nodes (30): _imports(), test_application_depends_only_inward(), test_domain_has_no_http_or_web_imports(), test_httpx_is_a_runtime_dependency(), test_no_http_route_exposes_jira_rest(), test_no_http_write_calls_in_jira_integration(), test_the_reporter_only_adds_a_comment(), files() (+22 more)

### Community 113 - "targets.py"
Cohesion: 0.10
Nodes (40): BrowserTarget, extract_targets(), _label_before(), normalize_url(), NormalizedUrl, Outcome, _rank(), _redacted() (+32 more)

### Community 114 - "test_dependency_selection.py"
Cohesion: 0.11
Nodes (42): discover(), _names(), _refused(), test_a_conflict_between_requirements_and_pyproject_groups_surfaces(), test_a_dependency_bearing_or_unparseable_setup_cfg_alone_blocks(), test_a_dev_only_requirements_file_keeps_the_pyproject_selection(), test_a_hostile_setup_cfg_line_is_parsed_in_linear_time(), test_a_huge_dotted_key_is_refused_quickly() (+34 more)

### Community 115 - "pytest"
Cohesion: 0.10
Nodes (30): test_a_refused_workspace_root_names_the_setting_in_the_diagnostic(), Colour, test_decimals_are_plain_strings(), test_json_documents_over_300_kb_are_refused_with_a_domain_error(), test_json_is_compact_and_keeps_key_order_and_unicode(), test_malformed_timestamps_are_corrupt(), test_naive_timestamps_are_refused(), test_numbers_enums_and_uuids_are_validated_on_read() (+22 more)

### Community 116 - "env_contract.py"
Cohesion: 0.09
Nodes (21): main(), DotenvFile, empty_is_unset_keys(), Entry, _env_name(), EnvFileError, forbidden_when_deployed(), _markers() (+13 more)

### Community 117 - "StoryContext"
Cohesion: 0.09
Nodes (35): StoryContext, _attachments_text(), _browser_block(), implementation_system(), implementation_task(), _multi_repo_block(), planning_system(), planning_task() (+27 more)

### Community 118 - "test_portable_paths.py"
Cohesion: 0.10
Nodes (35): ArtifactStorageError, find_repository_root(), _is_regular_file(), ensure_private_root(), _refuse(), storage_root_diagnostic(), test_root_creation_needs_an_existing_parent_and_is_created_private(), checkout() (+27 more)

### Community 119 - "test_queue_stubbed.py"
Cohesion: 0.14
Nodes (38): serialize_item(), claimed(), _client(), condition_failed(), FixedClock, job_item(), message(), receive() (+30 more)

### Community 120 - "fake_github.py"
Cohesion: 0.09
Nodes (26): commit_identity(), CommitIdentity, later_policy(), _no_sleep(), commits(), settings(), test_an_invalid_identity_email_is_refused_without_echoing_it(), test_an_unusable_identity_name_is_refused() (+18 more)

### Community 121 - "s3_artifacts.py"
Cohesion: 0.08
Nodes (20): ArtifactError, ArtifactIntegrityError, ArtifactNotFoundError, ArtifactRedactionError, ArtifactSecretError, ArtifactTooLargeError, prepare_for_storage(), decode_meta() (+12 more)

### Community 122 - "AttemptPointers"
Cohesion: 0.07
Nodes (22): AttemptPointers, DynamoChangeUnitOfWork, _AlreadyRecorded, DynamoUsageStore, _Joins, _order(), test_the_pointer_cache_is_bounded(), test_costs_by_attempt_and_issue_from_the_dynamodb_ledger() (+14 more)

### Community 123 - "make_client"
Cohesion: 0.10
Nodes (29): make_client(), _get(), test_backoff_is_capped(), test_connection_error_retried_then_unavailable(), test_logs_never_contain_secrets(), test_malformed_json(), test_non_json_content_type_rejected(), test_non_object_json_rejected() (+21 more)

### Community 124 - "test_intake_resolution.py"
Cohesion: 0.11
Nodes (27): live_resolver(), repo_state(), ScriptedAccess, mapping_item(), live_coordinator(), test_children_follow_dependencies_then_the_declared_order(), test_every_child_carries_the_target_the_live_check_authorised(), test_more_repositories_than_the_limit_are_refused_without_extra_requests() (+19 more)

### Community 125 - "test_result_capture_fix_wave2.py"
Cohesion: 0.12
Nodes (36): id_hashes(), _baseline(), _collect(), _extract(), _partial(), test_a_baseline_with_collection_errors_keeps_the_files_that_collected(), test_a_change_that_repairs_a_collection_error_passes(), test_a_changed_plugin_file_or_an_incomplete_plugin_list_forces_the_check() (+28 more)

### Community 126 - "test_login_runner.py"
Cohesion: 0.06
Nodes (24): granted(), post(), PostRoute, test_a_route_decision_that_raises_is_a_refusal_never_a_hang(), test_a_valid_login_reaches_the_driver_with_the_default_timeout(), test_credentials_are_scrubbed_from_every_output_the_page_can_influence(), test_get_and_head_still_work_while_a_grant_is_open(), test_login_arguments_are_validated_and_errors_never_echo_values() (+16 more)

### Community 127 - "aws_lambda_function.webhook"
Cohesion: 0.09
Nodes (43): aws_apigatewayv2_api.webhook, aws_apigatewayv2_integration.webhook, aws_apigatewayv2_route.jira, aws_apigatewayv2_stage.default, aws_cloudwatch_log_group.function, aws_iam_role_policy.webhook, aws_iam_role_policy.webhook_secret, aws_iam_role.webhook (+35 more)

### Community 128 - "test_pipeline_floci.py"
Cohesion: 0.10
Nodes (26): docker(), Resources, KillOnFirstCall, main(), all_s3_objects(), assert_token_never_stored(), change_items(), _fresh_cli_settings() (+18 more)

### Community 129 - "DurableJiraReporter"
Cohesion: 0.07
Nodes (5): _final(), 5.7 Dead hooks and maintenance, DurableJiraReporter, JiraReportStore, _Missing

### Community 130 - "WorkspaceHandle"
Cohesion: 0.07
Nodes (10): Future worker deployment (proposed, not implemented), WorkspaceHandle, _empty_directory(), _ids(), Reporter, Runtime, SandboxStarter, Tree (+2 more)

### Community 131 - "test_pytest_env.py"
Cohesion: 0.12
Nodes (32): 7.4.1 Pytest plugins, pytest_env(), _release(), install(), addopts(), async_project(), container_env(), dist() (+24 more)

### Community 132 - "FakeDriver"
Cohesion: 0.14
Nodes (26): FakeDriver, one(), req(), run(), test_bad_arguments(), test_bad_ids_are_invalid_request_with_null_id(), test_close_ends_the_loop_and_later_requests_are_not_answered(), test_driver_errors_keep_their_code() (+18 more)

### Community 133 - "test_provider_payloads.py"
Cohesion: 0.06
Nodes (20): _is_bad_request(), _is_request_too_large(), task_message(), document_name(), test_a_story_without_attachments_has_no_attachment_section(), test_attachments_become_image_and_file_blocks_after_the_text(), test_bedrock_receives_native_image_and_document_blocks(), test_injected_filenames_stay_inside_the_untrusted_frame() (+12 more)

### Community 134 - "CliStores"
Cohesion: 0.09
Nodes (17): ReportClaim, ReportRecord, _changes(), _costs(), _jobs(), _line_buffered_output(), _report_row(), when() (+9 more)

### Community 135 - "ResolverEgress"
Cohesion: 0.09
Nodes (20): build_node_dependency_toolchain(), egress_hosts(), ResolverEgress, _index_reachable(), _ok(), _requirements(), test_a_proxy_left_by_a_sigkilled_worker_is_removed_by_the_next_route(), test_resolver_route_allows_only_the_index_through_the_proxy() (+12 more)

### Community 136 - "test_dependency_manifests.py"
Cohesion: 0.12
Nodes (36): discover_repository_dependencies(), discover_dependencies_from_files(), _reqs(), test_a_constraint_incompatible_with_a_requirement_is_a_conflict(), test_an_unsafe_lock_wins_over_an_unobtainable_target(), test_discover_dependencies_from_files_and_merge(), test_in_memory_mapping_reader_dot_slash_normalization(), test_in_memory_mapping_reader_limits_utf8_and_missing_include() (+28 more)

### Community 137 - "dynamo.py"
Cohesion: 0.08
Nodes (18): e2e_ready(), _empty_bucket(), pytest_collection_modifyitems(), resources(), skip_reason(), _docker(), docker_ready(), pytest_collection_modifyitems() (+10 more)

### Community 138 - "AttachmentGuard"
Cohesion: 0.07
Nodes (20): 6.5 Model providers, 6.7 Tracing, 6. Agent orchestration, Failure policy, Flow, Known live-provider limits (not verified live), Multimodal Jira attachments (design), Not in scope (+12 more)

### Community 139 - "score.py"
Cohesion: 0.13
Nodes (28): _junit(), _terraform(), GateResult, GateSpec, _block(), blocked(), Case, _file_of() (+20 more)

### Community 140 - "DynamoMultiRepoStore"
Cohesion: 0.14
Nodes (15): ReportClaim, parent(), _child(), _child_values(), DynamoMultiRepoStore, _in(), _opt_str(), _Refused (+7 more)

### Community 141 - "SandboxLimits"
Cohesion: 0.09
Nodes (12): WorkspaceRuntimeError, _mkdir_or_disk(), sandbox_run_argv(), SandboxLimits, SandboxManager, test_a_bundled_plugin_runs_async_tests_in_validation_and_the_sandbox(), box(), test_a_read_only_sandbox_refuses_uploads_and_reads_safely() (+4 more)

### Community 142 - "test_image_identity.py"
Cohesion: 0.08
Nodes (23): require_execution_image(), _require_python_image_state(), _has_digest(), image_identity_state(), _parse(), Docker, _settings(), test_a_different_image_id_is_a_mismatch() (+15 more)

### Community 145 - "safety.py"
Cohesion: 0.13
Nodes (24): GitInfo, credentials_are_dummy(), _git(), inspect_safety(), _load(), _place(), _primary(), read_git() (+16 more)

### Community 146 - "test_webhook_ingress_policy.py"
Cohesion: 0.08
Nodes (21): wrapper(), retry_delay(), RetryingService, _full_jitter(), _job_id(), make(), test_a_sigkilled_worker_job_is_reclaimed_once_after_its_lease(), test_randomised_kill_and_restart_loses_no_job_and_never_runs_one_twice_at_once() (+13 more)

### Community 147 - "aws_local_test.py"
Cohesion: 0.11
Nodes (16): check(), check_instance(), check_resources(), check_sandbox(), check_webhook_to_worker(), check_worker(), Instance, instance_volumes() (+8 more)

### Community 148 - "test_docker_workspace.py"
Cohesion: 0.13
Nodes (23): finish(), kill(), _stale_image(), _docker(), docker_ready(), leftovers(), make(), probe() (+15 more)

### Community 149 - "test_preflight.py"
Cohesion: 0.11
Nodes (22): declarations_for(), safe_detail(), Changes, coordinator(), hub(), no_token(), resolver(), test_a_bare_dependency_name_shared_by_two_owners_is_refused() (+14 more)

### Community 150 - "test_execution_adapters.py"
Cohesion: 0.18
Nodes (28): bound_tests(), check(), Counting, engine_run(), FakeChecks, passed_test(), profile(), _settings() (+20 more)

### Community 151 - "CommentJira"
Cohesion: 0.14
Nodes (26): marker(), report_text(), ReportState, test_a_stale_claim_is_recovered_once_and_concurrent_claims_get_one_winner(), CommentJira, Rig, test_a_200_posts_once_with_the_marker_and_settles_posted(), test_a_429_waits_retry_after_then_posts_after_checking_for_the_marker() (+18 more)

### Community 152 - "test_reference_hosts.py"
Cohesion: 0.12
Nodes (30): _hosts(), load_reference_sources(), ReferenceSources, hop(), _public(), site(), handler(), test_a_chain_of_listed_hosts_is_followed() (+22 more)

### Community 153 - "test_resolver_tls.py"
Cohesion: 0.13
Nodes (26): classify_resolver_failure(), corporate_ca_certificates(), ca_file(), _env(), FakeDocker, _mounts(), _pem_certificate(), _preparer() (+18 more)

### Community 154 - "test_change_store_dynamo.py"
Cohesion: 0.13
Nodes (26): attempt_at_plan_approval(), calls(), collection(), seed_request(), service(), StepClock, test_a_base_commit_change_is_refused(), test_a_lost_race_on_the_attempt_is_a_concurrent_modification() (+18 more)

### Community 155 - "unit/test_composition.py"
Cohesion: 0.10
Nodes (18): workspace_reap_policy(), describe(), floci_settings(), stub_tables(), test_a_failing_workspace_reaper_does_not_abort_worker_startup(), test_the_jira_reader_fetches_the_task_options_field_when_configured(), test_the_resume_handler_reports_through_the_cleanup_step_and_knows_the_coordinator(), test_the_worker_does_not_start_with_an_unpriced_fallback_model() (+10 more)

### Community 156 - "pipeline.py"
Cohesion: 0.12
Nodes (17): AcceptanceCommandError, AcceptanceError, CommandResult, checkbox_state(), document_hashes(), _cases(), CommandRunner, _commands() (+9 more)

### Community 157 - "test_execution_release_candidate.py"
Cohesion: 0.12
Nodes (23): _browser_runtime(), build_candidate(), CandidateError, _inspect(), main(), _run_chrome(), browser_docker(), docker() (+15 more)

### Community 158 - "ArtifactStore"
Cohesion: 0.14
Nodes (4): ArtifactStore, TestS3StoreContract, ArtifactBackdoor, ArtifactStoreContract

### Community 159 - "test_execution_image.py"
Cohesion: 0.12
Nodes (25): _dockerfile(), FakeDocker, LabelledDocker, launcher_protocol(), _run(), _settings(), test_an_image_built_before_the_result_protocol_is_outdated_and_rebuilt(), test_an_image_with_the_current_protocol_is_present_and_not_rebuilt() (+17 more)

### Community 160 - "ConfigurationError"
Cohesion: 0.16
Nodes (23): Branch names, Settings you set, execution_adapters(), ConfigurationError, test_the_composition_image_map_is_python_only(), _fresh_manifest_cache(), _manifest(), _no_manifest() (+15 more)

### Community 161 - "json"
Cohesion: 0.09
Nodes (17): acli(), cli(), cli_env(), _env(), test_changes_approve_is_hash_bound_and_sends_the_resume_job(), test_reports_and_the_dlq_are_observable_from_the_cli(), test_without_the_queue_the_resume_job_waits_for_the_relay(), _as_dict() (+9 more)

### Community 162 - "test_multirepo_dynamo.py"
Cohesion: 0.11
Nodes (20): all_items(), child(), count_calls(), FakeClock, finished_parent(), new_parent(), seed_request(), test_a_crashed_in_progress_claim_is_recovered_only_when_stale() (+12 more)

### Community 163 - "test_delivery_evidence.py"
Cohesion: 0.15
Nodes (27): honest(), automatic(), awaiting_final(), forge(), kinds(), _legacy(), on_test(), run() (+19 more)

### Community 164 - "test_blocked_validation.py"
Cohesion: 0.13
Nodes (21): assert_blocked_without_delivery(), bad(), FailingAfterImplementation, implement(), kinds(), on_test(), run(), rig_with() (+13 more)

### Community 165 - "test_settings.py"
Cohesion: 0.13
Nodes (28): s(), test_a_deployed_worker_or_cli_loads_without_the_webhook_keys(), test_a_shells_aws_variables_never_configure_the_application(), test_aws_defaults_name_the_local_resources(), test_aws_resource_names_are_validated(), test_configured_github_outside_development_and_test_requires_a_manual_final_gate(), test_cost_settings_are_read_from_the_environment(), test_cost_settings_default_to_the_documented_values() (+20 more)

### Community 166 - "test_aws_terraform.py"
Cohesion: 0.09
Nodes (20): approval_delete_statements(), delete_item_permitted(), allowed(), run_prepare(), setting_names(), statements(), test_artifacts_are_write_once(), test_delete_item_matches_the_application_access_policy() (+12 more)

### Community 167 - "costs/report.py"
Cohesion: 0.12
Nodes (18): CostQuery, CostRow, _line(), session_summary(), task_report(), Totals, totals(), build_coordinator() (+10 more)

### Community 168 - "test_slice4_config.py"
Cohesion: 0.16
Nodes (25): build_browser_provider(), clean_environment(), settings(), test_a_credentials_file_with_wrong_permissions_stops_start_up(), test_a_credentials_path_with_dotdot_is_refused(), test_a_disabled_browser_builds_nothing_and_never_reads_the_file(), test_a_group_readable_directory_stops_start_up(), test_a_missing_credentials_file_stops_start_up() (+17 more)

### Community 169 - "json_response"
Cohesion: 0.17
Nodes (29): comment_payload(), comments_page(), json_response(), _reader(), test_bad_comment_page_shape(), test_comment_total_cap_marks_truncation(), handler(), test_comments_paginate_with_configured_page_size() (+21 more)

### Community 170 - "test_graphify_hook.py"
Cohesion: 0.20
Nodes (22): repo(), Repo, runs(), test_added_renamed_and_deleted_files_are_reflected(), test_check_fails_when_graphify_fails(), test_check_passes_when_fresh_and_fails_when_stale(), test_commit_all_flag_includes_the_refreshed_graph(), test_commit_without_source_changes_does_not_rebuild() (+14 more)

### Community 171 - "FakeContext"
Cohesion: 0.08
Nodes (5): FakeBrowser, FakeContext, _Loc, _LoginPage, __aenter__()

### Community 172 - "test_workflow_browser.py"
Cohesion: 0.16
Nodes (24): FakeProvider, rig_for(), status(), test_a_browser_that_cannot_start_also_hides_the_credential_references(), test_a_browser_that_cannot_start_does_not_fail_the_attempt(), test_a_cleanup_failure_after_the_agent_finished_keeps_the_result(), test_a_labelled_target_gets_one_fresh_session_per_phase_run(), test_a_phase_timeout_still_closes_the_session() (+16 more)

### Community 173 - "PriceTable"
Cohesion: 0.12
Nodes (13): bedrock_base_model(), CallCost, ModelPricing, PriceTable, TokenUsage, build_price_table(), test_bedrock_usage_and_ids_are_understood(), test_haiku_long_prompt_pricing_counts_cache_reads_and_writes_in_the_prompt() (+5 more)

### Community 174 - "test_browser_release.py"
Cohesion: 0.18
Nodes (21): _fresh_cache(), _image_of(), _manifest(), Probe, _settings(), _start(), test_a_local_image_that_is_not_the_approved_artifact_is_refused(), test_a_manifest_edited_after_start_does_not_change_what_runs() (+13 more)

### Community 175 - "2.2 Worker (`worker_app`, `composition.py:517-664`)"
Cohesion: 0.09
Nodes (21): 2.2 Worker (`worker_app`, `composition.py:517-664`), 6.6 Cost ledger and budget, Bedrock (staging and production), Capture, Limitations, LLM API usage and cost tracking, Persistence and idempotency, Pricing (+13 more)

### Community 176 - "build_browser_tools"
Cohesion: 0.13
Nodes (25): Optional: investigate a website the issue names, 15. Slice 3: agent tools, Story targets and worker wiring (implemented), 20. Combined Python + browser boundary review (policy changes), 7. Agent tools (smallest surface), build_browser_tools(), browser_click(), browser_console(), browser_fill() (+17 more)

### Community 177 - "test_env_scripts.py"
Cohesion: 0.23
Nodes (25): assert_no_values(), files(), run(), test_a_file_that_is_not_utf8_is_reported_by_path_only(), test_an_advanced_setting_is_known_and_survives_a_sync(), test_an_empty_required_key_counts_as_missing(), test_an_unclosed_quote_never_turns_value_lines_into_key_names(), test_apply_backs_up_and_rewrites_with_the_example_comments() (+17 more)

### Community 178 - "graphify-validation.yml"
Cohesion: 0.08
Nodes (30): concurrency, cancel-in-progress, group, if, runs-on, steps, timeout-minutes, jobs (+22 more)

### Community 179 - "test_model_fallback.py"
Cohesion: 0.14
Nodes (18): tool(), build_fallback_model(), answer(), down(), note(), plan_answer(), provider(), respond() (+10 more)

### Community 180 - "aws/outputs.tf"
Cohesion: 0.11
Nodes (30): aws_cloudwatch_log_group.worker, aws_cloudwatch_metric_alarm.jobs_dlq, aws_dynamodb_table.this, aws_iam_role_policy.worker, aws_s3_bucket_lifecycle_configuration.this, aws_s3_bucket_public_access_block.this, aws_s3_bucket_server_side_encryption_configuration.this, aws_s3_bucket.this (+22 more)

### Community 181 - "test_local_status.py"
Cohesion: 0.16
Nodes (20): main(), _client(), _default_queue_name(), _missing(), _outbox_client(), _queue_stub(), _queue_with(), _Stub (+12 more)

### Community 182 - "test_a_rate_limited_reference_stores_nothing_and_retries_the_intake_job"
Cohesion: 0.09
Nodes (13): annotations(), mappings_of(), selected(), _never(), Resolver, target_of(), test_a_blocked_multi_repository_intake_is_reported_once(), get_issue() (+5 more)

### Community 183 - "test_delivery_eligibility.py"
Cohesion: 0.21
Nodes (24): _evidence(), passed(), baseline(), refusals(), _runner(), test_a_blocked_source_coverage_check_is_refused_whatever_the_decision(), test_a_legacy_report_is_refused_first_as_missing_evidence(), test_a_legacy_report_without_evidence_is_never_deliverable() (+16 more)

### Community 184 - "environment"
Cohesion: 0.07
Nodes (29): name, FLOCI_DEFAULT_REGION, FLOCI_SERVICES_DOCKER_NETWORK, FLOCI_SERVICES_UI_BIND_ADDRESS, FLOCI_SERVICES_UI_IMAGE, FLOCI_STORAGE_MODE, FLOCI_STORAGE_PERSISTENT_PATH, FLOCI_STORAGE_SERVICES_DYNAMODB_ITEM_LAYOUT (+21 more)

### Community 185 - "WorkflowState"
Cohesion: 0.19
Nodes (4): Nodes, _out(), WorkflowSteps, WorkflowState

### Community 186 - "test_costs.py"
Cohesion: 0.17
Nodes (17): anthropic_message(), _error_response(), handler(), MemoryQuery, MemoryStore, result(), _scenario(), test_a_failed_call_without_streamed_usage_is_unknown_and_adds_nothing_known() (+9 more)

### Community 187 - "acca_pytest_launcher.py"
Cohesion: 0.11
Nodes (11): encode_frame(), _fail(), id_hash(), id_key(), ids_digest(), _inside(), main(), node_hash() (+3 more)

### Community 188 - "browser-image-release.yml"
Cohesion: 0.07
Nodes (28): concurrency, cancel-in-progress, group, defaults, run, BUILDX_NO_DEFAULT_ATTESTATIONS, REFERENCE, jobs (+20 more)

### Community 189 - "execution-image-release.yml"
Cohesion: 0.07
Nodes (28): concurrency, cancel-in-progress, group, defaults, run, BUILDX_NO_DEFAULT_ATTESTATIONS, REFERENCE, jobs (+20 more)

### Community 190 - "node-image-release.yml"
Cohesion: 0.07
Nodes (28): concurrency, cancel-in-progress, group, defaults, run, BUILDX_NO_DEFAULT_ATTESTATIONS, REFERENCE, jobs (+20 more)

### Community 191 - "GateStatus"
Cohesion: 0.18
Nodes (21): decide(), GateStatus, _filled(), _gate(), _replace(), test_a_blocked_mandatory_gate_is_blocked(), test_a_complete_local_pass_is_approved(), test_a_duplicate_gate_is_incomplete() (+13 more)

### Community 192 - "Architecture decisions (owner-approved 2026-11-25)"
Cohesion: 0.08
Nodes (20): Architecture decisions (owner-approved 2026-11-25), Execution sandbox acceptance (2026-12-09), Local AWS emulator (2026-11-27), Persistence on DynamoDB, SQS and S3 (2026-11-27), Platform test result capture (2026-12-05), Review feedback (2026-12-04), SDK finding recorded during implementation, Simplified repository resolution (2026-12-02) (+12 more)

### Community 193 - "test_agent_integration.py"
Cohesion: 0.11
Nodes (15): story(), test_a_multi_repository_run_is_told_what_the_other_repositories_are_for(), test_a_single_repository_run_is_told_what_its_repository_is_for(), test_nothing_is_added_without_a_mapping(), build(), captured(), _Session, settings() (+7 more)

### Community 194 - "headers"
Cohesion: 0.26
Nodes (24): RejectionCode, test_a_signed_webhook_is_one_dynamodb_transaction(), body_bytes(), headers(), make(), reject_code(), test_content_type_must_be_json(), test_delivery_id_missing_or_malformed_rejected() (+16 more)

### Community 195 - "InMemoryWebhookRepository"
Cohesion: 0.13
Nodes (17): WebhookHandler, InMemoryWebhookRepository, _Exploding, handler(), json_logging(), _LoopRecordingRepository, repo(), service() (+9 more)

### Community 196 - "mapper.py"
Cohesion: 0.13
Nodes (18): _custom_field(), _internal_note(), _is_option(), map_attachments(), map_comment(), map_project(), map_user(), _name() (+10 more)

### Community 197 - "jira.py"
Cohesion: 0.13
Nodes (15): JiraCloudSignatureVerifier, adf(), sign(), test_altered_body_mismatch(), test_malformed_signature(), test_missing_signature(), test_rejects_short_secret(), test_unicode_payload_over_exact_utf8_bytes() (+7 more)

### Community 198 - "support/crash_worker.py"
Cohesion: 0.15
Nodes (16): entries(), recover(), root(), run_worker(), test_a_crash_after_publication_is_reused_after_verification(), test_a_crash_before_publication_leaves_nothing_usable(), test_a_crashed_partial_bundle_never_verifies_as_a_cache_entry(), test_two_worker_processes_prepare_the_same_set_concurrently() (+8 more)

### Community 199 - "test_paths_fs_policy.py"
Cohesion: 0.12
Nodes (15): DirectoryBaseline, base(), test_a_fifo_in_a_tree_never_blocks_a_read_or_a_write(), test_create_never_overwrites_and_modify_needs_an_existing_file(), test_directory_baseline_refuses_symlinks_and_oversize_trees(), test_directory_baseline_streams_files_and_skips_git(), test_manifest_hashes_files_and_fails_closed_on_special_entries(), test_manifest_limits() (+7 more)

### Community 200 - "test_repair_cycles.py"
Cohesion: 0.20
Nodes (19): assert_not_delivered(), automatic(), bad(), kinds(), run(), test_a_change_that_passes_first_time_spends_no_repair_cycle(), test_a_failed_run_still_records_its_usage(), implement() (+11 more)

### Community 201 - "logged_in_driver"
Cohesion: 0.09
Nodes (11): _finish(), Browser, Cdp, Context, Log, logged_in_driver(), _new_page(), _noop() (+3 more)

### Community 202 - "map_issue"
Cohesion: 0.16
Nodes (18): map_issue(), adf(), issue_payload(), user(), test_client_refuses_non_api_paths(), test_custom_field_list_members(), test_default_jitter_is_bounded(), test_non_dict_user_and_project_are_none() (+10 more)

### Community 203 - "test_webhook_items.py"
Cohesion: 0.13
Nodes (13): new_job(), NewJob, accepted(), FixedClock, issue_taken(), _no_sleep(), stubbed(), test_a_missing_guard_after_a_cancellation_is_a_persistence_error() (+5 more)

### Community 204 - "lambda_handler.py"
Cohesion: 0.15
Nodes (10): error_body(), result_body(), _event_parts(), _headers(), _method(), _Refused, _request_id(), _response() (+2 more)

### Community 205 - "_SafeRepoReader"
Cohesion: 0.12
Nodes (6): DirEntry, _dir_entry(), _SafeRepoReader, validate_manifest_relpath(), _directory_tree(), MappingRepoReader

### Community 207 - "build_github_auth"
Cohesion: 0.10
Nodes (13): 9. Durable Jira reporting, build_dependency_preparer(), build_github_auth(), build_jira_reporter(), build_sandbox_manager(), build_workspace_runtime(), dependency_root(), test_acceptance_can_build_no_publisher_and_no_reporter() (+5 more)

### Community 208 - "DynamoDB data model, job model and checkpointer"
Cohesion: 0.08
Nodes (25): 10.1 DynamoDB (`docs/services/dynamodb.md` at 2.5.0), 10.2 SQS and S3 (used by the job model and artifact store), 10.3 Bedrock Runtime (`docs/services/bedrock-runtime.md` at 2.5.0), 10.4 Gaps to design and test around, 10. Floci 2.5.0 verification, 11. LLM modes, 12. Where data lives, 13. Cost (+17 more)

### Community 209 - "test_teardown_shield.py"
Cohesion: 0.15
Nodes (12): drain_teardowns(), tear_down(), _teardown_done(), Runtime, Sandboxes, test_a_second_cancellation_cannot_interrupt_the_teardown(), test_a_teardown_cut_off_by_cancellation_can_be_awaited_before_the_loop_closes(), test_both_steps_run_in_order() (+4 more)

### Community 210 - "test_pipeline.py"
Cohesion: 0.22
Nodes (15): h2_status(), test_a_marked_checkbox_is_still_not_granted_by_the_pipeline(), test_a_passing_report_does_not_authorize_anthropic_github_aws_or_h2(), FakeRunner, git_info(), settings(), test_a_changed_owner_document_blocks_the_run(), test_a_failing_suite_stays_blocked_and_owner_stays_unauthorized() (+7 more)

### Community 211 - "_env.sh"
Cohesion: 0.15
Nodes (20): ensure_queue(), queue_attribute(), 10-sqs.sh script, 20-s3.sh script, create_table(), ensure_table(), gsi_layout(), 60-dynamodb.sh script (+12 more)

### Community 212 - "test_node_checks_docker.py"
Cohesion: 0.18
Nodes (15): _check(), baseline(), _docker(), docker_ready(), _pkg(), test_a_failing_lint_is_blamed_on_the_change_only_when_the_base_passes(), test_a_js_file_with_jsx_defers_to_the_repository_script(), test_a_jsx_change_is_judged_by_the_repository_lint_script_in_the_sandbox() (+7 more)

### Community 213 - "test_stored_target.py"
Cohesion: 0.18
Nodes (14): RefusingPublisher, run(), test_a_branch_pushed_by_an_earlier_delivery_run_is_still_named(), test_a_failure_after_the_branch_was_pushed_names_the_branch(), test_a_failure_before_any_branch_still_says_no_branch_exists(), test_a_grant_revoked_before_publishing_reaches_no_publisher(), test_a_grant_revoked_before_the_baseline_stops_without_a_workspace(), test_a_missing_write_permission_is_terminal_and_names_the_permission() (+6 more)

### Community 214 - "aws_instance.worker"
Cohesion: 0.15
Nodes (23): aws_iam_instance_profile.worker, aws_iam_role_policy_attachment.worker_ssm, aws_iam_role.worker, aws_instance.worker, aws_s3_object.source, aws_security_group.worker, aws_vpc_security_group_egress_rule.worker, data.aws_iam_policy_document.assume_ec2 (+15 more)

### Community 216 - "test_private_policy.py"
Cohesion: 0.16
Nodes (17): judged(), parse_policy(), policy_for(), test_a_named_host_cannot_move_to_other_private_addresses_during_the_session(), test_a_private_address_the_issue_does_not_name_is_refused(), test_a_target_of_the_issue_may_resolve_to_any_private_form(), test_a_target_that_also_resolves_publicly_may_not_reach_private_addresses(), test_an_http_target_may_upgrade_to_https_but_not_the_reverse() (+9 more)

### Community 217 - "JiraOutcomeReporter"
Cohesion: 0.12
Nodes (7): _adf(), _adf_text(), _classify(), JiraOutcomeReporter, _retry_after(), jira_reporter(), test_adf_always_has_a_block_node_even_for_blank_text()

### Community 218 - "test_resolver_tls_docker.py"
Cohesion: 0.17
Nodes (13): Index, Pki, _preparer(), _request(), _requirements(), _run(), test_the_coding_sandbox_has_no_network(), test_with_the_corporate_ca_hash_verification_still_fails_closed() (+5 more)

### Community 219 - "test_verify_cli.py"
Cohesion: 0.18
Nodes (12): hub(), run(), settings(), test_a_missing_or_invalid_pat_fails_without_echoing_it(), test_a_next_page_on_another_host_is_refused(), test_a_transport_failure_is_sanitised(), test_an_unparseable_next_link_is_a_typed_failure_without_a_traceback(), test_json_output_is_one_document_without_the_token() (+4 more)

### Community 220 - "aws/variables.tf"
Cohesion: 0.16
Nodes (20): data.aws_vpc.worker, Terraform module: infra/terraform/aws, local.worker_environment, module.webhook, provider.aws, var.app_env, var.aws_region, var.browser_enabled (+12 more)

### Community 221 - "ResumeHandler"
Cohesion: 0.11
Nodes (8): ADR-015: DynamoDB, SQS and S3 as the application's persistence, Bedrock through Floci: canary (2026-11-27, owner-approved), Consequences, Context, Decision, Rejected alternatives, ChildHandler, ResumeHandler

### Community 222 - "test_node_dependency_preparer.py"
Cohesion: 0.20
Nodes (13): project_request(), classify_npm_failure(), FakeDocker, preparer(), test_a_bundle_root_below_a_symlinked_directory_still_verifies(), test_a_failed_npm_ci_reports_a_fixed_code_never_its_output(), test_a_link_that_leaves_the_tree_is_still_refused(), test_a_modified_lockfile_is_never_published() (+5 more)

### Community 223 - "test_workspace_reaper_dynamo.py"
Cohesion: 0.23
Nodes (10): claimed(), JobClaim, now(), test_a_completed_job_removes_and_an_unreadable_state_skips(), test_a_lease_held_by_another_worker_is_kept(), test_an_active_lease_keeps_and_an_expired_one_removes(), test_an_expired_lease_within_the_grace_is_kept(), World (+2 more)

### Community 224 - "test_workspace_limits_docker.py"
Cohesion: 0.22
Nodes (13): assert_hardened(), Box, box(), _docker(), docker_ready(), inspect(), make(), sandbox() (+5 more)

### Community 225 - "test_node_image_release_workflow.py"
Cohesion: 0.14
Nodes (16): _steps(), test_checkout_does_not_keep_the_token(), test_every_third_party_action_is_pinned_to_a_full_commit_sha(), test_exactly_one_published_digest_is_required(), test_it_deploys_nothing_approves_nothing_and_writes_to_no_repository(), test_it_runs_the_existing_harness_unchanged_and_requires_linux(), test_only_the_node_image_is_built_tagged_or_pushed(), test_the_evidence_is_kept_even_when_a_step_fails() (+8 more)

### Community 226 - "test_execution_references.py"
Cohesion: 0.20
Nodes (18): check(), run(), test_a_deleted_module_still_loaded_by_name_is_blocked(), test_a_hidden_assertion_or_an_aliased_block_is_not_evidence(), test_a_launch_inside_a_test_that_cannot_pass_is_not_evidence(), test_a_literal_dynamic_reference_links_the_module(), test_a_load_whose_failure_is_expected_or_swallowed_is_not_evidence(), test_a_test_helper_that_runs_the_command_counts() (+10 more)

### Community 227 - "Local end-to-end run: one real Jira issue, one command"
Cohesion: 0.10
Nodes (21): Approval signing key, Approvals, reports and failed jobs, Command reference, Dry run, then the real run, Duplicates, `.env` settings for a real run, Issue Summary, Jira issues, runs and results (+13 more)

### Community 228 - "browser_tools.py"
Cohesion: 0.14
Nodes (12): allowed_origins(), render(), lines(), render(), _origin(), _sensitive_path(), fetch_reference(), one_line() (+4 more)

### Community 229 - "doctor.py"
Cohesion: 0.20
Nodes (10): arch_label(), ca_status(), check_docker(), check_uv(), classify_error(), find_python(), find_tool(), main() (+2 more)

### Community 230 - "test_report_attachment_section.py"
Cohesion: 0.21
Nodes (11): AttachmentNote, attachment_report_section(), _shown_type(), _Attachments, _report(), _rig(), test_an_unreadable_manifest_does_not_block_the_report(), test_an_untrusted_mime_type_is_shown_only_as_a_plain_type() (+3 more)

### Community 231 - "browser_app.py"
Cohesion: 0.12
Nodes (3): Handler, _redirect(), Handler

### Community 232 - "acceptance/report.py"
Cohesion: 0.19
Nodes (13): owner_authorization(), AcceptanceReport, _actual(), build_report(), _focus(), _gate(), _handoff(), _matrix() (+5 more)

### Community 233 - "task_options.py"
Cohesion: 0.17
Nodes (9): add(), changeset_violations(), is_test_path(), plan_violations(), TaskOptionViolation, test_non_test_paths(), test_test_paths(), test_with_add_tests_test_files_may_change() (+1 more)

### Community 234 - "test_browser_image_release_workflow.py"
Cohesion: 0.15
Nodes (14): _steps(), test_checkout_does_not_keep_the_token(), test_every_third_party_action_is_pinned_to_a_full_commit_sha(), test_exactly_one_published_digest_is_required(), test_it_deploys_nothing_approves_nothing_and_writes_to_no_repository(), test_it_runs_the_existing_harness_unchanged_and_requires_linux(), test_the_evidence_is_kept_even_when_a_step_fails(), test_the_image_is_built_once_and_only_in_the_publish_job() (+6 more)

### Community 235 - "test_execution_image_release_workflow.py"
Cohesion: 0.15
Nodes (14): _steps(), test_checkout_does_not_keep_the_token(), test_every_third_party_action_is_pinned_to_a_full_commit_sha(), test_exactly_one_published_digest_is_required(), test_it_deploys_nothing_approves_nothing_and_writes_to_no_repository(), test_it_runs_the_existing_harness_unchanged_and_requires_linux(), test_the_evidence_is_kept_even_when_a_step_fails(), test_the_image_is_built_once_and_only_in_the_publish_job() (+6 more)

### Community 236 - "test_linux_sandbox_workflow.py"
Cohesion: 0.10
Nodes (4): test_every_approved_image_is_pulled_by_digest_and_never_built(), test_every_third_party_action_is_pinned_to_a_full_commit_sha(), test_it_runs_on_a_hosted_ubuntu_runner_with_a_timeout(), test_it_touches_no_secret_deployment_or_repository_write_path()

### Community 237 - "Advanced: the default is fine"
Cohesion: 0.11
Nodes (15): 6.1 Approval gates, Advanced: the default is fine, Agent loop semantics, Budgets and limits, Common (all processes), GitHub, Jira REST, Lambda webhook intake (+7 more)

### Community 238 - "check_execution_image.py"
Cohesion: 0.21
Nodes (9): build_argv(), ca_file(), _dotenv_value(), expected_protocol(), image_protocol(), inspect_image(), main(), resolve_image() (+1 more)

### Community 239 - "acceptance/runner.py"
Cohesion: 0.15
Nodes (7): guard_argv(), SubprocessRunner, test_a_timeout_is_exit_124(), test_apply_push_and_vendor_hosts_are_refused(), test_catalog_commands_are_allowed_and_do_not_apply(), test_child_processes_see_no_vendor_credentials(), test_terraform_gate_initialises_each_root_without_a_backend_before_validate()

### Community 240 - "._start"
Cohesion: 0.15
Nodes (3): _labels(), _ro_mount(), test_runner_stderr_is_logged_as_a_size_never_as_text()

### Community 241 - "to_rich_text"
Cohesion: 0.29
Nodes (17): to_rich_text(), _doc(), _p(), _t(), test_depth_limit_does_not_recurse_forever(), test_injection_text_is_plain_data(), test_inline_nodes(), test_lists_code_rule_and_breaks() (+9 more)

### Community 242 - "test_browser_login_redirect_docker.py"
Cohesion: 0.19
Nodes (11): bodies(), login(), _requirements(), test_a_307_or_308_answer_to_the_login_post_never_repeats_the_password(), test_a_get_redirect_chain_to_a_state_changing_path_never_reaches_it(), test_a_redirect_of_the_login_post_to_a_state_changing_path_is_not_followed(), test_a_second_submit_button_with_a_state_changing_query_makes_it_no_login_form(), test_the_plain_login_still_signs_in_with_exactly_one_post() (+3 more)

### Community 244 - "RepositoryTarget"
Cohesion: 0.16
Nodes (5): Decision, PullRequestReader, repository_uuid(), RepositoryTarget, target()

### Community 245 - "test_sandbox_cleanup.py"
Cohesion: 0.20
Nodes (7): _PlantsEntry, _Raises, test_an_agent_created_link_or_special_file_fails_the_attempt_closed(), test_the_sandbox_and_workspace_are_cleaned_when_the_agent_raises(), test_the_sandbox_and_workspace_are_cleaned_when_the_phase_is_cancelled(), _to_implementation(), _workspaces()

### Community 246 - "CostReporter"
Cohesion: 0.16
Nodes (6): CostReporter, run(), test_failed_task_report_prints_its_accumulated_cost(), status(), test_paused_attempts_are_not_reported_until_they_finish(), test_worker_restart_recovers_session_and_task_totals_from_persisted_records()

### Community 247 - "python_toolchain.py"
Cohesion: 0.16
Nodes (5): dependency_args(), container_env(), launcher_argv(), PythonContainerToolchain, runs_pytest()

### Community 248 - "Page"
Cohesion: 0.26
Nodes (14): collect_pages(), Page, _fetcher(), fetch(), test_collects_all_pages(), test_empty_first_page(), fetch(), test_exact_boundary_is_not_truncated() (+6 more)

### Community 249 - "test_bedrock_proxy.py"
Cohesion: 0.20
Nodes (9): _docker(), _image(), Proxy, proxy(), read_file(), settings(), test_a_stream_is_translated_into_bedrock_events(), test_the_proxy_url_is_loopback_so_nothing_leaves_the_machine() (+1 more)

### Community 250 - "test_node_image_docker.py"
Cohesion: 0.20
Nodes (11): _docker(), docker_ready(), _exec(), sandbox(), test_a_python_image_is_never_taken_for_the_node_image(), test_node_options_are_empty_in_the_sandbox(), test_the_effective_controls_are_recorded_for_the_linux_acceptance_run(), test_the_fixed_npm_environment_takes_effect_and_runs_offline() (+3 more)

### Community 251 - "lambda_handler"
Cohesion: 0.18
Nodes (13): 1.1 Package tree, 1.2 Entry points, 1. Repository and module architecture, lambda_handler(), reset(), test_a_deployed_cold_start_without_webhook_config_is_503_and_retried(), test_a_deployed_lambda_without_webhook_config_refuses_to_start(), test_a_settings_failure_before_logging_is_configured_logs_one_json_line() (+5 more)

### Community 252 - "S2138: dynamic browser access (architecture)"
Cohesion: 0.12
Nodes (17): 10. Downloads and uploads, 11. Events, 12. Limitations (stated up front), 13. Official documentation checked (and what it changed), 14. Slice 2: the browser runtime (implemented and verified on real Docker), 16. Security close-out (read-only browsing and denied host addresses), 18. AWS deployment notes (browser), 1. Goal and non-goals (+9 more)

### Community 253 - "with"
Cohesion: 0.15
Nodes (17): GITHUB_TOKEN, IMAGE_PIN_SOURCE, steps, env, id, if, name, run (+9 more)

### Community 254 - "with"
Cohesion: 0.15
Nodes (17): GITHUB_TOKEN, IMAGE_PIN_SOURCE, steps, env, id, if, name, run (+9 more)

### Community 255 - "with"
Cohesion: 0.15
Nodes (17): GITHUB_TOKEN, IMAGE_PIN_SOURCE, steps, env, id, if, name, run (+9 more)

### Community 256 - "floci"
Cohesion: 0.12
Nodes (16): name, name, FLOCI_SERVICES_DOCKER_NETWORK, FLOCI_SERVICES_UI_ENABLED, container_name, environment, networks, ports (+8 more)

### Community 257 - "parse_task_options"
Cohesion: 0.27
Nodes (10): parse_task_options(), TaskOptionError, checkboxes(), issue_with(), test_a_value_that_is_not_an_option_list_is_refused(), test_an_unknown_label_is_a_typed_refusal(), test_missing_null_or_empty_is_no_option_so_no_tests(), test_the_add_tests_checkbox_is_the_one_option() (+2 more)

### Community 258 - "test_settings_docs.py"
Cohesion: 0.22
Nodes (13): configuration_rows(), documented_names(), env_name(), example_blocks(), secret_names(), setting_names(), test_env_example_assigns_a_short_list_of_settings_once_each(), test_env_example_offers_the_optional_settings_commented_out() (+5 more)

### Community 259 - "ADR-010: Dynamic dependency provisioning by trusted infrastructure"
Cohesion: 0.12
Nodes (16): ADR-010: Dynamic dependency provisioning by trusted infrastructure, Alternatives, Amendment: manifest discovery (2026-12-04), Context, Decision, Hardening and verified behaviour (2026-11-26), Implemented form, Interim change already made (within current C2) (+8 more)

### Community 260 - "Operations runbook: local commands and troubleshooting"
Cohesion: 0.12
Nodes (16): 1. Daily commands, 3. How to read a failed issue, 4. Issue attachments: skipped files and attachment failures, 5. Why the draft PR line can be empty in `run-issue`, 6. Workspace limits and the workspace reaper, 7. Agent loop: repair cycles, budgets and retries, 8. Review revisions (`/revise`, ADR-022), Commit identity (+8 more)

### Community 261 - "linux-sandbox-acceptance.yml"
Cohesion: 0.12
Nodes (15): runs-on, timeout-minutes, concurrency, cancel-in-progress, group, defaults, run, jobs (+7 more)

### Community 263 - "LlmCallRecord"
Cohesion: 0.17
Nodes (3): LlmCallRecord, MemoryStore, AcceptingStore

### Community 264 - "test_command_policy.py"
Cohesion: 0.26
Nodes (13): check(), test_allowed_commands(), test_bad_cwd(), test_cross_family_executables_are_rejected(), test_cwd_ok(), test_denied_commands(), test_empty_argv(), test_environment_is_allow_listed() (+5 more)

### Community 265 - "DockerSandbox"
Cohesion: 0.18
Nodes (7): DockerSandbox, _docker(), docker_ready(), leftovers(), start(), test_the_planning_sandbox_cannot_change_the_workspace(), test_the_sandbox_is_isolated_and_bounded()

### Community 266 - "steps"
Cohesion: 0.13
Nodes (15): steps, IMAGE_PIN_SOURCE, REQUIRE_DOCKER, env, if, name, run, uses (+7 more)

### Community 267 - "esm/package.json"
Cohesion: 0.15
Nodes (11): yocto-queue, ms, q, dependencies, ms@2.1.3, yocto-queue@1.1.1, ms, name (+3 more)

### Community 268 - "UUID"
Cohesion: 0.16
Nodes (3): AttemptGetter, AttemptStatusReader, Clock

### Community 269 - "branch.py"
Cohesion: 0.22
Nodes (8): branch_name(), checked_branch_format(), _fill(), is_delivery_branch(), _valid_ref(), valid_default_branch(), test_a_key_too_long_for_the_limit_is_refused(), test_jira_text_that_is_not_an_issue_key_is_never_put_into_a_name()

### Community 270 - "test_composition_floci.py"
Cohesion: 0.23
Nodes (8): _count(), handler(), _items(), _settings(), test_a_filled_copy_of_env_example_starts_a_worker(), test_the_worker_app_enters_and_exits_cleanly_against_floci(), test_the_worker_refuses_to_start_on_a_missing_checkpoint_table(), worker_settings()

### Community 271 - "test_node_lock.py"
Cohesion: 0.33
Nodes (11): entry(), lock(), refusal(), test_a_bundled_package_without_a_source_is_part_of_its_parent(), test_a_link_a_workspace_and_an_entry_without_a_source_are_refused(), test_a_lock_larger_than_the_limit_is_refused(), test_a_malformed_lock_is_refused(), test_a_missing_or_weak_integrity_is_refused() (+3 more)

### Community 272 - "._generate"
Cohesion: 0.15
Nodes (3): _bedrock_error(), _generate(), _generate()

### Community 273 - "Getting started: setup and run"
Cohesion: 0.14
Nodes (14): 10. Local POC demo on Floci, 1. Prerequisites, 2. Install and configure, 3. Local AWS (Floci), images and the webhook Lambda, 4. Jira webhook, 5. Choose repositories (no registration), 6. Run the worker, 7. Create an issue (+6 more)

### Community 274 - "Multi-repository issues"
Cohesion: 0.14
Nodes (14): Choosing repositories: Summary keywords, Cross-repository contracts, Declaration format, Description annotations (optional), Failure codes, Failures, retries and idempotency, Jira reporting (parent issue), Lifecycle (+6 more)

### Community 275 - "test_default_on.py"
Cohesion: 0.19
Nodes (4): settings(), test_a_deployment_that_configured_no_browser_image_starts_without_a_browser(), test_an_issue_without_a_website_never_needs_the_browser_image(), test_the_browser_is_on_by_default()

### Community 276 - "Code graph (Graphify)"
Cohesion: 0.15
Nodes (12): Changing the Graphify version, CI validation (opt-in), Code graph (Graphify), Commands, Limits, Merge conflicts, Normal use, Required check (administrators) (+4 more)

### Community 277 - "require_browser_image"
Cohesion: 0.23
Nodes (8): 19. Browser image release identity (implemented; the manifest `release/browser-image.json` is committed), _browser_image(), browser_in_use(), _browser_manifest(), _release_enforced(), require_browser_image(), _require_browser_reference(), BrowserReleaseManifest

### Community 278 - "DeliveryOutcomeUnknownError"
Cohesion: 0.20
Nodes (6): 6.2 Refusal, retry and failure paths, 6. End-to-end workflow, 5.4 Retries and failure, Failure, retry and idempotency, DeliveryOutcomeUnknownError, FailureReportError

### Community 279 - "local/main.tf"
Cohesion: 0.27
Nodes (9): aws_dynamodb_table.local, aws_s3_bucket.artifacts, aws_sqs_queue.jobs, aws_sqs_queue.jobs_dlq, Terraform module: infra/terraform/local, local.dynamodb_tables, local.prefix, provider.aws (+1 more)

### Community 280 - "ts/package.json"
Cohesion: 0.20
Nodes (11): @types/node, typescript, devDependencies, @types/node@22.9.0, typescript@5.6.3, name, private, scripts (+3 more)

### Community 281 - "egress_proxy.py"
Cohesion: 0.30
Nodes (6): decide(), global_addresses(), handle(), log(), main(), pipe()

### Community 282 - "test_jira_report_dynamo.py"
Cohesion: 0.26
Nodes (7): rig(), test_a_permanent_failure_is_recorded_once(), test_a_report_is_stored_before_the_post_and_settles_out_of_the_retry_index(), test_cancel_settles_only_a_pending_report(), test_requeue_refuses_a_cancelled_report(), test_requeue_sends_only_a_permanent_failure_back_to_the_retry_index(), test_transient_rounds_are_retried_from_the_index_and_bounded()

### Community 283 - "main"
Cohesion: 0.29
Nodes (6): main(), run(), _report(), test_a_blocked_report_exits_1(), test_acceptance_without_a_command_exits_2(), test_local_exits_0_only_for_technical_approval()

### Community 284 - "adf.py"
Cohesion: 0.41
Nodes (7): _attr(), _blocks(), _children(), _inline(), _list(), _render(), _State

### Community 285 - "tests/conftest.py"
Cohesion: 0.24
Nodes (6): _isolated_cwd(), _no_real_github_or_jira(), guarded(), guarded_async(), _refuse_vendors(), settings()

### Community 287 - "test_e2e_support.py"
Cohesion: 0.26
Nodes (5): _docker(), ready(), test_a_live_sandbox_is_a_skip_with_a_reason(), test_everything_ready_means_no_skip(), test_missing_prerequisites_are_skips_with_a_reason()

### Community 288 - "test_mappings_cli.py"
Cohesion: 0.44
Nodes (8): listed(), run(), table(), test_a_second_add_fails_and_keeps_the_first(), test_add_list_update_disable_and_enable(), test_an_invalid_keyword_and_an_empty_update_are_refused(), test_an_invalid_repository_is_never_stored(), test_an_unknown_keyword_fails_and_creates_nothing()

### Community 289 - "test_issue_targets.py"
Cohesion: 0.29
Nodes (8): story(), test_a_documentation_link_in_the_environment_field_is_not_a_target(), test_a_url_in_the_environment_field_is_a_target(), test_an_ordinary_international_name_is_still_accepted(), test_every_issue_type_keeps_its_environment_field(), test_targets_of_both_fields_are_merged_and_deduplicated(), test_the_session_is_opened_for_exactly_the_issues_targets(), urls()

### Community 290 - "test_table_schema.py"
Cohesion: 0.24
Nodes (7): _index_keys(), projections(), schema(), test_both_tables_are_on_demand_standard_class(), test_no_index_projects_all_attributes(), test_terraform_and_bootstrap_enable_the_same_ttl_attributes(), test_terraform_decodes_the_same_schema_files()

### Community 291 - "execution_families"
Cohesion: 0.25
Nodes (7): Node.js adapter (2026-12-12), execution_families(), accepted_languages(), _settings(), test_a_typecheck_script_is_read_from_package_json(), test_with_a_node_image_the_node_adapter_derives_every_part(), test_without_a_node_image_only_python_is_registered()

### Community 292 - "Docker debugging"
Cohesion: 0.18
Nodes (10): AWS CLI against Floci (read-only checks), Compose: status and logs, ctop (live resource use), dive (image layers), Docker debugging, Floci web console, lazydocker (terminal UI), Sandboxes and other worker containers: safe filters (+2 more)

### Community 293 - "LoginAttempts"
Cohesion: 0.25
Nodes (3): 17. Slice 4: credentials, screenshots the model can see, browser evidence (implemented), LoginAttempts, test_the_ledger_is_bounded()

### Community 295 - "AI Code Change Agent"
Cohesion: 0.18
Nodes (11): AI Code Change Agent, Documentation, End-to-end flow, Features, Not built yet, Opt-in and opt-out, Pending testing, Quick start (+3 more)

### Community 296 - "UUID"
Cohesion: 0.20
Nodes (3): stage_of(), UsageStore, test_thread_ids_map_to_stages()

### Community 297 - "extract_usage"
Cohesion: 0.25
Nodes (5): extract_usage(), _int(), ReportedUsage, test_langchain_normalised_usage_does_not_double_count_cached_tokens(), test_missing_usage_is_reported_as_missing_not_zero()

### Community 298 - "build_delivery_publishers"
Cohesion: 0.24
Nodes (4): DeliveryPublisher, DeliveryPublishers, build_delivery_publishers(), publishers()

### Community 299 - "redact_sensitive"
Cohesion: 0.24
Nodes (6): redact_sensitive(), _scrub(), test_a_token_in_any_logged_value_is_masked(), test_every_sensitive_key_family_is_redacted(), test_github_token_and_authorization_log_fields_are_redacted(), test_redacts_sensitive_keys()

### Community 301 - "Node.js execution (JavaScript and TypeScript, npm only)"
Cohesion: 0.20
Nodes (10): Acceptance, Command selection (deterministic, nothing invented), Deferred and known limits, Dependencies: `npm ci --ignore-scripts`, never in the sandbox, Image (Node 24), Node.js execution (JavaScript and TypeScript, npm only), Scope, Security (+2 more)

### Community 302 - "GitHub setup (personal access token)"
Cohesion: 0.20
Nodes (10): Classic tokens, Create the token, Diagnosing GitHub permission errors, GitHub setup (personal access token), Give it to the worker, How the platform uses the token, Limitations, Live authorisation (how a repository becomes allowed) (+2 more)

### Community 303 - "images"
Cohesion: 0.20
Nodes (9): defaultDockerImage, images, architecture, creationDate, description, dockerImage, guestRuntime, imageId (+1 more)

### Community 305 - "cjs/package.json"
Cohesion: 0.22
Nodes (9): dependencies, ms@2.1.3, ms, main, name, private, scripts, lint (+1 more)

### Community 307 - "job_crash_worker.py"
Cohesion: 0.27
Nodes (5): require_loopback(), _dynamo(), main(), test_loopback_endpoints_are_accepted(), test_non_loopback_endpoints_are_refused()

### Community 308 - "Architecture"
Cohesion: 0.22
Nodes (9): Architecture, Attempt states, Components, Components, Flow, Issue attachments, Multi-repository issues and research, State and persistence (+1 more)

### Community 309 - "Automated Jira-to-draft-PR pipeline"
Cohesion: 0.22
Nodes (9): Automated Jira-to-draft-PR pipeline, Automatic policy gates, Configuration (production-like), Flow, Jira reporting, LLM cost, Onboarding a repository (no registration, no redeploy), Several repositories in one issue (+1 more)

### Community 310 - "Jira webhook setup"
Cohesion: 0.22
Nodes (9): Jira webhook setup, Local POC demo on Floci, Reporting (optional), Repository declaration in the Summary, Request contract, Responses and duplicate behaviour, Review revisions (`/revise`), Task option: Add tests (optional) (+1 more)

### Community 311 - "scripts/package.json"
Cohesion: 0.28
Nodes (8): bufferutil, esbuild, dependencies, bufferutil@4.0.8, esbuild@0.24.0, name, private, version

### Community 312 - "compilerOptions"
Cohesion: 0.22
Nodes (8): compilerOptions, module, noEmit, skipLibCheck, strict, target, types, include

### Community 313 - "test_a_validation_command_over_the_entry_cap_fails_without_a_repair"
Cohesion: 0.25
Nodes (6): small(), test_a_breach_during_implementation_cancels_the_agent_and_fails_the_attempt(), test_a_breach_reported_as_the_plan_finishes_never_yields_a_plan(), plan_then_breach(), test_a_validation_command_over_the_entry_cap_fails_without_a_repair(), flood()

### Community 315 - "Deploy ACCA"
Cohesion: 0.25
Nodes (8): 1. Test the whole stack locally on Floci, 2. What you need for AWS, 3. Apply, 4. Set the secrets, 5. Check, 6. Update and destroy, A real run on the local instance (optional; calls Jira, GitHub and a paid model), Deploy ACCA

### Community 316 - "Dynamic dependency provisioning"
Cohesion: 0.25
Nodes (8): Container lifecycle, Dynamic dependency provisioning, Failure codes, Flow, Packages that cannot be obtained, Supply chain, When it runs, Workspace cleanup is a different mechanism

### Community 317 - "test_review_fixes2.py"
Cohesion: 0.32
Nodes (3): test_ordinary_paths_are_not_state_changing(), test_state_changing_paths_are_recognised_after_percent_decoding(), test_the_small_png_chunks_have_fixed_sizes_so_nothing_hides_in_them()

### Community 318 - "specifiers_compatible"
Cohesion: 0.43
Nodes (6): _bump_release_prefix(), _compatible_upper(), specifiers_compatible(), _tighten_lower(), _tighten_upper(), _wildcard_bounds()

### Community 321 - "AGENTS.md"
Cohesion: 0.29
Nodes (5): Architecture (fixed), Browser targets, Code graph, Engineering, Security invariants

### Community 322 - "How the project works (end to end)"
Cohesion: 0.29
Nodes (7): Components, How the project works (end to end), Local run from a fresh clone, Multi-repository issue, Safety in one place, Single-repository issue, Where to go next

### Community 323 - "sitecustomize.py"
Cohesion: 0.33
Nodes (3): _exact(), wrapper(), _has_exact_case()

### Community 324 - "diagnostics.py"
Cohesion: 0.29
Nodes (3): live_guidance(), test_live_guidance_for_an_unknown_code_uses_the_advice(), test_live_guidance_names_the_pat_or_story_fix()

### Community 326 - "stubbed"
Cohesion: 0.33
Nodes (5): _key(), _no_sleep(), stubbed(), test_keys_still_unprocessed_after_the_retries_fail(), test_unprocessed_keys_are_sent_again()

### Community 327 - "AWS deployment readiness"
Cohesion: 0.33
Nodes (6): 1. What is proven locally, 2. Service-to-component map, 3. What a real deployment still needs (needs approval), 4. Floci gaps to remember, AWS deployment readiness, Cost (summary)

### Community 328 - "floci"
Cohesion: 0.33
Nodes (5): FLOCI_SERVICES_EC2_IMAGE_CATALOG_PATH, environment, volumes, services, floci

### Community 331 - "Rates"
Cohesion: 0.33
Nodes (3): _from_doc(), Rates, _rates()

### Community 334 - "test_session_deny_args.py"
Cohesion: 0.47
Nodes (3): make(), test_a_hostile_value_stays_one_argument(), test_deny_additions_become_flag_value_pairs()

### Community 335 - "test_check_image_present_reads_the_result_protocol_label"
Cohesion: 0.40
Nodes (3): test_check_image_present_never_pulls(), fake_run(), test_check_image_present_reads_the_result_protocol_label()

### Community 336 - "ADR-012: LLM usage and cost ledger"
Cohesion: 0.40
Nodes (4): ADR-012: LLM usage and cost ledger, Consequences, Context, Decision

### Community 337 - "ADR-014: Floci as the local AWS emulator"
Cohesion: 0.40
Nodes (5): ADR-014: Floci as the local AWS emulator, Consequences, Context, Decision, Rejected alternatives

### Community 338 - "ADR-016: Native Lambda webhook ingress behind an API Gateway HTTP API"
Cohesion: 0.40
Nodes (5): ADR-016: Native Lambda webhook ingress behind an API Gateway HTTP API, Consequences, Context, Decision, Rejected alternatives

### Community 339 - "ADR-017: Jira Story attachments as multimodal agent input"
Cohesion: 0.40
Nodes (5): ADR-017: Jira Story attachments as multimodal agent input, Alternatives rejected, Consequences, Context, Decision

### Community 340 - "ADR-021: Owner-scoped credentials and Jira-field-authoritative repository selection"
Cohesion: 0.40
Nodes (5): ADR-021: Owner-scoped credentials and Jira-field-authoritative repository selection, Consequences, Context, Decision, GitHub App (future, out of scope)

### Community 341 - "ADR-023: The Jira Summary's keywords select repositories through a mapping table"
Cohesion: 0.40
Nodes (5): ADR-023: The Jira Summary's keywords select repositories through a mapping table, Consequences, Context, Decision, Relation to ADR-020

### Community 342 - "ADR-024: Platform-owned test result capture"
Cohesion: 0.40
Nodes (4): ADR-024: Platform-owned test result capture, Consequences, Context, Threat model and what stays open

### Community 348 - "reference_sources.yaml"
Cohesion: 0.50
Nodes (3): allowed_hosts, secondary_hosts, version

### Community 349 - "Architecture documentation"
Cohesion: 0.50
Nodes (4): Architecture documentation, Diagrams, Last verified, Regenerating the diagrams

### Community 350 - "ADR-013-multi-repository-fan-out.md"
Cohesion: 0.50
Nodes (3): ADR-013: Multi-repository Stories by parent/child fan-out, Decision, Rejected alternatives

### Community 351 - "ADR-019: Live PAT repository resolution"
Cohesion: 0.50
Nodes (4): ADR-019: Live PAT repository resolution, Consequences, Context, Decision

### Community 352 - "ADR-020: Repository registry removed"
Cohesion: 0.50
Nodes (3): ADR-020: Repository registry removed, Consequences, Context

### Community 353 - "ADR-022: Same-PR review revisions triggered by a Jira comment"
Cohesion: 0.50
Nodes (4): ADR-022: Same-PR review revisions triggered by a Jira comment, Consequences, Context, Decision

### Community 354 - "S2114-DEPLOYMENT-READINESS-REPORT.md"
Cohesion: 0.50
Nodes (3): Readiness decision, Remaining blockers, S2114 deployment readiness report

### Community 356 - "_in_monitor_thread"
Cohesion: 0.67
Nodes (3): _in_monitor_thread(), body(), settle()

## Knowledge Gaps
- **8 isolated node(s):** `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_DEFAULT_REGION`, `AWS_REGION`, `AWS_CONFIG_FILE` (+3 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 4218 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **97 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DockerWorkspaceRuntime` connect `DockerWorkspaceRuntime` to `typing`, `CheckKind`, `WorkspaceHandle`, `workspaces/models.py`, `test_coding_agent.py`, `FileChange`, `DockerSandbox`, `ListBaseline`, `SandboxLimits`, `test_workspace_limits.py`, `test_docker_workspace.py`, `CheckStatus`, `workspaces/errors.py`, `BaselineError`, `2.2 Worker (`worker_app`, `composition.py:517-664`)`, `AttemptStatus`, `test_workspace_reaper.py`, `build_github_auth`, `test_node_checks_docker.py`, `DependencyFailureCode`, `test_workspace_reaper_dynamo.py`, `test_workspace_limits_docker.py`, `CommandPolicy`, `session.py`, `test_linux_sandbox_acceptance.py`, `pytest`, `test_portable_paths.py`?**
  _High betweenness centrality (0.021) - this node is a cross-community bridge._
- **Are the 196 inferred relationships involving `Settings` (e.g. with `2.3 Configuration loading` and `Configuration (environment contract)`) actually correct?**
  _`Settings` has 196 INFERRED edges - model-reasoned connections that need verification._
- **What connects `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_DEFAULT_REGION` to the rest of the system?**
  _8 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `typing` be split into smaller, more focused modules?**
  _Cohesion score 0.026048673107496638 - nodes in this community are weakly interconnected._
- **Why does `Settings` connect `Settings` to `typing`, `test_coding_agent.py`, `change_store.py`, `test_run_issue.py`, `deploy_webhook_lambda_floci.py`, `orchestration/intake.py`, `ApprovalGate`, `receive.py`, `live_resolver.py`, `RepositorySelectionError`, `test_agent_tools.py`, `worker_app`, `GitHubTokenAuth`, `publish_rig`, `operations.py`, `test_operations.py`, `release_manifest.py`, `base64`, `test_token.py`, `destinations.py`, `DestinationPolicy`, `S3ArtifactStore`, `test_browser_e2e_offline.py`, `AI Code Change Agent: Low-Level Design`, `test_reference_search.py`, `test_a_multi_repository_story_in_manual_mode_completes_its_parent_once`, `test_node_image.py`, `test_jira_webhook_simulator.py`, `config.py`, `test_llm_provider.py`, `pytest`, `env_contract.py`, `test_portable_paths.py`, `fake_github.py`, `AttemptPointers`, `test_pipeline_floci.py`, `CliStores`, `ResolverEgress`, `dynamo.py`, `test_image_identity.py`, `safety.py`, `test_webhook_ingress_policy.py`, `test_execution_adapters.py`, `test_reference_hosts.py`, `test_resolver_tls.py`, `unit/test_composition.py`, `pipeline.py`, `test_execution_image.py`, `ConfigurationError`, `test_settings.py`, `test_aws_terraform.py`, `costs/report.py`, `test_slice4_config.py`, `PriceTable`, `test_browser_release.py`, `test_model_fallback.py`, `GateStatus`, `test_agent_integration.py`, `InMemoryWebhookRepository`, `test_webhook_items.py`, `lambda_handler.py`, `build_github_auth`, `test_pipeline.py`, `test_private_policy.py`, `test_verify_cli.py`, `Advanced: the default is fine`, `test_bedrock_proxy.py`, `lambda_handler`, `test_settings_docs.py`, `test_composition_floci.py`, `test_default_on.py`, `require_browser_image`, `tests/conftest.py`, `execution_families`, `build_delivery_publishers`, `GitHub setup (personal access token)`, `stubbed`?**
  _High betweenness centrality (0.019) - this node is a cross-community bridge._
- **Are the 16 inferred relationships involving `Table` (e.g. with `DynamoChangeUnitOfWork` and `DynamoJiraReportStore`) actually correct?**
  _`Table` has 16 INFERRED edges - model-reasoned connections that need verification._
- **Should `CheckKind` be split into smaller, more focused modules?**
  _Cohesion score 0.023474178403755867 - nodes in this community are weakly interconnected._