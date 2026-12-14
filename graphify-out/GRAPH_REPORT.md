# Graph Report - ai-code-change-agent

## Corpus Check
- 724 files · ~682,672 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 23 file(s) not represented in the graph (top: (none) 12, .tftpl 3, .example 2)

## Summary
- 15217 nodes · 51486 edges · 411 communities (327 shown, 84 thin omitted)
- Extraction: 84% EXTRACTED · 16% INFERRED · 0% AMBIGUOUS · INFERRED: 8374 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- pytest
- composition.py
- DockerWorkspaceRuntime
- dataclasses
- CodeChangeAttempt
- collections_abc
- CheckStatus
- steps.py
- manifests.py
- Coordinator
- ListBaseline
- DependencyRequest
- typing
- test_multirepo.py
- sandbox.py
- FileChange
- test_run_issue.py
- receive.py
- test_attachment_requests.py
- httpx
- MemoryChanges
- test_coding_agent.py
- Decision
- dynamo.py
- test_agent_tools.py
- publish_rig
- test_slice5_security_fixes.py
- Table
- test_pipeline_floci.py
- deploy_webhook_lambda_floci.py
- DynamoUnitOfWork
- make_rig
- BaselineError
- Rig
- test_outcome_classification.py
- publisher.py
- json
- ReferenceRefusedError
- test_linux_sandbox_acceptance_script.py
- test_session.py
- test_dependency_preparer.py
- changes.py
- ProcessResult
- test_login_adapter.py
- GitHubTokenAuth
- test_result_capture.py
- browser/test_evidence.py
- test_browser_e2e_offline.py
- test_baseline_reader.py
- ParentStatus
- keys.py
- collector.py
- test_credentials.py
- test_browser_e2e_local.py
- workflow.py
- DependencyPolicyError
- DependencyFailureCode
- metadata_verifier.py
- S3ArtifactStore
- test_operations.py
- test_dependency_inventory.py
- Outcome
- test_token.py
- PriceTable
- test_workspace_reaper.py
- node_checks.py
- DynamoSqsJobQueue
- AwsClients
- operations.py
- targets.py
- attachments.py
- shutil
- ReviseHandler
- jira/errors.py
- usage_store.py
- run_issue.py
- StepResult
- agent.py
- subprocess
- _Scanner
- LocalFilesystemArtifactStore
- delivered
- BrowserSession
- release_manifest.py
- ChangeConflictError
- test_revision_dynamo.py
- cli.py
- test_task_options_workflow.py
- os
- test_review_fixes.py
- test_source_coverage.py
- test_lambda_package.py
- test_reference_hosts.py
- test_pytest_env.py
- jira/models.py
- browser/runner.py
- test_linux_sandbox_acceptance.py
- test_revision_flow.py
- costs/report.py
- stores.py
- ._run
- StoryContext
- session.py
- test_story_and_reporting.py
- test_lambda_handler.py
- test_intake_resolution.py
- DurableJiraReporter
- ImplementationPlan
- Rejection
- make_client
- test_node_image.py
- argparse
- ArtifactService
- test_dependency_selection.py
- CommentJira
- DestinationPolicy
- test_queue_stubbed.py
- test_llm_provider.py
- test_worker.py
- test_workflow_browser.py
- credentials.py
- aws_lambda_function.webhook
- test_slice4_config.py
- FakeGitHub
- test_execution_adapters.py
- JiraIssue
- repair.py
- test_dead_jobs.py
- test_result_capture_fix_wave2.py
- pathlib
- PlaywrightDriver
- FakeDriver
- source_coverage.py
- logging.py
- test_collector.py
- test_publisher_revision.py
- Worker
- test_makefile.py
- test_portable_paths.py
- test_proxy_ready_gate.py
- test_proxy.py
- aws_local_test.py
- test_reference_search.py
- test_resolver_tls.py
- test_image_identity.py
- unit/test_composition.py
- json_response
- main.py
- browser_tools.py
- test_execution_release_candidate.py
- browser_proxy.py
- test_workspace_limits.py
- test_engine_fix_wave.py
- test_checkpointer_dynamo.py
- test_artifact_service.py
- ArtifactScope
- test_scrubbing_variants.py
- FakeContext
- test_settings.py
- search_docs
- JobRetryableError
- usage.py
- test_checkpoint_expiry.py
- ArtifactStore
- test_preflight.py
- test_graphify_hook.py
- resolver_network.py
- s3_artifacts.py
- to_rich_text
- test_blocked_validation.py
- DockerSandbox
- test_pipeline.py
- RejectionCode
- test_browser_release.py
- test_jira_attachments.py
- test_errors.py
- execution_references.py
- test_env_scripts.py
- graphify-validation.yml
- aws/outputs.tf
- test_local_status.py
- test_release_enforcement.py
- test_delivery_evidence.py
- test_execution_image.py
- test_agent_integration.py
- Job
- test_a_rate_limited_reference_stores_nothing_and_retries_the_intake_job
- test_delivery_eligibility.py
- environment
- LimitBreach
- tools.py
- browser-image-release.yml
- execution-image-release.yml
- node-image-release.yml
- test_model_fallback.py
- InMemoryWebhookRepository
- GateStatus
- test_repair_cycles.py
- config.py
- test_node_checks_docker.py
- test_aws_terraform.py
- test_webhook_items.py
- test_resolver_tls_docker.py
- test_jira_architecture.py
- pipeline.py
- test_browser_login_redirect_docker.py
- test_stored_target.py
- DynamoDB data model, job model and checkpointer
- test_teardown_shield.py
- _env.sh
- worker.py
- test_boundaries.py
- WorkspaceMonitor
- lambda_handler.py
- test_verify_cli.py
- headers
- aws_instance.worker
- MemoryReportStore
- aws/variables.tf
- GitHubRequestPolicy
- run_local
- MemoryRevisionStore
- test_linux_sandbox_workflow.py
- test_architecture.py
- test_checkpointer.py
- JobQueue
- Local end-to-end run: one real Jira issue, one command
- doctor.py
- Page
- test_bedrock_proxy.py
- test_login_runner.py
- test_execution_references.py
- browser_app.py
- acceptance/report.py
- test_node_image_docker.py
- test_node_image_release_workflow.py
- AI Code Change Agent: Low-Level Design
- _SpaceArbiter
- test_sandbox_cleanup.py
- check_execution_image.py
- test_node_dependency_preparer.py
- Any
- test_score.py
- re
- local_status.py
- parse_task_options
- jira_reports.py
- test_webhook_ingress_policy.py
- test_private_policy.py
- test_browser_image_release_workflow.py
- test_execution_image_release_workflow.py
- ADR-010: Dynamic dependency provisioning by trusted infrastructure
- S2138: dynamic browser access (architecture)
- with
- with
- with
- floci
- pricing.py
- test_node_dependency_toolchain.py
- test_workflow.py
- test_settings_docs.py
- lambda_handler
- RunnerError
- Operations runbook: local commands and troubleshooting
- linux-sandbox-acceptance.yml
- test_workspace_reaper_dynamo.py
- UUID
- test_command_policy.py
- steps
- esm/package.json
- Result
- Getting started: setup and run
- Multi-repository issues
- acceptance/test_runner.py
- test_report_attachment_section.py
- Advanced: the default is fine
- Code graph (Graphify)
- safe_prose
- Ctx
- FlakyQueue
- test_usage_items.py
- test_node_command_policy.py
- local/main.tf
- ts/package.json
- egress_proxy.py
- host_name_addresses
- tests/conftest.py
- Tally
- Docker debugging
- AI Code Change Agent
- BeatScriptQueue
- test_table_schema.py
- Node.js execution (JavaScript and TypeScript, npm only)
- GitHub setup (personal access token)
- images
- scripts/__init__.py
- cjs/package.json
- test_sandbox_docker.py
- TraceRecorder
- test_an_unexpected_error_in_a_scan_fails_closed
- Architecture
- Automated Jira-to-draft-PR pipeline
- LLM API usage and cost tracking
- Jira webhook setup
- scripts/package.json
- docker/__init__.py
- DeliveryPublishers
- test_the_monitor_uses_an_injected_clock_and_measurement
- compilerOptions
- test_each_job_runs_inside_its_own_job_context
- 7.7 Workspace limits, meta.json and the reaper
- Deploy ACCA
- Dynamic dependency provisioning
- How the project works (end to end)
- Python execution and documentation research
- NodeContainerToolchain
- _Port
- _settings
- floci
- test_session_deny_args.py
- test_check_image_present_reads_the_result_protocol_label
- ADR-012: LLM usage and cost ledger
- ADR-014: Floci as the local AWS emulator
- ADR-015: DynamoDB, SQS and S3 as the application's persistence
- ADR-016: Native Lambda webhook ingress behind an API Gateway HTTP API
- ADR-017: Jira Story attachments as multimodal agent input
- ADR-021: Owner-scoped credentials and Jira-field-authoritative repository selection
- ADR-023: The Jira Summary's keywords select repositories through a mapping table
- ADR-024: Platform-owned test result capture
- access_policy.py
- protocol.py
- ContainerLimits
- KillOnFirstCall
- test_a_failed_refresh_never_shrinks_the_known_host_addresses
- reference_sources.yaml
- Architecture documentation
- ADR-013-multi-repository-fan-out.md
- ADR-019: Live PAT repository resolution
- ADR-022: Same-PR review revisions triggered by a Jira comment
- ADR-020: Repository registry removed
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
3. `FileChange` - 204 edges
4. `DependencyPolicyError` - 195 edges
5. `ArtifactScope` - 183 edges
6. `CheckStatus` - 166 edges
7. `CodeChangeAttempt` - 153 edges
8. `CodeChangeSteps` - 150 edges
9. `make_rig()` - 145 edges
10. `ChangeOp` - 136 edges

## Surprising Connections (you probably didn't know these)
- `Decision` --references--> `CodingAgent`  [INFERRED]
  docs/decisions/ADR-012-llm-usage-and-cost-ledger.md → src/ai_code_change_agent/agents/coding/agent.py
- `Browser tools in the agent (S2138 slice 3, security close-out)` --references--> `browser_open()`  [INFERRED]
  docs/SECURITY.md → src/ai_code_change_agent/agents/coding/browser_tools.py
- `Optional: investigate a website the issue names` --references--> `browser_login()`  [INFERRED]
  docs/PROJECT-FLOW.md → src/ai_code_change_agent/agents/coding/browser_tools.py
- `20. Combined Python + browser boundary review (policy changes)` --references--> `browser_login()`  [INFERRED]
  docs/S2138-DYNAMIC-BROWSER-ARCHITECTURE.md → src/ai_code_change_agent/agents/coding/browser_tools.py
- `8. Security architecture` --references--> `search_docs()`  [INFERRED]
  docs/architecture/HLD.md → src/ai_code_change_agent/agents/coding/tools.py

## Import Cycles
- None detected.

## Communities (411 total, 84 thin omitted)

### Community 0 - "pytest"
Cohesion: 0.02
Nodes (111): AttemptListing, CodeChangeService, retry_concurrent(), wrapper(), retry_delay(), RetryingService, PullRequestReader, actor_allowed() (+103 more)

### Community 1 - "composition.py"
Cohesion: 0.02
Nodes (89): Node.js adapter (2026-12-12), 15. Known code findings, 2.2 Worker (`worker_app`, `composition.py:517-664`), 7.8.1 Sandbox acceptance and execution image identity, Branch names, Configuration (environment contract), Local only: not settings, Repository mapping and the GitHub token (+81 more)

### Community 2 - "DockerWorkspaceRuntime"
Cohesion: 0.03
Nodes (68): Execution adapters (2026-12-09), 7.1 Image, 7.2 Agent sandbox (one per phase), 7.3 Workspace baseline (no git clone), 7.5 Dependency provisioning and egress proxy, 7.6 Cleanup, 7.8 Execution adapters, 7. Docker execution (+60 more)

### Community 3 - "dataclasses"
Cohesion: 0.02
Nodes (76): 3.3 Intake job (`code_change.intake`), 3.4 Repository resolution (live, PAT-authorised; no model), Decision, RepositoryAccess, ResolutionRetryableError, named_reference(), plan_dependencies(), Preflight (+68 more)

### Community 4 - "CodeChangeAttempt"
Cohesion: 0.03
Nodes (45): 6.2 Steps (`orchestration/steps.py`), MultiRepoBrief, load_verified(), sha256_hex(), store_model(), StoredArtifact, DeliveryManifest, WorkflowPreconditionError (+37 more)

### Community 5 - "collections_abc"
Cohesion: 0.02
Nodes (77): 7.4.5 Platform test result capture, current_claim(), CommandBlockedError, ApprovedCommand, CleanupResult, CommandResult, ResultCapture, WorkspaceSpec (+69 more)

### Community 6 - "CheckStatus"
Cohesion: 0.04
Nodes (92): 7.4.2 Outcomes and aggregation, 7.4.3 Repair eligibility and routing, 7.4.4 Jira wording, 7.4.6 Source coverage, 7.4 Validation, Decision, 2. Failure: `validation_failed` with `plan_scope: outside the approved plan: <test file>`, is_test_harness_control() (+84 more)

### Community 7 - "steps.py"
Cohesion: 0.03
Nodes (75): Tests are opt-in (2026-12-11, replaces the 2026-12-09 task options), 7.4.7 Tests are opt-in, find_secrets(), redact_text(), SecretFinding, storable_text(), commit_message(), build_pull_request() (+67 more)

### Community 8 - "manifests.py"
Cohesion: 0.03
Nodes (86): canonical_json(), compact_inventory(), failed_inventory(), InventoryNotice, InventoryReader, load_ini(), _load_toml(), LockfileRecord (+78 more)

### Community 9 - "Coordinator"
Cohesion: 0.03
Nodes (26): 5.6 Job kinds, 8.5 Dead jobs: every DEAD path runs the job kind's hook, _blocked_report(), ChildContext, Coordinator, parent_report_id(), ReportRetryableError, UpstreamContract (+18 more)

### Community 10 - "ListBaseline"
Cohesion: 0.03
Nodes (91): CommandStatus, WorkspaceStatus, dependency_args(), _drain(), _feed(), SubprocessRunner, RecordingRunner, baseline() (+83 more)

### Community 11 - "DependencyRequest"
Cohesion: 0.03
Nodes (32): encode_inputs(), _names(), NodePreparer, DependencyBundle, DependencyPreparer, LockedPackage, NodeProjectFiles, inventory_summary() (+24 more)

### Community 12 - "typing"
Cohesion: 0.04
Nodes (47): _approval(), _attempt(), DynamoChangeUnitOfWork, _encode_target(), _listing(), _opt_int(), _opt_str(), _opt_uuid() (+39 more)

### Community 13 - "test_multirepo.py"
Cohesion: 0.06
Nodes (92): ArtifactIntegrityError, ChildStatus, ReportState, CommentResult, declare(), artifact_service(), AttemptChanges, begin() (+84 more)

### Community 14 - "sandbox.py"
Cohesion: 0.03
Nodes (54): _exact(), wrapper(), _has_exact_case(), InvalidChangeError, ProtectedPathError, UnsafePathError, UnsupportedEntryError, WorkspaceError (+46 more)

### Community 15 - "FileChange"
Cohesion: 0.05
Nodes (84): Platform test result capture (ADR-024), ChangeOp, FileChange, _names_changed_file(), changeset(), ChangesetDocument, ChangesetFile, _module_path() (+76 more)

### Community 16 - "test_run_issue.py"
Cohesion: 0.05
Nodes (67): check_environment(), gh_check(), main(), preflight(), test_run_issue_preflight_prints_the_live_fix_without_registering(), _adf(), _Artifacts, _denied() (+59 more)

### Community 17 - "receive.py"
Cohesion: 0.05
Nodes (68): 3.1 Webhook verification (Lambda), 3. Jira intake, adf_text(), _Comment, comment_content_sha256(), comment_event(), _CommentAuthor, CommentEvent (+60 more)

### Community 18 - "test_attachment_requests.py"
Cohesion: 0.04
Nodes (44): StoryAttachment, count_tokens(), summarization_token_counter(), encrypted_pdf(), jpeg(), pdf(), png(), png_of_size() (+36 more)

### Community 19 - "httpx"
Cohesion: 0.05
Nodes (61): _Budget, classify(), GitHubRateLimitedError, GitHubRequestBudgetError, http_date_epoch(), _int_header(), request_budget(), requests_left() (+53 more)

### Community 20 - "MemoryChanges"
Cohesion: 0.06
Nodes (50): 6.1 LangGraph workflow graph, JobFailedError, IntakeHandler, CheckpointExpiredError, test_a_refused_intake_leaves_the_request_item_blocked(), MemoryChanges, live_resolver(), RepositoryJira (+42 more)

### Community 21 - "test_coding_agent.py"
Cohesion: 0.06
Nodes (58): Revision slots (2026-12-08), Review revisions (ADR-022), AgentRunError, CodingAgent, AgentPhase, CodingAgentConfig, transient_cause(), test_the_deep_agent_plans_and_implements_inside_the_real_sandbox() (+50 more)

### Community 22 - "Decision"
Cohesion: 0.09
Nodes (81): Decision, FakeRunner, _answer(), test_a_base_run_without_a_verdict_is_blocked_never_passed_or_failed(), test_a_base_tree_that_cannot_be_restored_is_blocked(), broken(), test_a_green_script_never_runs_on_the_base(), test_a_reset_that_leaves_the_tree_different_from_the_base_is_blocked_not_run() (+73 more)

### Community 23 - "dynamo.py"
Cohesion: 0.03
Nodes (50): 1. What is proven locally, 2. Service-to-component map, 3. What a real deployment still needs (needs approval), 4. Floci gaps to remember, AWS deployment readiness, Cost (summary), e2e_ready(), _empty_bucket() (+42 more)

### Community 24 - "test_agent_tools.py"
Cohesion: 0.05
Nodes (76): FakePort, good_capture(), make(), make_open(), run(), test_a_click_that_leaves_the_story_site_blocks_reading_until_reopened(), test_a_failed_login_is_reported_and_attempts_are_limited(), test_a_failed_navigation_leaves_the_page_untrusted() (+68 more)

### Community 25 - "publish_rig"
Cohesion: 0.06
Nodes (70): branch_name(), checked_branch_format(), _fill(), is_delivery_branch(), _valid_ref(), valid_default_branch(), Fault, later_policy() (+62 more)

### Community 26 - "test_slice5_security_fixes.py"
Cohesion: 0.04
Nodes (58): 14. Slice 2: the browser runtime (implemented and verified on real Docker), test_get_and_head_still_work_while_a_grant_is_open(), driver(), _PlaywrightError, Route, test_a_page_cannot_flood_the_model_with_a_giant_title_or_url(), test_a_popup_is_closed_but_the_main_page_is_not(), test_console_and_page_errors_are_bounded_and_cleared_by_reading() (+50 more)

### Community 27 - "Table"
Cohesion: 0.06
Nodes (57): JobStatus, _system_random(), Table, acli(), cli(), cli_env(), _env(), _job() (+49 more)

### Community 28 - "test_pipeline_floci.py"
Cohesion: 0.05
Nodes (53): build_change_service(), docker(), main(), all_s3_objects(), assert_token_never_stored(), change_items(), child_implementation_script(), cli() (+45 more)

### Community 29 - "deploy_webhook_lambda_floci.py"
Cohesion: 0.05
Nodes (49): _code(), delete(), deploy(), DeployError, Deployment, _ensure_api(), _ensure_function(), _ensure_role() (+41 more)

### Community 30 - "DynamoUnitOfWork"
Cohesion: 0.04
Nodes (24): 4.1 Tables, 4.2 Index usage, 4.4 Conditional writes, `row_version` and transactions, 4.5 Idempotency guards, 4.6 Transactional outbox, 4.8 TTL and retention, 4. Persistence, resolve_failure() (+16 more)

### Community 31 - "make_rig"
Cohesion: 0.07
Nodes (55): ArtifactKind, FakeReporter, make_rig(), _record(), test_both_phases_receive_the_validated_attachments_downloaded_once(), test_without_a_collector_the_story_is_text_only_as_before(), _container(), durable() (+47 more)

### Community 32 - "BaselineError"
Cohesion: 0.06
Nodes (28): BaselineReaders, ProviderRepository, RepositoryBaselineReader, VerifiedBaseline, BaselineError, BaselineFile, TargetBaselineProvider, VerifiedBaselineSource (+20 more)

### Community 33 - "Rig"
Cohesion: 0.06
Nodes (46): TransientStepError, recovery_for(), RetryQueue, worker_for(), Rig, automatic_rig(), failing_validation(), FailingReporter (+38 more)

### Community 34 - "test_outcome_classification.py"
Cohesion: 0.06
Nodes (74): classify(), _code(), _artifacts(), classify_captured(), classify_run(), _input(), _pytest_result(), rec() (+66 more)

### Community 35 - "publisher.py"
Cohesion: 0.07
Nodes (27): 8. GitHub integration, DeliveryError, DeliveryReceipt, DeliveryRequest, DeliveryStep, PullRequestState, blob_sha(), commit_sha() (+19 more)

### Community 36 - "json"
Cohesion: 0.07
Nodes (58): id_hashes(), LauncherRun, run_launcher(), test_a_typecheck_script_is_read_from_package_json(), test_each_kind_of_node_repository_is_detected_from_its_own_files(), frame_of(), test_a_collect_only_configuration_executes_nothing(), test_a_fabricated_summary_after_the_session_is_ignored() (+50 more)

### Community 37 - "ReferenceRefusedError"
Cohesion: 0.05
Nodes (40): ReferenceDocument, ReferenceRefusedError, address_is_public(), HttpReferenceFetcher, _resolve(), _Text, fetcher(), html_to_text() (+32 more)

### Community 38 - "test_linux_sandbox_acceptance_script.py"
Cohesion: 0.06
Nodes (57): _docker(), engine_facts(), fingerprint(), genuineness_reasons(), image_identity(), main(), _options(), Profile (+49 more)

### Community 39 - "test_session.py"
Cohesion: 0.07
Nodes (60): words(), BrowserSessionError, test_a_network_listing_failure_fails_the_session_closed(), test_deeply_nested_runner_output_is_an_invalid_response_not_a_crash(), test_every_docker_network_gateway_and_the_owner_cidrs_reach_the_proxy(), test_more_than_the_inspect_chunk_of_networks_is_covered_and_a_huge_count_fails(), test_session_ids_are_96_bits_and_tmpfs_is_nodev(), test_the_session_passes_only_this_jobs_targets_to_the_proxy_container() (+52 more)

### Community 40 - "test_dependency_preparer.py"
Cohesion: 0.07
Nodes (54): PublishedVerifier, test_every_dependency_container_shares_the_limits_including_the_ca_reader(), test_resolver_and_installer_carry_cpu_nofile_and_fsize_limits(), test_the_dependency_containers_run_by_the_image_id_they_were_keyed_under(), test_the_installer_may_write_files_larger_than_the_wheel_download_cap(), value_after(), FakeDocker, IndexAnswers (+46 more)

### Community 41 - "changes.py"
Cohesion: 0.04
Nodes (15): ChangeStore, ChangeUnitOfWork, CodeChangeRequest, MemoryChangeStore, MemoryChangeUow, _State, assigned(), LosingRaces (+7 more)

### Community 42 - "ProcessResult"
Cohesion: 0.05
Nodes (53): ProcessResult, StdinProcessRunner, answer(), honest_response(), _launcher(), launcher_module(), payload(), runs_tests() (+45 more)

### Community 43 - "test_login_adapter.py"
Cohesion: 0.08
Nodes (63): BrowserToolError, b64(), BrokenArtifacts, corrupted(), FakeSession, new_scope(), opened(), Opened (+55 more)

### Community 44 - "GitHubTokenAuth"
Cohesion: 0.05
Nodes (25): ProviderRepositoryState, RepositoryAccessError, _NoToken, GitHubTokenAuth, job_grants(), response_message(), _body(), _error() (+17 more)

### Community 45 - "test_result_capture.py"
Cohesion: 0.07
Nodes (65): extract_frame(), output(), _remove_frames(), _strip_partial_header(), verify_run(), focus(), frame(), node_hash() (+57 more)

### Community 46 - "browser/test_evidence.py"
Cohesion: 0.07
Nodes (54): BrowserEvidenceSink, _check_pixel_stream(), _check_png(), _chunk_length_ok(), EvidenceStoreError, _one_line(), safe_page_url(), safe_title() (+46 more)

### Community 47 - "test_browser_e2e_offline.py"
Cohesion: 0.06
Nodes (40): credentials_file(), anthropic_over_fake_http(), client(), handle(), FakeSession, image_sha(), OfflineProvider, passwords() (+32 more)

### Community 48 - "test_baseline_reader.py"
Cohesion: 0.08
Nodes (57): blob_bytes(), commit(), git(), reader_rig(), ReaderRig, add_member(), run(), copy_all() (+49 more)

### Community 49 - "ParentStatus"
Cohesion: 0.08
Nodes (36): 11.1 Request lifecycle, 11.2 Job lifecycle (`JobStatus`), 11.3 Attempt lifecycle (`AttemptStatus`), 11.4 Durable Jira report lifecycle (`ReportState`), 11.5 Multi-repository parent and child, 11. State machines, issue_status(), snapshot() (+28 more)

### Community 50 - "keys.py"
Cohesion: 0.08
Nodes (51): 4.3 Entities and key patterns, DynamoJiraReportStore, _Refused, active_attempt_guard(), agent_thread(), approval(), approval_prefix(), approval_revocation() (+43 more)

### Community 51 - "collector.py"
Cohesion: 0.05
Nodes (31): ScopedArtifacts, AttachmentBundle, AttachmentCollector, AttachmentInput, AttachmentNote, _list(), model_supports_attachments(), _note() (+23 more)

### Community 52 - "test_credentials.py"
Cohesion: 0.10
Nodes (59): load_credentials(), code_of(), doc(), entry(), load_doc(), test_a_directory_instead_of_a_file_is_refused(), test_a_duplicate_host_inside_one_entry_is_refused(), test_a_fifo_is_not_a_regular_file() (+51 more)

### Community 53 - "test_browser_e2e_local.py"
Cohesion: 0.09
Nodes (44): BrowserEvidenceContext, tools(), DockerBrowserProvider, evidence_context(), framed(), non_get(), _nothing_left_behind(), rig_with() (+36 more)

### Community 54 - "workflow.py"
Cohesion: 0.05
Nodes (36): ProfileReader, CommandSpec, Indexing, Limits, RepositoryProfile, _Strict, builtin_profile(), builtin_profile_document() (+28 more)

### Community 55 - "DependencyPolicyError"
Cohesion: 0.07
Nodes (44): DirEntry, _dir_entry(), discover_repository_dependencies(), _is_regular_file(), _SafeRepoReader, validate_manifest_relpath(), DependencyPolicyError, _directory_tree() (+36 more)

### Community 56 - "DependencyFailureCode"
Cohesion: 0.08
Nodes (54): _bound(), _check_engines(), detect_node_project(), has_check_script(), install_script_names(), _json_object(), _lower(), _names() (+46 more)

### Community 57 - "metadata_verifier.py"
Cohesion: 0.05
Nodes (34): attested_files(), _https_fetch(), _is_tls_failure(), MetadataVerifier, published_hashes(), trust_context(), WheelVerification, fetcher() (+26 more)

### Community 58 - "S3ArtifactStore"
Cohesion: 0.06
Nodes (28): ArtifactIntegrityError, S3ArtifactStore, S3StorageError, aws(), backdoor(), bucket(), _keys(), store() (+20 more)

### Community 59 - "test_operations.py"
Cohesion: 0.06
Nodes (33): _ExecutorCostQuery, FakeChanges, FakeQueue, FakeStores, local(), run(), _Sts, test_a_decision_wakes_the_workflow_through_the_dynamodb_job_queue() (+25 more)

### Community 60 - "test_dependency_inventory.py"
Cohesion: 0.08
Nodes (61): _bytes(), _codes(), _config(), _dump(), _excluded(), inventory_dependency_files(), _lock(), _manifest() (+53 more)

### Community 61 - "Outcome"
Cohesion: 0.08
Nodes (37): 3.2 Dedupe and enqueue (one transaction), DeliveryIdReused, Outcome, PersistenceError, ReceivedDelivery, _comment_taken(), _CommentTaken, _delivery_exists() (+29 more)

### Community 62 - "test_token.py"
Cohesion: 0.06
Nodes (28): _document(), _load_settings(), run_github(), _text(), _verify(), GitHubAuthError, rate_limited(), valid_token() (+20 more)

### Community 63 - "PriceTable"
Cohesion: 0.07
Nodes (33): bedrock_base_model(), CallCost, PriceTable, TokenUsage, stage_of(), UsageTracker, anthropic_message(), _error_response() (+25 more)

### Community 64 - "test_workspace_reaper.py"
Cohesion: 0.07
Nodes (37): JobLease, AttemptGetter, AttemptStatusReader, Clock, LeaseState, StoreOwnershipReader, Attempts, Clock (+29 more)

### Community 65 - "node_checks.py"
Cohesion: 0.06
Nodes (27): TreeManifest, ChecksBlocked, ChecksContext, ChecksRun, _approved(), _blocked(), _changed(), _edited_judge() (+19 more)

### Community 66 - "DynamoSqsJobQueue"
Cohesion: 0.08
Nodes (17): encode_timestamp(), _code(), _Duplicate, DynamoSqsJobQueue, _ids(), _job_id(), _owned_by(), _seconds_until() (+9 more)

### Community 67 - "AwsClients"
Cohesion: 0.06
Nodes (27): 8.2 Flows, AWS services (DynamoDB, SQS, S3), Decision, credentials_are_dummy(), build_artifact_service(), build_job_queue(), build_usage_store(), app_table() (+19 more)

### Community 68 - "operations.py"
Cohesion: 0.05
Nodes (27): 6.3 Approvals, _actor(), add_parsers(), _approver(), ApproverIdentityError, _changes(), _costs(), _hard_exit() (+19 more)

### Community 69 - "targets.py"
Cohesion: 0.07
Nodes (50): StoryBrowserTarget, BrowserTarget, _canonical_target_host(), extract_targets(), _label_before(), normalize_url(), NormalizedUrl, Outcome (+42 more)

### Community 70 - "attachments.py"
Cohesion: 0.05
Nodes (39): media_tokens(), Budget, Candidate, check_content(), check_metadata(), context_budget_reason(), _dictionary_top_level(), estimated_tokens() (+31 more)

### Community 71 - "shutil"
Cohesion: 0.07
Nodes (33): NodeDependencyToolchain, NodeLock, _delete_bucket(), _delete_queues(), _delete_tables(), _describe(), _queue_attributes(), _run() (+25 more)

### Community 72 - "ReviseHandler"
Cohesion: 0.07
Nodes (10): 6.2.1 Review revision job (`code_change.revise`, ADR-022), CommentReader, RevisionStore, can_transition(), Revision, RevisionRejection, RevisionStatus, _Refuse (+2 more)

### Community 73 - "jira/errors.py"
Cohesion: 0.06
Nodes (23): run(), JiraAuthenticationError, JiraIntegrationError, JiraInvalidIssueReferenceError, JiraIssueNotFoundError, JiraPermissionError, JiraRateLimitError, JiraResponseError (+15 more)

### Community 74 - "usage_store.py"
Cohesion: 0.07
Nodes (31): LlmCallRecord, AttemptPointers, decode_decimal(), encode_decimal(), _AlreadyRecorded, _AttemptInfo, _bool(), _cost_text() (+23 more)

### Community 75 - "run_issue.py"
Cohesion: 0.06
Nodes (39): attachment_preview(), draft_pr_lines(), final_lines(), monitor(), Plan, recorded_prs(), RecordedPr, resolve_declared() (+31 more)

### Community 76 - "StepResult"
Cohesion: 0.09
Nodes (15): build_graph(), Nodes, _out(), GateState, StepResult, WorkflowSteps, after(), after_validate() (+7 more)

### Community 77 - "agent.py"
Cohesion: 0.04
Nodes (27): _part_size(), request_bytes(), request_size(), _single_agent_profile(), task_message(), _without(), StoryAttachmentNote, media_block() (+19 more)

### Community 78 - "subprocess"
Cohesion: 0.06
Nodes (33): docker(), main(), default_run(), docker_ready(), worker_running(), runtime_image(), entries(), recover() (+25 more)

### Community 79 - "_Scanner"
Cohesion: 0.07
Nodes (13): ExcludedPath, _Facts, _join(), _load_json(), _manifest_root(), _manifest_type(), _parent(), _requirement_names() (+5 more)

### Community 80 - "LocalFilesystemArtifactStore"
Cohesion: 0.07
Nodes (27): ArtifactNotFoundError, ArtifactStorageError, decode_meta(), encode_meta(), _refuse(), storage_root_diagnostic(), LocalFilesystemArtifactStore, _private_dir() (+19 more)

### Community 81 - "delivered"
Cohesion: 0.09
Nodes (43): delivered(), before_start(), start(), _crash_naming_the_attempt(), _overlapped(), start_attempt(), _set(), test_a_change_before_the_agent_starts_runs_no_model_and_spends_no_slot() (+35 more)

### Community 82 - "BrowserSession"
Cohesion: 0.12
Nodes (40): BrowserCommandError, BrowserSession, connect_via_proxy(), exec_in(), _hits(), _login(), proxy_log(), test_a_browser_crash_is_reported_and_cleaned_up() (+32 more)

### Community 83 - "release_manifest.py"
Cohesion: 0.07
Nodes (35): docker_client_env(), image_label(), _ImageManifest, _load(), load_browser_release_manifest(), load_node_release_manifest(), load_release_manifest(), ManifestError (+27 more)

### Community 84 - "ChangeConflictError"
Cohesion: 0.07
Nodes (26): 5.1 Unit of work, ChangeConflictError, ConcurrentModificationError, _attempt_refused(), failure(), DynamoChangeStore, count_calls(), item() (+18 more)

### Community 85 - "test_revision_dynamo.py"
Cohesion: 0.08
Nodes (34): revision_id_for(), DynamoRevisionStore, _opt_str(), _refused(), _Refused, revision_from_item(), _slot_taken(), _SlotRefused (+26 more)

### Community 86 - "cli.py"
Cohesion: 0.08
Nodes (33): build_event(), check_repositories(), check_story(), describe_response(), fetch_issue(), main(), printable(), RefusedError (+25 more)

### Community 87 - "test_task_options_workflow.py"
Cohesion: 0.10
Nodes (40): _patch_baseline_files(), _node_rig(), _plan(), _sandbox_commands(), test_a_check_already_red_before_the_change_ends_blocked_without_a_repair(), test_a_check_green_before_the_change_is_failed_and_repaired(), test_a_typescript_change_runs_the_typecheck_with_the_bundle_mounted_read_only(), test_a_typescript_change_without_packages_to_run_it_is_never_delivered() (+32 more)

### Community 88 - "os"
Cohesion: 0.06
Nodes (28): encode_frame(), _fail(), id_hash(), id_key(), ids_digest(), _inside(), main(), node_hash() (+20 more)

### Community 89 - "test_review_fixes.py"
Cohesion: 0.07
Nodes (36): _body_length(), parse_request(), SecretPort, artifacts(), big(), Captures, chunk(), crafted_png() (+28 more)

### Community 90 - "test_source_coverage.py"
Cohesion: 0.12
Nodes (41): coverage(), delete(), mod(), new(), passing(), run(), plan(), test_a_changed_module_imported_by_a_passing_test_passes() (+33 more)

### Community 91 - "test_lambda_package.py"
Cohesion: 0.08
Nodes (36): application_files(), archive_contents(), build_package(), check_no_secret_names(), collect_site_files(), _install_dependencies(), main(), module_closure() (+28 more)

### Community 92 - "test_reference_hosts.py"
Cohesion: 0.08
Nodes (36): host_allowed(), _hosts(), load_reference_sources(), normalize_host(), ReferenceSources, url_refusal(), _fetchable(), _secondary() (+28 more)

### Community 93 - "test_pytest_env.py"
Cohesion: 0.09
Nodes (36): 7.4.1 Pytest plugins, pytest_env(), _release(), container_env(), launcher_argv(), PythonContainerToolchain, runs_pytest(), install() (+28 more)

### Community 94 - "jira/models.py"
Cohesion: 0.09
Nodes (37): JiraComment, JiraCustomField, JiraProject, JiraUser, _Model, _custom_field(), _internal_note(), _is_option() (+29 more)

### Community 95 - "browser/runner.py"
Cohesion: 0.06
Nodes (25): _changes_state(), _cookie_domain_matches(), _error(), _fixed_point(), _handle(), _host_of(), _key_names(), _line() (+17 more)

### Community 96 - "test_linux_sandbox_acceptance.py"
Cohesion: 0.11
Nodes (38): _docker_run(), inspect(), mounts(), networks(), _node_sandbox(), _requirements(), test_a_browser_failure_leaves_nothing_of_either_runtime_behind(), test_a_python_failure_leaves_no_browser_resources_behind() (+30 more)

### Community 97 - "test_revision_flow.py"
Cohesion: 0.07
Nodes (40): paused_at_final(), test_a_blocked_revision_leaves_the_pull_request_untouched_and_spends_no_repair(), test_a_closed_or_merged_pull_request_is_refused(), test_a_comment_whose_author_differs_from_the_signed_event_is_refused(), test_a_crash_after_the_attempt_started_resumes_it_and_never_starts_another(), test_a_dead_job_after_the_attempt_started_ends_and_reports_it(), test_a_deleted_or_invisible_comment_is_refused(), test_a_duplicate_job_for_a_finished_revision_changes_nothing() (+32 more)

### Community 98 - "costs/report.py"
Cohesion: 0.07
Nodes (23): CostQuery, CostRow, _line(), session_summary(), task_report(), Totals, totals(), CostReporter (+15 more)

### Community 99 - "stores.py"
Cohesion: 0.09
Nodes (23): _default_store(), _run(), run_mappings(), build_repository_mappings(), DynamoRepositoryMappingStore, MappingExistsError, _MappingKey, MappingNotFoundError (+15 more)

### Community 100 - "._run"
Cohesion: 0.05
Nodes (22): 6.5 Model providers, 6.7 Tracing, 6. Agent orchestration, Failure policy, Flow, Known live-provider limits (not verified live), Multimodal Jira attachments (design), Not in scope (+14 more)

### Community 101 - "StoryContext"
Cohesion: 0.08
Nodes (37): StoryContext, _attachments_text(), _browser_block(), implementation_system(), implementation_task(), _multi_repo_block(), planning_system(), planning_task() (+29 more)

### Community 102 - "session.py"
Cohesion: 0.05
Nodes (14): BrowserLimits, Duplex, _labels(), _ProcessDuplex, reap_orphans(), dead(), _ro_mount(), Spawner (+6 more)

### Community 103 - "test_story_and_reporting.py"
Cohesion: 0.07
Nodes (23): 9. Durable Jira reporting, _adf(), _adf_text(), _classify(), CommentStatus, JiraOutcomeReporter, ReportOutcome, _retry_after() (+15 more)

### Community 104 - "test_lambda_handler.py"
Cohesion: 0.13
Nodes (43): http_api_event(), payload(), call(), error_code(), _malformed(), _NoEncode, test_a_deployed_lambda_without_webhook_config_refuses_to_start(), test_a_re_serialised_body_fails_the_signature() (+35 more)

### Community 105 - "test_intake_resolution.py"
Cohesion: 0.10
Nodes (28): repo_state(), ScriptedAccess, keyword_for(), mapping_item(), summary_for(), live_coordinator(), test_children_follow_dependencies_then_the_declared_order(), test_every_child_carries_the_target_the_live_check_authorised() (+20 more)

### Community 106 - "DurableJiraReporter"
Cohesion: 0.06
Nodes (7): _final(), 5.7 Dead hooks and maintenance, DurableJiraReporter, JiraReportStore, _Missing, ReportClaim, when()

### Community 107 - "ImplementationPlan"
Cohesion: 0.07
Nodes (24): 4.7 Checkpoints and S3 offload, 6.4 The Deep Agent, 9.4 Configuration (approved), Compatibility test, AgentRunUsage, ImplementationPlan, ImplementationReport, PlannedChange (+16 more)

### Community 108 - "Rejection"
Cohesion: 0.10
Nodes (40): Rejection, gif(), _cand(), _cand(), _check(), _limits(), test_8000_pixels_per_side_is_the_inclusive_limit(), test_a_truncated_or_pointerless_pdf_is_corrupt() (+32 more)

### Community 109 - "make_client"
Cohesion: 0.09
Nodes (30): make_client(), _get(), test_backoff_is_capped(), test_connection_error_retried_then_unavailable(), test_logs_never_contain_secrets(), test_malformed_json(), test_non_json_content_type_rejected(), test_non_object_json_rejected() (+22 more)

### Community 110 - "test_node_image.py"
Cohesion: 0.08
Nodes (33): _dockerfile(), _fresh_manifest_cache(), _inspect(), _manifests(), Probe, _prod(), _s(), _start() (+25 more)

### Community 111 - "argparse"
Cohesion: 0.09
Nodes (21): main(), DotenvFile, empty_is_unset_keys(), Entry, _env_name(), EnvFileError, forbidden_when_deployed(), _markers() (+13 more)

### Community 112 - "ArtifactService"
Cohesion: 0.15
Nodes (33): ArtifactService, artifacts(), att(), collector(), issue(), limits(), manifest(), Reader (+25 more)

### Community 113 - "test_dependency_selection.py"
Cohesion: 0.11
Nodes (42): discover(), _names(), _refused(), test_a_conflict_between_requirements_and_pyproject_groups_surfaces(), test_a_dependency_bearing_or_unparseable_setup_cfg_alone_blocks(), test_a_dev_only_requirements_file_keeps_the_pyproject_selection(), test_a_hostile_setup_cfg_line_is_parsed_in_linear_time(), test_a_huge_dotted_key_is_refused_quickly() (+34 more)

### Community 114 - "CommentJira"
Cohesion: 0.11
Nodes (33): marker(), report_text(), ReportState, rig(), test_a_permanent_failure_is_recorded_once(), test_a_report_is_stored_before_the_post_and_settles_out_of_the_retry_index(), test_a_stale_claim_is_recovered_once_and_concurrent_claims_get_one_winner(), test_cancel_settles_only_a_pending_report() (+25 more)

### Community 115 - "DestinationPolicy"
Cohesion: 0.08
Nodes (26): _browser_policy(), DestinationPolicy, decide(), _policy(), test_an_owner_denied_host_also_denies_its_subdomains_and_cidrs_are_honoured(), test_the_host_addresses_the_runtime_gives_the_container_are_collected(), test_non_routable_and_translated_addresses_are_refused(), test_private_and_public_addresses_stay_allowed() (+18 more)

### Community 116 - "test_queue_stubbed.py"
Cohesion: 0.14
Nodes (38): serialize_item(), claimed(), _client(), condition_failed(), FixedClock, job_item(), message(), receive() (+30 more)

### Community 117 - "test_llm_provider.py"
Cohesion: 0.10
Nodes (32): _build(), build_chat_model(), _floci_bedrock(), bedrock(), floci_bedrock(), s(), test_an_empty_bedrock_endpoint_means_real_bedrock(), test_anthropic_builds_the_claude_api_model_without_a_network_call() (+24 more)

### Community 118 - "test_worker.py"
Cohesion: 0.09
Nodes (31): _dead(), job(), MemoryQueue, _ok(), _retry(), _RetryAfter, _slow(), test_a_claimed_job_is_logged_with_its_attempt_and_never_its_payload() (+23 more)

### Community 119 - "test_workflow_browser.py"
Cohesion: 0.11
Nodes (32): browser_for_phase(), _target_hosts(), _events(), test_a_cleanup_failure_after_the_agent_finished_is_still_closed_and_finished(), test_a_finished_run_logs_started_with_sorted_hosts_then_closed(), test_a_session_that_cannot_start_logs_neither_started_nor_closed(), test_an_agent_failure_is_logged_as_not_finished_and_still_propagates(), test_nothing_is_logged_without_a_provider_or_targets() (+24 more)

### Community 120 - "credentials.py"
Cohesion: 0.08
Nodes (17): 17. Slice 4: credentials, screenshots the model can see, browser evidence (implemented), Credential, CredentialError, CredentialStore, _host(), _parse(), _ports(), _text() (+9 more)

### Community 121 - "aws_lambda_function.webhook"
Cohesion: 0.09
Nodes (43): aws_apigatewayv2_api.webhook, aws_apigatewayv2_integration.webhook, aws_apigatewayv2_route.jira, aws_apigatewayv2_stage.default, aws_cloudwatch_log_group.function, aws_iam_role_policy.webhook, aws_iam_role_policy.webhook_secret, aws_iam_role.webhook (+35 more)

### Community 122 - "test_slice4_config.py"
Cohesion: 0.10
Nodes (29): build_browser_provider(), settings(), test_a_deployment_that_configured_no_browser_image_starts_without_a_browser(), test_an_issue_without_a_website_never_needs_the_browser_image(), test_the_browser_is_on_by_default(), clean_environment(), settings(), test_a_credentials_file_with_wrong_permissions_stops_start_up() (+21 more)

### Community 123 - "FakeGitHub"
Cohesion: 0.11
Nodes (3): Request, MultiHub, FakeGitHub

### Community 124 - "test_execution_adapters.py"
Cohesion: 0.13
Nodes (29): bound_tests(), check(), Counting, engine_run(), FakeChecks, passed_test(), profile(), _settings() (+21 more)

### Community 125 - "JiraIssue"
Cohesion: 0.09
Nodes (16): JiraAttachment, JiraCommentList, JiraIssue, JiraRichText, JiraIssueReader, FakeComments, add_tests_fields(), FakeJira (+8 more)

### Community 126 - "repair.py"
Cohesion: 0.09
Nodes (28): _check_detail(), error_head(), _failed_commands(), failing_tests(), failure_fingerprint(), is_actionable(), _names(), no_progress() (+20 more)

### Community 127 - "test_dead_jobs.py"
Cohesion: 0.12
Nodes (25): attempt_in(), dead(), durable_intake(), FakeChild, FakeCoordinator, FakeStore, Recorded, recovery() (+17 more)

### Community 128 - "test_result_capture_fix_wave2.py"
Cohesion: 0.12
Nodes (35): _baseline(), _collect(), _extract(), _partial(), test_a_baseline_with_collection_errors_keeps_the_files_that_collected(), test_a_change_that_repairs_a_collection_error_passes(), test_a_changed_plugin_file_or_an_incomplete_plugin_list_forces_the_check(), test_a_config_file_or_rootdir_that_differs_from_the_baselines_forces_the_check() (+27 more)

### Community 129 - "pathlib"
Cohesion: 0.11
Nodes (25): GitInfo, guard_argv(), _git(), inspect_safety(), _load(), _place(), _primary(), read_git() (+17 more)

### Community 131 - "FakeDriver"
Cohesion: 0.14
Nodes (26): FakeDriver, one(), req(), run(), test_bad_arguments(), test_bad_ids_are_invalid_request_with_null_id(), test_close_ends_the_loop_and_later_requests_are_not_answered(), test_driver_errors_keep_their_code() (+18 more)

### Community 132 - "source_coverage.py"
Cohesion: 0.08
Nodes (23): _ancestors(), _beside(), classify(), _computed_import(), evaluate(), Evidence, import_targets(), _imports() (+15 more)

### Community 133 - "logging.py"
Cohesion: 0.07
Nodes (16): BrowserPort, BrowserProvider, bind_log_context(), configure_logging(), get_logger(), redact_sensitive(), _scrub(), wait_title() (+8 more)

### Community 134 - "test_collector.py"
Cohesion: 0.13
Nodes (24): artifacts(), _att(), _Broken, _collector(), _issue(), _Reader, scope(), test_a_blob_that_cannot_be_fetched_again_is_reported_not_retried_forever() (+16 more)

### Community 136 - "test_publisher_revision.py"
Cohesion: 0.11
Nodes (25): DeliveryOutcome, PublishRig, test_a_branch_of_any_format_is_delivered_retried_and_revised(), commits(), settings(), test_an_invalid_identity_email_is_refused_without_echoing_it(), test_an_unusable_identity_name_is_refused(), test_first_delivery_and_revision_commit_as_the_configured_identity() (+17 more)

### Community 137 - "Worker"
Cohesion: 0.10
Nodes (8): _cancelled_by(), _code(), _lost(), Worker, test_a_dead_hook_cut_off_by_the_maintenance_budget_counts_as_a_failure(), test_the_dispatcher_relays_on_its_interval_and_sweeps_on_its_own(), test_the_relay_keeps_dispatching_while_jira_reporting_hangs(), test_worker_shutdown_with_a_hung_heartbeat_stops_cleanly()

### Community 138 - "test_makefile.py"
Cohesion: 0.13
Nodes (30): _cli(), _parsed(), _phony(), _recipe(), _repo_make(), _targets(), test_acceptance_cleans_up_on_any_exit(), test_approval_key_prints_a_new_key_and_writes_nothing() (+22 more)

### Community 139 - "test_portable_paths.py"
Cohesion: 0.13
Nodes (29): find_repository_root(), ensure_private_root(), checkout(), make_checkout(), notes(), settings(), test_a_dangling_var_symlink_is_not_replaced(), test_a_fresh_clone_gets_a_private_var_and_a_usable_workspace_root() (+21 more)

### Community 140 - "test_proxy_ready_gate.py"
Cohesion: 0.12
Nodes (19): BrowserProxy, HostAddresses, fake_dns(), make_proxy(), make(), failing(), started(), test_a_failing_lookup_keeps_the_proxy_refusing() (+11 more)

### Community 141 - "test_proxy.py"
Cohesion: 0.14
Nodes (24): fetch(), get(), ok(), start_server(), test_a_connect_timeout_is_a_502_not_a_hang(), test_a_long_one_way_download_is_not_cut_by_the_quiet_client_side(), test_a_redirect_is_a_new_request_and_is_judged_on_its_own(), test_a_server_that_never_answers_is_cut_off_at_the_idle_timeout() (+16 more)

### Community 142 - "aws_local_test.py"
Cohesion: 0.11
Nodes (17): check(), check_instance(), check_resources(), check_sandbox(), check_webhook_to_worker(), post(), check_worker(), Instance (+9 more)

### Community 143 - "test_reference_search.py"
Cohesion: 0.12
Nodes (23): SearchHit, SearchResult, AnthropicDocumentSearch, FakeMessages, FakeSearcher, provider(), result_block(), test_a_billed_search_error_is_recorded_and_refused_to_the_agent() (+15 more)

### Community 144 - "test_resolver_tls.py"
Cohesion: 0.12
Nodes (26): classify_resolver_failure(), corporate_ca_certificates(), ca_file(), _env(), FakeDocker, _mounts(), _pem_certificate(), _preparer() (+18 more)

### Community 145 - "test_image_identity.py"
Cohesion: 0.09
Nodes (21): _has_digest(), image_identity_state(), _parse(), Docker, _settings(), test_a_different_image_id_is_a_mismatch(), test_a_digest_reference_must_be_among_the_local_image_repo_digests(), test_a_matching_image_id_is_verified_by_inspecting_the_id_itself() (+13 more)

### Community 146 - "unit/test_composition.py"
Cohesion: 0.09
Nodes (18): describe(), floci_settings(), stub_tables(), test_a_failing_workspace_reaper_does_not_abort_worker_startup(), test_intake_builds_the_dynamodb_webhook_repository_and_no_sqs_or_s3_client(), test_startup_warns_when_automatic_mode_cannot_approve_final(), test_the_jira_reader_fetches_the_task_options_field_when_configured(), test_the_resume_handler_reports_through_the_cleanup_step_and_knows_the_coordinator() (+10 more)

### Community 147 - "json_response"
Cohesion: 0.15
Nodes (30): comment_payload(), comments_page(), json_response(), user(), _reader(), test_bad_comment_page_shape(), test_comment_total_cap_marks_truncation(), handler() (+22 more)

### Community 148 - "main.py"
Cohesion: 0.10
Nodes (20): add_acceptance_parser(), add_github_parser(), build_parser(), main(), add_mappings_parser(), run(), listed(), run() (+12 more)

### Community 149 - "browser_tools.py"
Cohesion: 0.12
Nodes (27): 15. Slice 3: agent tools, Story targets and worker wiring (implemented), 7. Agent tools (smallest surface), allowed_origins(), build_browser_tools(), browser_click(), browser_console(), browser_fill(), browser_login() (+19 more)

### Community 150 - "test_execution_release_candidate.py"
Cohesion: 0.12
Nodes (23): _browser_runtime(), build_candidate(), CandidateError, _inspect(), main(), _run_chrome(), browser_docker(), docker() (+15 more)

### Community 151 - "browser_proxy.py"
Cohesion: 0.09
Nodes (14): _close(), close_response_head(), default_gateways(), _Flow, forward_head(), is_upgrade(), log(), main() (+6 more)

### Community 152 - "test_workspace_limits.py"
Cohesion: 0.11
Nodes (23): _open_fds(), _sandbox(), _swap_on_open(), test_a_crash_mid_write_leaves_no_partial_file(), test_a_directory_replaced_by_a_file_mid_scan_is_skipped(), test_a_directory_swapped_for_a_symlink_mid_scan_is_never_followed(), test_a_post_command_breach_refuses_every_later_command(), test_a_scan_stopped_at_the_root_leaks_no_descriptor() (+15 more)

### Community 153 - "test_engine_fix_wave.py"
Cohesion: 0.15
Nodes (26): _hiding(), test_a_change_that_repairs_a_baseline_collection_error_passes(), answer(), test_a_hook_added_to_a_helper_module_is_compared_with_the_baseline(), test_a_module_named_in_pytest_plugins_is_compared_with_the_baseline(), test_a_plain_source_change_still_needs_no_baseline(), _cmd(), collect() (+18 more)

### Community 154 - "test_checkpointer_dynamo.py"
Cohesion: 0.11
Nodes (12): _blob_graph(), BlobState, _config(), env(), Env, _payload(), test_checkpoints_expire_after_the_configured_retention(), test_floci_enforces_the_dynamodb_item_size_limit() (+4 more)

### Community 155 - "test_artifact_service.py"
Cohesion: 0.09
Nodes (18): ArtifactError, ArtifactRedactionError, ArtifactTooLargeError, prepare_for_storage(), _Doc, test_a_fine_grained_pat_is_redacted_from_artifact_text(), test_a_kind_without_a_policy_fails_closed(), test_attachment_bytes_are_stored_verbatim_and_never_decoded() (+10 more)

### Community 156 - "ArtifactScope"
Cohesion: 0.12
Nodes (6): ArtifactMeta, ArtifactScope, _prefix(), S3Backdoor, FailingArtifacts, FailingOn

### Community 157 - "test_scrubbing_variants.py"
Cohesion: 0.09
Nodes (17): secret_variants(), _finish(), Browser, Cdp, Context, encoded_forms(), Log, logged_in_driver() (+9 more)

### Community 158 - "FakeContext"
Cohesion: 0.07
Nodes (7): FakeBrowser, FakeContext, _Loc, _LoginPage, __aenter__(), _targets(), test_a_second_submit_url_with_another_or_state_changing_query_is_refused()

### Community 159 - "test_settings.py"
Cohesion: 0.13
Nodes (28): s(), test_a_deployed_worker_or_cli_loads_without_the_webhook_keys(), test_a_shells_aws_variables_never_configure_the_application(), test_aws_defaults_name_the_local_resources(), test_aws_resource_names_are_validated(), test_configured_github_outside_development_and_test_requires_a_manual_final_gate(), test_cost_settings_are_read_from_the_environment(), test_cost_settings_default_to_the_documented_values() (+20 more)

### Community 160 - "search_docs"
Cohesion: 0.06
Nodes (33): Architecture (fixed), Browser targets, Code graph, Engineering, Security invariants, Amendments (2026-11-25, owner-approved), Architecture decisions (owner-approved 2026-11-25), Execution sandbox acceptance (2026-12-09) (+25 more)

### Community 161 - "JobRetryableError"
Cohesion: 0.07
Nodes (26): 10. Known limitations, 11. Deferred decisions (not implemented), 12. Last verified, 1. Purpose, 2. Scope, 3. System overview, 4. System context, 5. Container and runtime architecture (+18 more)

### Community 162 - "usage.py"
Cohesion: 0.11
Nodes (13): 6.6 Cost ledger and budget, Capture, Persistence and idempotency, BudgetExceededError, BudgetGuard, extract_usage(), _int(), ReportedUsage (+5 more)

### Community 163 - "test_checkpoint_expiry.py"
Cohesion: 0.12
Nodes (15): checked_thread_id(), _config(), WorkflowRunner, FakeGraph, paused_rig(), resume_job(), test_a_successful_resume_posts_no_failure_report(), test_an_attempt_waiting_at_a_gate_can_fail() (+7 more)

### Community 164 - "ArtifactStore"
Cohesion: 0.15
Nodes (4): ArtifactStore, TestS3StoreContract, ArtifactBackdoor, ArtifactStoreContract

### Community 165 - "test_preflight.py"
Cohesion: 0.12
Nodes (22): MultiRepoBlockedError, declarations_for(), safe_detail(), test_the_owner_preflight_record_is_stored_without_any_token(), Changes, durable(), Queue, coordinator() (+14 more)

### Community 166 - "test_graphify_hook.py"
Cohesion: 0.20
Nodes (22): repo(), Repo, runs(), test_added_renamed_and_deleted_files_are_reflected(), test_check_fails_when_graphify_fails(), test_check_passes_when_fresh_and_fails_when_stale(), test_commit_all_flag_includes_the_refreshed_graph(), test_commit_without_source_changes_does_not_rebuild() (+14 more)

### Community 167 - "resolver_network.py"
Cohesion: 0.12
Nodes (16): ResolverEgress, _index_reachable(), _ok(), _requirements(), test_a_proxy_left_by_a_sigkilled_worker_is_removed_by_the_next_route(), test_resolver_route_allows_only_the_index_through_the_proxy(), test_the_resolver_egress_proxy_is_bounded_in_cpu_swap_and_open_files(), Docker (+8 more)

### Community 168 - "s3_artifacts.py"
Cohesion: 0.11
Nodes (15): _mapped(), _error_code(), list_keys(), put_if_absent(), read_bounded(), S3ObjectExists, S3ObjectMissing, S3ObjectTooLarge (+7 more)

### Community 169 - "to_rich_text"
Cohesion: 0.15
Nodes (25): _attr(), _blocks(), _children(), _inline(), _list(), _render(), _State, to_rich_text() (+17 more)

### Community 170 - "test_blocked_validation.py"
Cohesion: 0.14
Nodes (19): assert_blocked_without_delivery(), bad(), FailingAfterImplementation, implement(), on_test(), rig_with(), run(), test_a_blocked_attempt_cannot_be_approved_or_delivered_by_a_person() (+11 more)

### Community 171 - "DockerSandbox"
Cohesion: 0.09
Nodes (4): DockerSandbox, _run_capped(), test_a_read_only_sandbox_refuses_uploads_and_reads_safely(), test_only_workspace_paths_are_accepted()

### Community 172 - "test_pipeline.py"
Cohesion: 0.15
Nodes (18): checkbox_state(), document_hashes(), h2_status(), test_a_marked_checkbox_is_still_not_granted_by_the_pipeline(), test_a_passing_report_does_not_authorize_anthropic_github_aws_or_h2(), test_decide_has_no_budget_or_owner_parameter(), FakeRunner, git_info() (+10 more)

### Community 173 - "RejectionCode"
Cohesion: 0.13
Nodes (17): RejectionCode, VerificationResult, JiraCloudSignatureVerifier, adf(), sign(), test_altered_body_mismatch(), test_malformed_signature(), test_missing_signature() (+9 more)

### Community 174 - "test_browser_release.py"
Cohesion: 0.18
Nodes (22): BrowserReleaseManifest, _fresh_cache(), _image_of(), _manifest(), Probe, _settings(), _start(), test_a_local_image_that_is_not_the_approved_artifact_is_refused() (+14 more)

### Community 175 - "test_jira_attachments.py"
Cohesion: 0.10
Nodes (15): BasicAuthenticator, _att(), _raw(), _reader(), test_attachment_metadata_is_kept_and_urls_are_dropped(), test_download_errors_map_to_jira_errors(), test_download_refuses_a_non_numeric_id_before_any_request(), test_download_timeouts_are_retried_then_raised_as_retryable() (+7 more)

### Community 176 - "test_errors.py"
Cohesion: 0.15
Nodes (23): assert_clean(), _Broken, cancelled(), failed(), sleeps(), Sleeps, stubbed(), test_cancellation_for_other_reasons_names_the_reason_only() (+15 more)

### Community 177 - "execution_references.py"
Cohesion: 0.14
Nodes (17): _aliases(), _argument(), _checked(), _dotted(), _hides_failure(), _ignored(), _literal(), _may_not_pass() (+9 more)

### Community 178 - "test_env_scripts.py"
Cohesion: 0.23
Nodes (25): assert_no_values(), files(), run(), test_a_file_that_is_not_utf8_is_reported_by_path_only(), test_an_advanced_setting_is_known_and_survives_a_sync(), test_an_empty_required_key_counts_as_missing(), test_an_unclosed_quote_never_turns_value_lines_into_key_names(), test_apply_backs_up_and_rewrites_with_the_example_comments() (+17 more)

### Community 179 - "graphify-validation.yml"
Cohesion: 0.08
Nodes (30): concurrency, cancel-in-progress, group, if, runs-on, steps, timeout-minutes, jobs (+22 more)

### Community 180 - "aws/outputs.tf"
Cohesion: 0.11
Nodes (30): aws_cloudwatch_log_group.worker, aws_cloudwatch_metric_alarm.jobs_dlq, aws_dynamodb_table.this, aws_iam_role_policy.worker, aws_s3_bucket_lifecycle_configuration.this, aws_s3_bucket_public_access_block.this, aws_s3_bucket_server_side_encryption_configuration.this, aws_s3_bucket.this (+22 more)

### Community 181 - "test_local_status.py"
Cohesion: 0.16
Nodes (20): main(), _client(), _default_queue_name(), _missing(), _outbox_client(), _queue_stub(), _queue_with(), _Stub (+12 more)

### Community 182 - "test_release_enforcement.py"
Cohesion: 0.19
Nodes (19): ReleaseManifest, _fresh_manifest_cache(), _manifest(), _no_manifest(), Probe, _prod(), _start(), test_a_local_image_that_is_not_the_approved_artifact_is_refused() (+11 more)

### Community 183 - "test_delivery_evidence.py"
Cohesion: 0.17
Nodes (23): captured(), honest(), automatic(), awaiting_final(), _legacy(), on_test(), _other_attempt(), _other_changeset() (+15 more)

### Community 184 - "test_execution_image.py"
Cohesion: 0.14
Nodes (21): _dockerfile(), FakeDocker, LabelledDocker, launcher_protocol(), _run(), test_an_image_built_before_the_result_protocol_is_outdated_and_rebuilt(), test_an_image_with_the_current_protocol_is_present_and_not_rebuilt(), test_build_context_is_only_dockerfile_and_requirements() (+13 more)

### Community 185 - "test_agent_integration.py"
Cohesion: 0.10
Nodes (16): story(), test_a_multi_repository_run_is_told_what_the_other_repositories_are_for(), test_a_single_repository_run_is_told_what_its_repository_is_for(), test_nothing_is_added_without_a_mapping(), build(), captured(), _Session, settings() (+8 more)

### Community 186 - "Job"
Cohesion: 0.10
Nodes (16): Job, Tracker, test_a_dead_hook_gets_the_code_and_a_failing_one_is_listed_again(), refused(), test_a_failing_on_dead_hook_never_escapes(), refused(), test_a_hung_heartbeat_times_out_before_the_lease_runs_out_and_records_nothing(), test_a_job_that_ends_dead_runs_its_kind_on_dead_hook_once() (+8 more)

### Community 187 - "test_a_rate_limited_reference_stores_nothing_and_retries_the_intake_job"
Cohesion: 0.09
Nodes (13): annotations(), mappings_of(), selected(), _never(), Resolver, target_of(), test_a_blocked_multi_repository_intake_is_reported_once(), get_issue() (+5 more)

### Community 188 - "test_delivery_eligibility.py"
Cohesion: 0.21
Nodes (24): _evidence(), passed(), baseline(), refusals(), _runner(), test_a_blocked_source_coverage_check_is_refused_whatever_the_decision(), test_a_legacy_report_is_refused_first_as_missing_evidence(), test_a_legacy_report_without_evidence_is_never_deliverable() (+16 more)

### Community 189 - "environment"
Cohesion: 0.07
Nodes (29): name, FLOCI_DEFAULT_REGION, FLOCI_SERVICES_DOCKER_NETWORK, FLOCI_SERVICES_UI_BIND_ADDRESS, FLOCI_SERVICES_UI_IMAGE, FLOCI_STORAGE_MODE, FLOCI_STORAGE_PERSISTENT_PATH, FLOCI_STORAGE_SERVICES_DYNAMODB_ITEM_LAYOUT (+21 more)

### Community 190 - "LimitBreach"
Cohesion: 0.13
Nodes (15): WorkspaceDiskSpaceLowError, WorkspaceFileCountError, WorkspaceLimitError, evaluate(), LimitBreach, measure(), WorkspaceQuota, TreeUsage (+7 more)

### Community 191 - "tools.py"
Cohesion: 0.12
Nodes (13): Multi-repository, research and cost guards (2026-11-26), render(), lines(), render(), build_reference_tool(), fetch_reference(), build_search_tool(), one_line() (+5 more)

### Community 192 - "browser-image-release.yml"
Cohesion: 0.07
Nodes (28): concurrency, cancel-in-progress, group, defaults, run, BUILDX_NO_DEFAULT_ATTESTATIONS, REFERENCE, jobs (+20 more)

### Community 193 - "execution-image-release.yml"
Cohesion: 0.07
Nodes (28): concurrency, cancel-in-progress, group, defaults, run, BUILDX_NO_DEFAULT_ATTESTATIONS, REFERENCE, jobs (+20 more)

### Community 194 - "node-image-release.yml"
Cohesion: 0.07
Nodes (28): concurrency, cancel-in-progress, group, defaults, run, BUILDX_NO_DEFAULT_ATTESTATIONS, REFERENCE, jobs (+20 more)

### Community 195 - "test_model_fallback.py"
Cohesion: 0.16
Nodes (17): tool(), answer(), down(), note(), plan_answer(), provider(), respond(), run() (+9 more)

### Community 196 - "InMemoryWebhookRepository"
Cohesion: 0.13
Nodes (17): WebhookHandler, InMemoryWebhookRepository, _Exploding, handler(), json_logging(), _LoopRecordingRepository, repo(), service() (+9 more)

### Community 197 - "GateStatus"
Cohesion: 0.19
Nodes (20): decide(), GateStatus, _filled(), _gate(), _replace(), test_a_blocked_mandatory_gate_is_blocked(), test_a_complete_local_pass_is_approved(), test_a_duplicate_gate_is_incomplete() (+12 more)

### Community 198 - "test_repair_cycles.py"
Cohesion: 0.20
Nodes (19): assert_not_delivered(), automatic(), bad(), kinds(), run(), test_a_change_that_passes_first_time_spends_no_repair_cycle(), test_a_failed_run_still_records_its_usage(), implement() (+11 more)

### Community 199 - "config.py"
Cohesion: 0.13
Nodes (10): canonical_host(), _embedded_ipv4(), endpoint_denials(), is_private(), parse_ip(), parse_legacy_ipv4(), target_sites(), valid_host_name() (+2 more)

### Community 200 - "test_node_checks_docker.py"
Cohesion: 0.16
Nodes (15): _check(), baseline(), _docker(), docker_ready(), _pkg(), test_a_failing_lint_is_blamed_on_the_change_only_when_the_base_passes(), test_a_js_file_with_jsx_defers_to_the_repository_script(), test_a_jsx_change_is_judged_by_the_repository_lint_script_in_the_sandbox() (+7 more)

### Community 201 - "test_aws_terraform.py"
Cohesion: 0.12
Nodes (17): approval_delete_statements(), allowed(), run_prepare(), setting_names(), statements(), test_artifacts_are_write_once(), test_delete_item_matches_the_application_access_policy(), test_every_environment_variable_the_stack_sets_is_a_setting() (+9 more)

### Community 202 - "test_webhook_items.py"
Cohesion: 0.12
Nodes (14): new_job(), NewJob, accepted(), FixedClock, issue_taken(), _no_sleep(), stubbed(), test_a_missing_guard_after_a_cancellation_is_a_persistence_error() (+6 more)

### Community 203 - "test_resolver_tls_docker.py"
Cohesion: 0.15
Nodes (14): EgressViaTestNetwork, Index, Pki, _preparer(), _request(), _requirements(), _run(), test_the_coding_sandbox_has_no_network() (+6 more)

### Community 204 - "test_jira_architecture.py"
Cohesion: 0.12
Nodes (16): _imports(), test_application_depends_only_inward(), test_domain_has_no_http_or_web_imports(), test_httpx_is_a_runtime_dependency(), test_no_http_route_exposes_jira_rest(), test_no_http_write_calls_in_jira_integration(), test_the_reporter_only_adds_a_comment(), imports() (+8 more)

### Community 205 - "pipeline.py"
Cohesion: 0.18
Nodes (16): _junit(), _terraform(), GateResult, GateSpec, _block(), _failed(), _safety_gate(), blocked() (+8 more)

### Community 206 - "test_browser_login_redirect_docker.py"
Cohesion: 0.14
Nodes (13): _requirements(), bodies(), login(), _requirements(), test_a_307_or_308_answer_to_the_login_post_never_repeats_the_password(), test_a_get_redirect_chain_to_a_state_changing_path_never_reaches_it(), test_a_redirect_of_the_login_post_to_a_state_changing_path_is_not_followed(), test_a_second_submit_button_with_a_state_changing_query_makes_it_no_login_form() (+5 more)

### Community 207 - "test_stored_target.py"
Cohesion: 0.17
Nodes (15): RefusingPublisher, run(), test_a_branch_pushed_by_an_earlier_delivery_run_is_still_named(), test_a_failure_after_the_branch_was_pushed_names_the_branch(), test_a_failure_before_any_branch_still_says_no_branch_exists(), test_a_grant_revoked_before_publishing_reaches_no_publisher(), test_a_grant_revoked_before_the_baseline_stops_without_a_workspace(), test_a_missing_write_permission_is_terminal_and_names_the_permission() (+7 more)

### Community 208 - "DynamoDB data model, job model and checkpointer"
Cohesion: 0.08
Nodes (25): 10.1 DynamoDB (`docs/services/dynamodb.md` at 2.5.0), 10.2 SQS and S3 (used by the job model and artifact store), 10.3 Bedrock Runtime (`docs/services/bedrock-runtime.md` at 2.5.0), 10.4 Gaps to design and test around, 10. Floci 2.5.0 verification, 11. LLM modes, 12. Where data lives, 13. Cost (+17 more)

### Community 209 - "test_teardown_shield.py"
Cohesion: 0.15
Nodes (12): drain_teardowns(), tear_down(), _teardown_done(), Runtime, Sandboxes, test_a_second_cancellation_cannot_interrupt_the_teardown(), test_a_teardown_cut_off_by_cancellation_can_be_awaited_before_the_loop_closes(), test_both_steps_run_in_order() (+4 more)

### Community 210 - "_env.sh"
Cohesion: 0.15
Nodes (20): ensure_queue(), queue_attribute(), 10-sqs.sh script, 20-s3.sh script, create_table(), ensure_table(), gsi_layout(), 60-dynamodb.sh script (+12 more)

### Community 211 - "worker.py"
Cohesion: 0.10
Nodes (10): claimed(), JobClaim, backoff_seconds(), _correlation_ids(), _LeaseLost, retry_delay_seconds(), _ShutdownCancelled, bound_log_context() (+2 more)

### Community 212 - "test_boundaries.py"
Cohesion: 0.13
Nodes (16): acceptance_criteria(), Story, story_of(), imports(), story(), test_a_story_without_a_url_is_unchanged(), test_the_agent_package_sees_the_browser_only_through_the_port_and_the_url_rules(), test_the_browser_package_is_confined_to_the_worker_and_the_container() (+8 more)

### Community 213 - "WorkspaceMonitor"
Cohesion: 0.11
Nodes (5): _in_monitor_thread(), body(), settle(), WorkspaceMonitor, test_a_failing_kill_still_stops_the_phase()

### Community 214 - "lambda_handler.py"
Cohesion: 0.16
Nodes (10): error_body(), result_body(), _event_parts(), _headers(), _method(), _Refused, _request_id(), _response() (+2 more)

### Community 215 - "test_verify_cli.py"
Cohesion: 0.17
Nodes (12): hub(), run(), settings(), test_a_missing_or_invalid_pat_fails_without_echoing_it(), test_a_next_page_on_another_host_is_refused(), test_a_transport_failure_is_sanitised(), test_an_unparseable_next_link_is_a_typed_failure_without_a_traceback(), test_json_output_is_one_document_without_the_token() (+4 more)

### Community 216 - "headers"
Cohesion: 0.29
Nodes (22): body_bytes(), headers(), make(), reject_code(), test_content_type_must_be_json(), test_delivery_id_missing_or_malformed_rejected(), test_duplicate_delivery_is_reported_duplicate(), test_every_issue_type_starts_a_change_request() (+14 more)

### Community 217 - "aws_instance.worker"
Cohesion: 0.15
Nodes (23): aws_iam_instance_profile.worker, aws_iam_role_policy_attachment.worker_ssm, aws_iam_role.worker, aws_instance.worker, aws_s3_object.source, aws_security_group.worker, aws_vpc_security_group_egress_rule.worker, data.aws_iam_policy_document.assume_ec2 (+15 more)

### Community 218 - "MemoryReportStore"
Cohesion: 0.11
Nodes (6): ReportRecord, intake_report_id(), MemoryReportStore, FlakyStore, test_a_dead_intake_whose_request_got_an_attempt_meanwhile_cancels_its_report(), raced()

### Community 219 - "aws/variables.tf"
Cohesion: 0.16
Nodes (20): data.aws_vpc.worker, Terraform module: infra/terraform/aws, local.worker_environment, module.webhook, provider.aws, var.app_env, var.aws_region, var.browser_enabled (+12 more)

### Community 220 - "GitHubRequestPolicy"
Cohesion: 0.10
Nodes (3): gate_key(), GitHubRequestPolicy, RateLimit

### Community 221 - "run_local"
Cohesion: 0.18
Nodes (11): AcceptanceCommandError, AcceptanceError, CommandResult, _cases(), CommandRunner, _commands(), _ensure_work(), _pytest() (+3 more)

### Community 222 - "MemoryRevisionStore"
Cohesion: 0.14
Nodes (4): RevisionConflictError, predecessors(), FakePullRequests, MemoryRevisionStore

### Community 223 - "test_linux_sandbox_workflow.py"
Cohesion: 0.09
Nodes (5): test_compose_pins_the_console_to_loopback(), test_every_approved_image_is_pulled_by_digest_and_never_built(), test_every_third_party_action_is_pinned_to_a_full_commit_sha(), test_it_runs_on_a_hosted_ubuntu_runner_with_a_timeout(), test_it_touches_no_secret_deployment_or_repository_write_path()

### Community 224 - "test_architecture.py"
Cohesion: 0.17
Nodes (14): files(), imports(), test_github_adapters_use_rest_only_and_keep_the_token_out_of_urls_and_processes(), test_github_writes_never_merge_force_or_touch_other_verbs(), test_no_redis_and_no_static_allowlist(), test_nothing_imports_a_sql_driver_orm_or_migration_tool(), test_only_the_anthropic_and_bedrock_providers_exist(), test_sdk_imports_are_confined() (+6 more)

### Community 225 - "test_checkpointer.py"
Cohesion: 0.15
Nodes (9): _build(), RecordingSaver, test_a_checkpoint_with_an_implementation_plan_round_trips_without_a_warning(), test_the_built_saver_uses_the_allow_listed_serializer_everywhere(), test_the_checkpoint_ttl_follows_acca_checkpoint_ttl_days(), test_the_local_saver_uses_the_app_session_and_the_floci_endpoint_for_s3(), test_the_runner_builds_short_thread_ids(), test_without_an_override_s3_offload_has_no_endpoint() (+1 more)

### Community 227 - "Local end-to-end run: one real Jira issue, one command"
Cohesion: 0.10
Nodes (21): Approval signing key, Approvals, reports and failed jobs, Command reference, Dry run, then the real run, Duplicates, `.env` settings for a real run, Issue Summary, Jira issues, runs and results (+13 more)

### Community 228 - "doctor.py"
Cohesion: 0.20
Nodes (10): arch_label(), ca_status(), check_docker(), check_uv(), classify_error(), find_python(), find_tool(), main() (+2 more)

### Community 229 - "Page"
Cohesion: 0.22
Nodes (16): fetch(), comment_page_items(), collect_pages(), Page, _fetcher(), fetch(), test_collects_all_pages(), test_empty_first_page() (+8 more)

### Community 230 - "test_bedrock_proxy.py"
Cohesion: 0.17
Nodes (10): _docker(), _image(), MemoryStore, Proxy, proxy(), read_file(), settings(), test_a_stream_is_translated_into_bedrock_events() (+2 more)

### Community 231 - "test_login_runner.py"
Cohesion: 0.17
Nodes (12): granted(), post(), PostRoute, test_a_route_decision_that_raises_is_a_refusal_never_a_hang(), test_a_valid_login_reaches_the_driver_with_the_default_timeout(), test_credentials_are_scrubbed_from_every_output_the_page_can_influence(), test_login_arguments_are_validated_and_errors_never_echo_values(), test_no_grant_expired_grant_and_used_grant_mean_read_only() (+4 more)

### Community 232 - "test_execution_references.py"
Cohesion: 0.22
Nodes (17): check(), run(), test_a_deleted_module_still_loaded_by_name_is_blocked(), test_a_hidden_assertion_or_an_aliased_block_is_not_evidence(), test_a_launch_inside_a_test_that_cannot_pass_is_not_evidence(), test_a_literal_dynamic_reference_links_the_module(), test_a_load_whose_failure_is_expected_or_swallowed_is_not_evidence(), test_a_test_helper_that_runs_the_command_counts() (+9 more)

### Community 233 - "browser_app.py"
Cohesion: 0.12
Nodes (3): Handler, _redirect(), Handler

### Community 234 - "acceptance/report.py"
Cohesion: 0.19
Nodes (13): owner_authorization(), AcceptanceReport, _actual(), build_report(), _focus(), _gate(), _handoff(), _matrix() (+5 more)

### Community 235 - "test_node_image_docker.py"
Cohesion: 0.17
Nodes (12): check_image_present(), _docker(), docker_ready(), _exec(), sandbox(), test_a_python_image_is_never_taken_for_the_node_image(), test_node_options_are_empty_in_the_sandbox(), test_the_effective_controls_are_recorded_for_the_linux_acceptance_run() (+4 more)

### Community 236 - "test_node_image_release_workflow.py"
Cohesion: 0.16
Nodes (14): _steps(), test_checkout_does_not_keep_the_token(), test_every_third_party_action_is_pinned_to_a_full_commit_sha(), test_exactly_one_published_digest_is_required(), test_it_deploys_nothing_approves_nothing_and_writes_to_no_repository(), test_it_runs_the_existing_harness_unchanged_and_requires_linux(), test_only_the_node_image_is_built_tagged_or_pushed(), test_the_evidence_is_kept_even_when_a_step_fails() (+6 more)

### Community 237 - "AI Code Change Agent: Low-Level Design"
Cohesion: 0.13
Nodes (16): 7.1 Local (development and test), 7.2 Staging and production, 7. Infrastructure, 10. Artifact storage, 12.1 Fields, 12.2 Cross-field rules (`core/config.py:343-453`), 12. Configuration reference, 13. CLI reference (+8 more)

### Community 238 - "_SpaceArbiter"
Cohesion: 0.13
Nodes (7): _key(), _SpaceArbiter, test_low_free_space_stops_only_the_growing_workspace(), monitor(), test_low_free_space_without_a_growing_workspace_stops_nobody(), test_one_floor_stop_at_a_time_until_its_workspace_is_destroyed(), kill()

### Community 239 - "test_sandbox_cleanup.py"
Cohesion: 0.19
Nodes (7): _PlantsEntry, _Raises, test_an_agent_created_link_or_special_file_fails_the_attempt_closed(), test_the_sandbox_and_workspace_are_cleaned_when_the_agent_raises(), test_the_sandbox_and_workspace_are_cleaned_when_the_phase_is_cancelled(), _to_implementation(), _workspaces()

### Community 240 - "check_execution_image.py"
Cohesion: 0.21
Nodes (9): build_argv(), ca_file(), _dotenv_value(), expected_protocol(), image_protocol(), inspect_image(), main(), resolve_image() (+1 more)

### Community 241 - "test_node_dependency_preparer.py"
Cohesion: 0.26
Nodes (12): project_request(), FakeDocker, preparer(), test_a_bundle_root_below_a_symlinked_directory_still_verifies(), test_a_failed_npm_ci_reports_a_fixed_code_never_its_output(), test_a_link_that_leaves_the_tree_is_still_refused(), test_a_modified_lockfile_is_never_published(), test_a_tampered_cached_tree_is_rebuilt() (+4 more)

### Community 242 - "Any"
Cohesion: 0.17
Nodes (4): Future worker deployment (proposed, not implemented), Reporter, Runtime, SandboxStarter

### Community 243 - "test_score.py"
Cohesion: 0.28
Nodes (14): _file_of(), parse_junit(), score_suite(), _status(), test_a_failure_and_an_error_are_recorded(), test_a_nonzero_exit_without_a_coverage_explanation_fails_the_suite(), test_a_parse_error_fails_every_junit_gate(), test_a_skip_fails_the_gate() (+6 more)

### Community 244 - "re"
Cohesion: 0.12
Nodes (13): _as_list(), _requirements(), test_the_webhook_secret_comes_from_secrets_manager_only(), test_terraform_and_bootstrap_enable_the_same_ttl_attributes(), test_terraform_decodes_the_same_schema_files(), test_node_is_optional_and_off_by_default(), variable_block(), test_the_only_secret_is_the_runs_own_token() (+5 more)

### Community 245 - "local_status.py"
Cohesion: 0.21
Nodes (10): app_table_name(), _depths(), floci(), idle(), infra(), job_queue_name(), _outbox(), _outbox_lines() (+2 more)

### Community 246 - "parse_task_options"
Cohesion: 0.25
Nodes (11): parse_task_options(), TaskOptionError, checkboxes(), issue_with(), test_a_value_that_is_not_an_option_list_is_refused(), test_an_unknown_label_is_a_typed_refusal(), test_free_text_in_the_description_is_never_an_option(), test_missing_null_or_empty_is_no_option_so_no_tests() (+3 more)

### Community 248 - "test_webhook_ingress_policy.py"
Cohesion: 0.19
Nodes (11): _actions(), _policy(), _statement(), test_dynamodb_grants_exactly_the_intake_actions_on_the_table_only(), test_dynamodb_is_limited_to_the_intake_partitions(), test_logs_are_limited_to_the_function_log_group(), test_no_other_service_is_granted(), test_policy_has_only_the_dynamodb_and_logs_statements() (+3 more)

### Community 249 - "test_private_policy.py"
Cohesion: 0.20
Nodes (14): judged(), parse_policy(), policy_for(), test_a_named_host_cannot_move_to_other_private_addresses_during_the_session(), test_a_target_of_the_issue_may_resolve_to_any_private_form(), test_a_target_that_also_resolves_publicly_may_not_reach_private_addresses(), test_an_http_target_may_upgrade_to_https_but_not_the_reverse(), test_authorisation_is_for_the_host_and_port_only() (+6 more)

### Community 250 - "test_browser_image_release_workflow.py"
Cohesion: 0.18
Nodes (12): _steps(), test_checkout_does_not_keep_the_token(), test_every_third_party_action_is_pinned_to_a_full_commit_sha(), test_exactly_one_published_digest_is_required(), test_it_deploys_nothing_approves_nothing_and_writes_to_no_repository(), test_it_runs_the_existing_harness_unchanged_and_requires_linux(), test_the_evidence_is_kept_even_when_a_step_fails(), test_the_image_is_built_once_and_only_in_the_publish_job() (+4 more)

### Community 251 - "test_execution_image_release_workflow.py"
Cohesion: 0.18
Nodes (12): _steps(), test_checkout_does_not_keep_the_token(), test_every_third_party_action_is_pinned_to_a_full_commit_sha(), test_exactly_one_published_digest_is_required(), test_it_deploys_nothing_approves_nothing_and_writes_to_no_repository(), test_it_runs_the_existing_harness_unchanged_and_requires_linux(), test_the_evidence_is_kept_even_when_a_step_fails(), test_the_image_is_built_once_and_only_in_the_publish_job() (+4 more)

### Community 252 - "ADR-010: Dynamic dependency provisioning by trusted infrastructure"
Cohesion: 0.12
Nodes (17): ADR-010: Dynamic dependency provisioning by trusted infrastructure, Alternatives, Amendment: manifest discovery (2026-12-04), Behaviour before this ADR (C2), Context, Decision, Hardening and verified behaviour (2026-11-26), Implemented form (+9 more)

### Community 253 - "S2138: dynamic browser access (architecture)"
Cohesion: 0.12
Nodes (17): 10. Downloads and uploads, 11. Events, 12. Limitations (stated up front), 13. Official documentation checked (and what it changed), 16. Security close-out (read-only browsing and denied host addresses), 18. AWS deployment notes (browser), 19. Browser image release identity (implemented; the manifest `release/browser-image.json` is committed), 1. Goal and non-goals (+9 more)

### Community 254 - "with"
Cohesion: 0.15
Nodes (17): GITHUB_TOKEN, IMAGE_PIN_SOURCE, steps, env, id, if, name, run (+9 more)

### Community 255 - "with"
Cohesion: 0.15
Nodes (17): GITHUB_TOKEN, IMAGE_PIN_SOURCE, steps, env, id, if, name, run (+9 more)

### Community 256 - "with"
Cohesion: 0.15
Nodes (17): GITHUB_TOKEN, IMAGE_PIN_SOURCE, steps, env, id, if, name, run (+9 more)

### Community 257 - "floci"
Cohesion: 0.12
Nodes (16): name, name, FLOCI_SERVICES_DOCKER_NETWORK, FLOCI_SERVICES_UI_ENABLED, container_name, environment, networks, ports (+8 more)

### Community 258 - "pricing.py"
Cohesion: 0.15
Nodes (5): _from_doc(), ModelPricing, Rates, _rates(), test_the_price_file_example_in_the_doc_loads_and_replaces_the_built_in_table()

### Community 259 - "test_node_dependency_toolchain.py"
Cohesion: 0.27
Nodes (12): decode_inputs(), project(), tarball(), test_a_bundle_without_a_preparer_is_unavailable_and_nothing_is_a_no_op(), test_an_unsupported_project_is_refused_with_a_fixed_code(), test_every_ecosystem_takes_the_same_discovery_and_bundle_path(), test_no_lockfile_is_refused(), test_nothing_discovered_means_nothing_to_bundle() (+4 more)

### Community 260 - "test_workflow.py"
Cohesion: 0.26
Nodes (11): approve(), status(), test_a_profile_without_the_python_toolchain_blocks_the_attempt(), test_a_rejected_plan_ends_the_workflow(), test_a_thread_index_failure_never_fails_the_phase(), test_a_validation_failure_is_repaired_once_with_feedback(), test_an_operator_rejection_at_the_final_gate_names_that_gate(), test_an_operator_rejection_reason_is_shown_in_jira() (+3 more)

### Community 261 - "test_settings_docs.py"
Cohesion: 0.22
Nodes (13): configuration_rows(), documented_names(), env_name(), example_blocks(), secret_names(), setting_names(), test_env_example_assigns_a_short_list_of_settings_once_each(), test_env_example_offers_the_optional_settings_commented_out() (+5 more)

### Community 262 - "lambda_handler"
Cohesion: 0.20
Nodes (12): 1.1 Package tree, 1.2 Entry points, 1. Repository and module architecture, lambda_handler(), reset(), test_a_deployed_cold_start_without_webhook_config_is_503_and_retried(), test_a_settings_failure_before_logging_is_configured_logs_one_json_line(), test_an_invalid_configuration_at_cold_start_is_500_and_logs_only_the_class() (+4 more)

### Community 263 - "RunnerError"
Cohesion: 0.14
Nodes (8): ADR-018: Host-bound browser credentials, a single login POST, screenshots the model can see, browser evidence, Consequences, Context, Decision, _parse_args(), RunnerError, test_a_header_value_is_reduced_to_a_plain_code(), test_the_proxy_refusal_headers_become_clear_errors()

### Community 264 - "Operations runbook: local commands and troubleshooting"
Cohesion: 0.12
Nodes (16): 1. Daily commands, 3. How to read a failed issue, 4. Issue attachments: skipped files and attachment failures, 5. Why the draft PR line can be empty in `run-issue`, 6. Workspace limits and the workspace reaper, 7. Agent loop: repair cycles, budgets and retries, 8. Review revisions (`/revise`, ADR-022), Commit identity (+8 more)

### Community 265 - "linux-sandbox-acceptance.yml"
Cohesion: 0.12
Nodes (15): runs-on, timeout-minutes, concurrency, cancel-in-progress, group, defaults, run, jobs (+7 more)

### Community 266 - "test_workspace_reaper_dynamo.py"
Cohesion: 0.34
Nodes (7): ServiceAttemptStatus, now(), test_a_completed_job_removes_and_an_unreadable_state_skips(), test_a_lease_held_by_another_worker_is_kept(), test_an_active_lease_keeps_and_an_expired_one_removes(), test_an_expired_lease_within_the_grace_is_kept(), World

### Community 267 - "UUID"
Cohesion: 0.13
Nodes (4): HangingBeatQueue, test_a_handler_that_finishes_after_a_heartbeat_timeout_is_not_completed(), test_a_hung_heartbeat_does_not_delay_a_job_that_finishes_in_time(), quick()

### Community 268 - "test_command_policy.py"
Cohesion: 0.26
Nodes (13): check(), test_allowed_commands(), test_bad_cwd(), test_cross_family_executables_are_rejected(), test_cwd_ok(), test_denied_commands(), test_empty_argv(), test_environment_is_allow_listed() (+5 more)

### Community 269 - "steps"
Cohesion: 0.13
Nodes (15): steps, IMAGE_PIN_SOURCE, REQUIRE_DOCKER, env, if, name, run, uses (+7 more)

### Community 270 - "esm/package.json"
Cohesion: 0.15
Nodes (11): yocto-queue, ms, q, dependencies, ms@2.1.3, yocto-queue@1.1.1, ms, name (+3 more)

### Community 272 - "Getting started: setup and run"
Cohesion: 0.14
Nodes (14): 10. Local POC demo on Floci, 1. Prerequisites, 2. Install and configure, 3. Local AWS (Floci), images and the webhook Lambda, 4. Jira webhook, 5. Choose repositories (no registration), 6. Run the worker, 7. Create an issue (+6 more)

### Community 273 - "Multi-repository issues"
Cohesion: 0.14
Nodes (14): Choosing repositories: Summary keywords, Cross-repository contracts, Declaration format, Description annotations (optional), Failure codes, Failures, retries and idempotency, Jira reporting (parent issue), Lifecycle (+6 more)

### Community 274 - "acceptance/test_runner.py"
Cohesion: 0.19
Nodes (5): SubprocessRunner, test_a_timeout_is_exit_124(), test_apply_push_and_vendor_hosts_are_refused(), test_child_processes_see_no_vendor_credentials(), test_terraform_gate_initialises_each_root_without_a_backend_before_validate()

### Community 275 - "test_report_attachment_section.py"
Cohesion: 0.37
Nodes (7): _Attachments, _report(), _rig(), test_an_unreadable_manifest_does_not_block_the_report(), test_the_attachment_section_starts_on_its_own_line(), test_the_report_lists_skipped_attachments_and_screenshot_evidence(), test_without_attachments_the_report_has_no_attachment_lines()

### Community 276 - "Advanced: the default is fine"
Cohesion: 0.15
Nodes (13): Advanced: the default is fine, Agent loop semantics, Budgets and limits, Common (all processes), GitHub, Jira REST, Lambda webhook intake, Model provider and Deep Agent (+5 more)

### Community 277 - "Code graph (Graphify)"
Cohesion: 0.15
Nodes (12): Changing the Graphify version, CI validation (opt-in), Code graph (Graphify), Commands, Limits, Merge conflicts, Normal use, Required check (administrators) (+4 more)

### Community 278 - "safe_prose"
Cohesion: 0.26
Nodes (9): safe_prose(), test_a_dot_inside_a_name_is_not_a_sentence_end(), test_a_long_text_ends_after_its_last_whole_sentence(), test_a_secret_beyond_the_cut_still_withholds_the_whole_text(), test_a_text_that_fits_is_unchanged_apart_from_its_whitespace(), test_one_unbroken_token_is_cut_where_it_must_be(), test_other_sentence_ends_count(), test_the_limit_is_never_exceeded() (+1 more)

### Community 279 - "Ctx"
Cohesion: 0.19
Nodes (4): RecordingReporter, Ctx, _failing_release(), _refused_start()

### Community 280 - "FlakyQueue"
Cohesion: 0.15
Nodes (4): FlakyQueue, claim(), test_only_the_shutdown_cancel_path_bounds_its_refund(), claim()

### Community 281 - "test_usage_items.py"
Cohesion: 0.24
Nodes (8): _call(), _key(), _no_sleep(), stubbed(), test_a_corrupt_item_names_the_attribute_only(), test_items_round_trip_with_sql_column_limits_and_rounding(), test_keys_still_unprocessed_after_the_retries_fail(), test_unprocessed_keys_are_sent_again()

### Community 282 - "test_node_command_policy.py"
Cohesion: 0.31
Nodes (10): check(), test_a_script_command_cannot_use_the_network(), test_brackets_stay_refused_where_a_rule_has_no_use_for_them(), test_everything_else_is_refused(), test_framework_route_paths_are_allowed_for_the_syntax_check(), test_route_path_characters_do_not_open_the_policy(), test_the_allowed_node_commands(), test_the_kind_must_match_the_rule() (+2 more)

### Community 283 - "local/main.tf"
Cohesion: 0.27
Nodes (9): aws_dynamodb_table.local, aws_s3_bucket.artifacts, aws_sqs_queue.jobs, aws_sqs_queue.jobs_dlq, Terraform module: infra/terraform/local, local.dynamodb_tables, local.prefix, provider.aws (+1 more)

### Community 284 - "ts/package.json"
Cohesion: 0.20
Nodes (11): @types/node, typescript, devDependencies, @types/node@22.9.0, typescript@5.6.3, name, private, scripts (+3 more)

### Community 285 - "egress_proxy.py"
Cohesion: 0.30
Nodes (6): decide(), global_addresses(), handle(), log(), main(), pipe()

### Community 286 - "host_name_addresses"
Cohesion: 0.18
Nodes (5): host_name_addresses(), HostLookupError, test_a_host_name_that_does_not_exist_is_skipped(), test_an_unanswered_host_name_lookup_is_a_failure_not_an_empty_answer(), lookup()

### Community 287 - "tests/conftest.py"
Cohesion: 0.24
Nodes (6): _isolated_cwd(), _no_real_github_or_jira(), guarded(), guarded_async(), _refuse_vendors(), settings()

### Community 289 - "Docker debugging"
Cohesion: 0.18
Nodes (10): AWS CLI against Floci (read-only checks), Compose: status and logs, ctop (live resource use), dive (image layers), Docker debugging, Floci web console, lazydocker (terminal UI), Sandboxes and other worker containers: safe filters (+2 more)

### Community 290 - "AI Code Change Agent"
Cohesion: 0.18
Nodes (11): AI Code Change Agent, Documentation, End-to-end flow, Features, Not built yet, Opt-in and opt-out, Pending testing, Quick start (+3 more)

### Community 291 - "BeatScriptQueue"
Cohesion: 0.20
Nodes (5): BeatScriptQueue, test_a_successful_heartbeat_renews_the_lease_and_the_job_completes(), test_a_timeout_raised_by_the_heartbeat_call_itself_is_a_transient_failure(), test_a_transient_heartbeat_failure_is_retried_and_the_job_completes(), medium()

### Community 292 - "test_table_schema.py"
Cohesion: 0.29
Nodes (6): _index_keys(), projections(), schema(), test_both_tables_are_on_demand_standard_class(), test_indexes_are_sparse(), test_no_index_projects_all_attributes()

### Community 294 - "Node.js execution (JavaScript and TypeScript, npm only)"
Cohesion: 0.20
Nodes (10): Acceptance, Command selection (deterministic, nothing invented), Deferred and known limits, Dependencies: `npm ci --ignore-scripts`, never in the sandbox, Image (Node 24), Node.js execution (JavaScript and TypeScript, npm only), Scope, Security (+2 more)

### Community 295 - "GitHub setup (personal access token)"
Cohesion: 0.20
Nodes (10): Classic tokens, Create the token, Diagnosing GitHub permission errors, GitHub setup (personal access token), Give it to the worker, How the platform uses the token, Limitations, Live authorisation (how a repository becomes allowed) (+2 more)

### Community 296 - "images"
Cohesion: 0.20
Nodes (9): defaultDockerImage, images, architecture, creationDate, description, dockerImage, guestRuntime, imageId (+1 more)

### Community 298 - "cjs/package.json"
Cohesion: 0.22
Nodes (9): dependencies, ms@2.1.3, ms, main, name, private, scripts, lint (+1 more)

### Community 299 - "test_sandbox_docker.py"
Cohesion: 0.31
Nodes (6): _docker(), docker_ready(), leftovers(), start(), test_the_planning_sandbox_cannot_change_the_workspace(), test_the_sandbox_is_isolated_and_bounded()

### Community 301 - "test_an_unexpected_error_in_a_scan_fails_closed"
Cohesion: 0.20
Nodes (5): broken(), noop(), test_a_stalled_scan_is_a_breach(), test_an_unexpected_error_in_a_scan_fails_closed(), test_the_monitor_still_breaches_with_the_default_executor_saturated()

### Community 302 - "Architecture"
Cohesion: 0.22
Nodes (9): Architecture, Attempt states, Components, Components, Flow, Issue attachments, Multi-repository issues and research, State and persistence (+1 more)

### Community 303 - "Automated Jira-to-draft-PR pipeline"
Cohesion: 0.22
Nodes (9): Automated Jira-to-draft-PR pipeline, Automatic policy gates, Configuration (production-like), Flow, Jira reporting, LLM cost, Onboarding a repository (no registration, no redeploy), Several repositories in one issue (+1 more)

### Community 304 - "LLM API usage and cost tracking"
Cohesion: 0.22
Nodes (9): Bedrock (staging and production), Bedrock through Floci (local only): provider `bedrock-floci`, Limitations, LLM API usage and cost tracking, Pricing, Provider and model, Reports, Runaway-cost guards (any model) (+1 more)

### Community 305 - "Jira webhook setup"
Cohesion: 0.22
Nodes (9): Jira webhook setup, Local POC demo on Floci, Reporting (optional), Repository declaration in the Summary, Request contract, Responses and duplicate behaviour, Review revisions (`/revise`), Task option: Add tests (optional) (+1 more)

### Community 306 - "scripts/package.json"
Cohesion: 0.28
Nodes (8): bufferutil, esbuild, dependencies, bufferutil@4.0.8, esbuild@0.24.0, name, private, version

### Community 307 - "docker/__init__.py"
Cohesion: 0.28
Nodes (3): test_ordinary_paths_are_not_state_changing(), test_state_changing_paths_are_recognised_after_percent_decoding(), test_the_small_png_chunks_have_fixed_sizes_so_nothing_hides_in_them()

### Community 308 - "DeliveryPublishers"
Cohesion: 0.28
Nodes (3): DeliveryPublisher, DeliveryPublishers, publishers()

### Community 310 - "compilerOptions"
Cohesion: 0.22
Nodes (8): compilerOptions, module, noEmit, skipLibCheck, strict, target, types, include

### Community 311 - "test_each_job_runs_inside_its_own_job_context"
Cohesion: 0.22
Nodes (4): test_a_job_claimed_after_stop_is_given_back_with_its_attempt(), test_each_job_runs_inside_its_own_job_context(), handler(), test_heartbeat_failures_never_escape_into_the_completion_path()

### Community 312 - "7.7 Workspace limits, meta.json and the reaper"
Cohesion: 0.32
Nodes (5): 7.7 Workspace limits, meta.json and the reaper, _disk_bytes(), measure_tree(), scan(), _open_subdir()

### Community 313 - "Deploy ACCA"
Cohesion: 0.25
Nodes (8): 1. Test the whole stack locally on Floci, 2. What you need for AWS, 3. Apply, 4. Set the secrets, 5. Check, 6. Update and destroy, A real run on the local instance (optional; calls Jira, GitHub and a paid model), Deploy ACCA

### Community 314 - "Dynamic dependency provisioning"
Cohesion: 0.25
Nodes (8): Container lifecycle, Dynamic dependency provisioning, Failure codes, Flow, Packages that cannot be obtained, Supply chain, When it runs, Workspace cleanup is a different mechanism

### Community 315 - "How the project works (end to end)"
Cohesion: 0.25
Nodes (8): Components, How the project works (end to end), Local run from a fresh clone, Multi-repository issue, Optional: investigate a website the issue names, Safety in one place, Single-repository issue, Where to go next

### Community 316 - "Python execution and documentation research"
Cohesion: 0.25
Nodes (8): Allowed commands, Dependency preparation (ADR-010), Documentation research (harness side), Execution image, Pytest plugins and validation outcomes, Python execution and documentation research, Sandbox, TODO: other languages

### Community 319 - "_settings"
Cohesion: 0.32
Nodes (3): _settings(), test_worker_start_check_is_skipped_without_execution_settings(), test_worker_start_refuses_missing_image_with_actionable_message()

### Community 320 - "floci"
Cohesion: 0.33
Nodes (5): FLOCI_SERVICES_EC2_IMAGE_CATALOG_PATH, environment, volumes, services, floci

### Community 321 - "test_session_deny_args.py"
Cohesion: 0.47
Nodes (3): make(), test_a_hostile_value_stays_one_argument(), test_deny_additions_become_flag_value_pairs()

### Community 322 - "test_check_image_present_reads_the_result_protocol_label"
Cohesion: 0.40
Nodes (3): test_check_image_present_never_pulls(), fake_run(), test_check_image_present_reads_the_result_protocol_label()

### Community 323 - "ADR-012: LLM usage and cost ledger"
Cohesion: 0.40
Nodes (4): ADR-012: LLM usage and cost ledger, Consequences, Context, Decision

### Community 324 - "ADR-014: Floci as the local AWS emulator"
Cohesion: 0.40
Nodes (5): ADR-014: Floci as the local AWS emulator, Consequences, Context, Decision, Rejected alternatives

### Community 325 - "ADR-015: DynamoDB, SQS and S3 as the application's persistence"
Cohesion: 0.40
Nodes (5): ADR-015: DynamoDB, SQS and S3 as the application's persistence, Bedrock through Floci: canary (2026-11-27, owner-approved), Consequences, Context, Rejected alternatives

### Community 326 - "ADR-016: Native Lambda webhook ingress behind an API Gateway HTTP API"
Cohesion: 0.40
Nodes (5): ADR-016: Native Lambda webhook ingress behind an API Gateway HTTP API, Consequences, Context, Decision, Rejected alternatives

### Community 327 - "ADR-017: Jira Story attachments as multimodal agent input"
Cohesion: 0.40
Nodes (5): ADR-017: Jira Story attachments as multimodal agent input, Alternatives rejected, Consequences, Context, Decision

### Community 328 - "ADR-021: Owner-scoped credentials and Jira-field-authoritative repository selection"
Cohesion: 0.40
Nodes (5): ADR-021: Owner-scoped credentials and Jira-field-authoritative repository selection, Consequences, Context, Decision, GitHub App (future, out of scope)

### Community 329 - "ADR-023: The Jira Summary's keywords select repositories through a mapping table"
Cohesion: 0.40
Nodes (5): ADR-023: The Jira Summary's keywords select repositories through a mapping table, Consequences, Context, Decision, Relation to ADR-020

### Community 330 - "ADR-024: Platform-owned test result capture"
Cohesion: 0.40
Nodes (4): ADR-024: Platform-owned test result capture, Consequences, Context, Threat model and what stays open

### Community 333 - "ContainerLimits"
Cohesion: 0.50
Nodes (4): ContainerLimits, test_a_validation_command_growing_past_the_limit_is_killed_by_name(), run(), slow_fill()

### Community 335 - "test_a_failed_refresh_never_shrinks_the_known_host_addresses"
Cohesion: 0.40
Nodes (3): test_a_failed_refresh_never_shrinks_the_known_host_addresses(), test_host_addresses_are_looked_up_once_per_refresh_and_kept(), fake()

### Community 336 - "reference_sources.yaml"
Cohesion: 0.50
Nodes (3): allowed_hosts, secondary_hosts, version

### Community 337 - "Architecture documentation"
Cohesion: 0.50
Nodes (4): Architecture documentation, Diagrams, Last verified, Regenerating the diagrams

### Community 338 - "ADR-013-multi-repository-fan-out.md"
Cohesion: 0.50
Nodes (3): ADR-013: Multi-repository Stories by parent/child fan-out, Decision, Rejected alternatives

### Community 339 - "ADR-019: Live PAT repository resolution"
Cohesion: 0.50
Nodes (4): ADR-019: Live PAT repository resolution, Consequences, Context, Decision

### Community 340 - "ADR-022: Same-PR review revisions triggered by a Jira comment"
Cohesion: 0.50
Nodes (4): ADR-022: Same-PR review revisions triggered by a Jira comment, Consequences, Context, Decision

### Community 341 - "ADR-020: Repository registry removed"
Cohesion: 0.67
Nodes (3): ADR-020: Repository registry removed, Consequences, Context

## Knowledge Gaps
- **8 isolated node(s):** `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_DEFAULT_REGION`, `AWS_REGION`, `AWS_CONFIG_FILE` (+3 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 4225 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **84 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Settings` connect `composition.py` to `pytest`, `pathlib`, `test_settings_docs.py`, `lambda_handler`, `test_publisher_revision.py`, `test_portable_paths.py`, `test_run_issue.py`, `receive.py`, `test_image_identity.py`, `test_resolver_tls.py`, `unit/test_composition.py`, `test_coding_agent.py`, `dynamo.py`, `test_agent_tools.py`, `publish_rig`, `test_checkpointer_dynamo.py`, `test_usage_items.py`, `test_pipeline_floci.py`, `deploy_webhook_lambda_floci.py`, `tests/conftest.py`, `test_settings.py`, `GitHub setup (personal access token)`, `test_pipeline.py`, `GitHubTokenAuth`, `test_browser_release.py`, `test_browser_e2e_offline.py`, `test_errors.py`, `collector.py`, `test_release_enforcement.py`, `test_agent_integration.py`, `S3ArtifactStore`, `test_operations.py`, `test_token.py`, `_settings`, `AwsClients`, `operations.py`, `InMemoryWebhookRepository`, `GateStatus`, `config.py`, `test_model_fallback.py`, `test_aws_terraform.py`, `test_webhook_items.py`, `run_issue.py`, `pipeline.py`, `cli.py`, `lambda_handler.py`, `test_verify_cli.py`, `test_reference_hosts.py`, `run_local`, `test_checkpointer.py`, `stores.py`, `test_bedrock_proxy.py`, `test_lambda_handler.py`, `Rejection`, `AI Code Change Agent: Low-Level Design`, `test_node_image.py`, `argparse`, `DestinationPolicy`, `test_llm_provider.py`, `test_webhook_ingress_policy.py`, `test_private_policy.py`, `test_slice4_config.py`, `test_execution_adapters.py`?**
  _High betweenness centrality (0.019) - this node is a cross-community bridge._
- **Are the 196 inferred relationships involving `Settings` (e.g. with `2.3 Configuration loading` and `Configuration (environment contract)`) actually correct?**
  _`Settings` has 196 INFERRED edges - model-reasoned connections that need verification._
- **What connects `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_DEFAULT_REGION` to the rest of the system?**
  _8 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `pytest` be split into smaller, more focused modules?**
  _Cohesion score 0.02305387560339566 - nodes in this community are weakly interconnected._
- **Why does `DockerWorkspaceRuntime` connect `DockerWorkspaceRuntime` to `composition.py`, `collections_abc`, `CheckStatus`, `ListBaseline`, `test_workspace_reaper_dynamo.py`, `sandbox.py`, `FileChange`, `test_coding_agent.py`, `Decision`, `Table`, `BaselineError`, `test_sandbox_docker.py`, `DependencyFailureCode`, `LimitBreach`, `test_workspace_reaper.py`, `node_checks.py`, `test_node_checks_docker.py`, `LocalFilesystemArtifactStore`, `WorkspaceMonitor`, `test_task_options_workflow.py`, `test_linux_sandbox_acceptance.py`?**
  _High betweenness centrality (0.018) - this node is a cross-community bridge._
- **Are the 16 inferred relationships involving `Table` (e.g. with `DynamoChangeUnitOfWork` and `DynamoJiraReportStore`) actually correct?**
  _`Table` has 16 INFERRED edges - model-reasoned connections that need verification._
- **Should `composition.py` be split into smaller, more focused modules?**
  _Cohesion score 0.02125930941096818 - nodes in this community are weakly interconnected._