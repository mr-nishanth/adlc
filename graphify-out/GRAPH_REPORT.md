# Graph Report - ai-code-change-agent

## Corpus Check
- 775 files · ~711,205 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 25 file(s) not represented in the graph (top: (none) 14, .tftpl 3, .example 2)

## Summary
- 15895 nodes · 53911 edges · 428 communities (331 shown, 97 thin omitted)
- Extraction: 84% EXTRACTED · 16% INFERRED · 0% AMBIGUOUS · INFERRED: 8768 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- hashlib
- uuid
- orchestration/intake.py
- lambda_handler.py
- CodeChangeAttempt
- pathlib
- DependencyRequest
- test_multirepo.py
- test_coding_agent.py
- test_slice5_security_fixes.py
- typing
- composition.py
- test_run_issue.py
- FileChange
- test_workspace_limits.py
- agent.py
- runtime.py
- Coordinator
- DependencyPolicyError
- steps.py
- test_session.py
- DockerWorkspaceRuntime
- MemoryChanges
- run
- httpx
- json
- pytest
- CheckStatus
- ArtifactKind
- Decision
- test_pipeline_floci.py
- Table
- ReviseHandler
- BaselineError
- dataclasses
- test_dependency_inventory.py
- BrowserSession
- test_browser_e2e_local.py
- publish_rig
- test_login_adapter.py
- RepositoryProfile
- subprocess
- make_rig
- Rig
- test_dependency_preparer.py
- test_outcome_classification.py
- test_linux_sandbox_acceptance_script.py
- keys.py
- publisher.py
- CheckRecord
- GitHubTokenAuth
- inventory.py
- sandbox.py
- test_token.py
- test_baseline_reader.py
- JiraIssue
- run_launcher
- ChangeConflictError
- usage_store.py
- ProcessResult
- test_credentials.py
- ParentStatus
- ImplementationPlan
- node_checks.py
- browser/test_evidence.py
- test_pytest_env.py
- test_revision_slots.py
- DependencyFailureCode
- DynamoSqsJobQueue
- revision.py
- ArtifactService
- Outcome
- test_dead_jobs.py
- ArtifactMeta
- Settings
- browser/adapter.py
- datetime
- node.py
- ReferenceRefusedError
- DynamoUnitOfWork
- Job
- test_operations.py
- delivered
- ArtifactScope
- AttemptStatus
- test_tool_trace.py
- tools.py
- attachments.py
- test_source_coverage.py
- StoryContext
- test_browser_e2e_offline.py
- recorded_prs
- worker_app
- os
- test_lambda_package.py
- test_dependency_selection.py
- test_java_image.py
- TaskOption
- png
- PlaywrightDriver
- SubprocessRunner
- usage.py
- test_story_and_reporting.py
- test_maven_dependency_preparer.py
- ChangeStore
- mapper.py
- test_result_capture.py
- cli/mappings.py
- test_maven_project.py
- test_lambda_handler.py
- costs/report.py
- test_llm_provider.py
- test_execution_adapters.py
- test_node_image.py
- test_agent_integration.py
- test_jira_webhook_simulator.py
- workflow.py
- make_client
- source_coverage.py
- env_contract.py
- test_review_fixes.py
- test_queue_stubbed.py
- test_intake_resolution.py
- targets.py
- test_workflow_browser.py
- test_result_capture_fix_wave2.py
- test_reference_fetcher.py
- aws_lambda_function.webhook
- test_workspace_reaper.py
- test_command_policy.py
- FakeGitHub
- org.junit.jupiter.api.Test
- pipeline.py
- Worker
- test_workspace_reaper_dynamo.py
- test_portable_paths.py
- FakeDriver
- DurableJiraReporter
- fs.py
- PriceTable
- test_proxy_ready_gate.py
- operations.py
- re
- aws_local_test.py
- DestinationPolicy
- unit/test_composition.py
- Result
- graph.py
- test_proxy.py
- test_makefile.py
- browser_tools.py
- score.py
- test_stored_target.py
- test_reference_search.py
- require_execution_image
- safety.py
- ConfigurationError
- test_preflight.py
- ManifestError
- test_resolver_tls.py
- repair.py
- test_execution_release_candidate.py
- test_report_attachment_section.py
- CommentJira
- test_release_manifest.py
- test_java_image_docker.py
- test_change_store_dynamo.py
- test_execution_image.py
- test_engine_fix_wave.py
- json_response
- test_settings.py
- test_java_dependency_bundle_docker.py
- test_slice4_config.py
- browser_proxy.py
- test_browser_release.py
- ._call
- CheckKind
- test_costs.py
- test_blocked_validation.py
- test_graphify_hook.py
- test_checkpointer.py
- test_revision_dynamo.py
- test_model_fallback.py
- browser/runner.py
- test_checkpointer_dynamo.py
- headers
- test_delivery_evidence.py
- execution_references.py
- acca_pytest_launcher.py
- test_env_scripts.py
- graphify-validation.yml
- aws/outputs.tf
- destinations.py
- test_local_status.py
- test_dependency_bundle_docker.py
- to_rich_text
- test_paths_fs_policy.py
- test_delivery_eligibility.py
- AI Code Change Agent: Low-Level Design
- environment
- test_artifact_service.py
- test_docker_workspace.py
- browser-image-release.yml
- execution-image-release.yml
- node-image-release.yml
- HttpReferenceFetcher
- GateStatus
- WorkflowRunner
- test_repair_cycles.py
- RejectionCode
- frame
- test_jira_architecture.py
- test_workspace_limits_docker.py
- test_webhook_items.py
- test_resolver_tls_docker.py
- test_aws_terraform.py
- JobQueue
- test_node_profile.py
- ReportState
- workspaces/errors.py
- InMemoryWebhookRepository
- test_teardown_shield.py
- test_pipeline.py
- _env.sh
- s3.py
- test_verify_cli.py
- test_result_capture_runtime.py
- FlakyQueue
- aws_instance.worker
- queue.py
- .run_once
- Multi-repository issues
- aws/variables.tf
- issues.py
- Any
- MemoryReportStore
- main
- test_login_runner.py
- test_architecture.py
- DynamoDB data model, job model and checkpointer
- Local end-to-end run: one real Jira issue, one command
- require_browser_image
- doctor.py
- test_bedrock_proxy.py
- MemoryChangeStore
- test_jira_attachments.py
- test_execution_references.py
- JobRetryableError
- browser_app.py
- acceptance/report.py
- test_webhook_ingress_policy.py
- test_browser_image_release_workflow.py
- test_execution_image_release_workflow.py
- check_execution_image.py
- test_composition_floci.py
- test_issue_targets.py
- test_private_policy.py
- Advanced: the default is fine
- with
- with
- with
- floci
- test_checkpoint_expiry.py
- parse_task_options
- test_settings_docs.py
- ADR-010: Dynamic dependency provisioning by trusted infrastructure
- Operations runbook: local commands and troubleshooting
- S2138: dynamic browser access (architecture)
- linux-sandbox-acceptance.yml
- test_maven_dependency_toolchain.py
- capacity.py
- AI Code Change Agent: High-Level Design
- build_cost_reporter
- steps
- esm/package.json
- branch.py
- test_crash_recovery.py
- ._generate
- Getting started: setup and run
- test_default_on.py
- ScriptedSteps
- test_a_dead_hook_gets_the_code_and_a_failing_one_is_listed_again
- test_workflow.py
- Code graph (Graphify)
- redact_sensitive
- local/main.tf
- ts/package.json
- egress_proxy.py
- build_attachment_collector
- host_name_addresses
- tests/conftest.py
- test_e2e_support.py
- test_table_schema.py
- _approver
- Docker debugging
- AI Code Change Agent
- Duplex
- _ProcessDuplex
- acceptance/test_runner.py
- test_the_session_cost_summary_runs_before_the_worker_executor_shuts_down
- test_workspace_limit_failure.py
- Automated Jira-to-draft-PR pipeline
- Node.js execution (JavaScript and TypeScript, npm only)
- GitHub setup (personal access token)
- images
- .run
- cjs/package.json
- test_opaque_entries.py
- Architecture
- Python execution and documentation research
- Jira webhook setup
- scripts/package.json
- docker/__init__.py
- compilerOptions
- Deploy ACCA
- Dynamic dependency provisioning
- How the project works (end to end)
- langgraph/runner.py
- JavaContainerToolchain
- NodeContainerToolchain
- _Port
- test_both_phases_receive_the_validated_attachments_downloaded_once
- AWS deployment readiness
- ADR-015: DynamoDB, SQS and S3 as the application's persistence
- floci
- CallerIdentityError
- .handle
- test_session_deny_args.py
- test_check_image_present_reads_the_result_protocol_label
- _FakeApi
- ADR-012: LLM usage and cost ledger
- ADR-014: Floci as the local AWS emulator
- ADR-016: Native Lambda webhook ingress behind an API Gateway HTTP API
- ADR-017: Jira Story attachments as multimodal agent input
- ADR-021: Owner-scoped credentials and Jira-field-authoritative repository selection
- ADR-023: The Jira Summary's keywords select repositories through a mapping table
- ADR-024: Platform-owned test result capture
- reference_sources.yaml
- Architecture documentation
- ADR-013-multi-repository-fan-out.md
- ADR-018: Host-bound browser credentials, a single login POST, screenshots the model can see, browser evidence
- ADR-019: Live PAT repository resolution
- ADR-022: Same-PR review revisions triggered by a Jira comment
- ADR-020: Repository registry removed
- provider_override.tf
- aws/.terraform.lock.hcl
- acca-prepare.sh
- webhook-ingress/.terraform.lock.hcl
- Calculator
- AccaProbeTest.java
- local/.terraform.lock.hcl
- load-secret.sh
- acca.fixture:module-a
- install-uv-macos.sh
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
1. `Settings` - 271 edges
2. `Table` - 257 edges
3. `FileChange` - 231 edges
4. `DependencyPolicyError` - 228 edges
5. `CheckStatus` - 201 edges
6. `ArtifactScope` - 183 edges
7. `Decision` - 155 edges
8. `CodeChangeAttempt` - 154 edges
9. `ChangeOp` - 153 edges
10. `CodeChangeSteps` - 152 edges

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

## Communities (428 total, 97 thin omitted)

### Community 0 - "hashlib"
Cohesion: 0.02
Nodes (101): 7.4.5 Platform test result capture, Decision, storable_text(), CommandBlockedError, ApprovedCommand, authorise_command(), CommandKind, ChecksRun (+93 more)

### Community 1 - "uuid"
Cohesion: 0.03
Nodes (72): AttemptListing, CodeChangeService, retry_concurrent(), wrapper(), retry_delay(), RetryingService, actor_allowed(), _approval_payload() (+64 more)

### Community 2 - "orchestration/intake.py"
Cohesion: 0.02
Nodes (77): 3.4 Repository resolution (live, PAT-authorised; no model), Decision, resolve_declared(), ProviderRepositoryState, RepositoryAccess, RepositoryAccessError, named_reference(), plan_dependencies() (+69 more)

### Community 3 - "lambda_handler.py"
Cohesion: 0.03
Nodes (88): 2.1 Webhook Lambda (`ingress`), 3.1 Webhook verification (Lambda), 3.2 Dedupe and enqueue (one transaction), 3. Jira intake, adf_text(), _Comment, comment_content_sha256(), comment_event() (+80 more)

### Community 4 - "CodeChangeAttempt"
Cohesion: 0.03
Nodes (35): 6.2 Steps (`orchestration/steps.py`), monitor(), MultiRepoBrief, load_verified(), store_model(), DeliveryManifest, opaque_conflict(), BaselineEntry (+27 more)

### Community 5 - "pathlib"
Cohesion: 0.03
Nodes (61): _code(), delete(), deploy(), DeployError, Deployment, _ensure_api(), _ensure_function(), _ensure_role() (+53 more)

### Community 6 - "DependencyRequest"
Cohesion: 0.03
Nodes (29): Implemented form, decode_inputs(), encode_inputs(), MavenPreparer, project_digest(), DependencyBundle, LockedPackage, MavenProjectFiles (+21 more)

### Community 7 - "test_multirepo.py"
Cohesion: 0.05
Nodes (97): ChildStatus, ReportState, CommentResult, ChildHandler, declare(), artifact_service(), AttemptChanges, begin() (+89 more)

### Community 8 - "test_coding_agent.py"
Cohesion: 0.05
Nodes (74): main(), AgentRunError, CodingAgent, _log_attachments_sent(), CodingAgentConfig, StoryAttachment, _transient(), transient_cause() (+66 more)

### Community 9 - "test_slice5_security_fixes.py"
Cohesion: 0.03
Nodes (67): 14. Slice 2: the browser runtime (implemented and verified on real Docker), secret_variants(), driver(), _PlaywrightError, Route, test_a_page_cannot_flood_the_model_with_a_giant_title_or_url(), test_a_popup_is_closed_but_the_main_page_is_not(), test_console_and_page_errors_are_bounded_and_cleared_by_reading() (+59 more)

### Community 10 - "typing"
Cohesion: 0.04
Nodes (55): _approval(), _attempt(), DynamoChangeUnitOfWork, _encode_target(), _listing(), _opt_int(), _opt_str(), _opt_uuid() (+47 more)

### Community 11 - "composition.py"
Cohesion: 0.03
Nodes (49): Execution adapters (2026-12-09), Node.js adapter (2026-12-12), DependencyPreparer, PythonDependencyToolchain, DependencyToolchain, build_dependency_preparer(), build_node_dependency_toolchain(), build_workspace_runtime() (+41 more)

### Community 12 - "test_run_issue.py"
Cohesion: 0.04
Nodes (73): attachment_preview(), check_environment(), issue_status(), main(), preflight(), test_acceptance_can_build_no_publisher_and_no_reporter(), test_run_issue_preflight_prints_the_live_fix_without_registering(), _adf() (+65 more)

### Community 13 - "FileChange"
Cohesion: 0.05
Nodes (90): Platform test result capture (ADR-024), ChangeOp, FileChange, ChangesetDocument, _docker(), docker_ready(), _left(), new_test_file() (+82 more)

### Community 14 - "test_workspace_limits.py"
Cohesion: 0.03
Nodes (56): WorkspaceDiskSpaceLowError, WorkspaceFileCountError, WorkspaceLimitError, evaluate(), _in_monitor_thread(), body(), settle(), _key() (+48 more)

### Community 15 - "agent.py"
Cohesion: 0.03
Nodes (48): _is_bad_request(), _is_request_too_large(), _part_size(), request_bytes(), request_size(), task_message(), _without(), StoryAttachmentNote (+40 more)

### Community 16 - "runtime.py"
Cohesion: 0.04
Nodes (50): 7.1 Image, 7.2 Agent sandbox (one per phase), 7.6 Cleanup, 7.8 Execution adapters, 7. Docker execution, ChangeLimits, CleanupResult, ResultCapture (+42 more)

### Community 17 - "Coordinator"
Cohesion: 0.03
Nodes (20): 8.5 Dead jobs: every DEAD path runs the job kind's hook, _blocked_report(), Coordinator, parent_report_id(), ReportRetryableError, Child, ContractDoc, MultiRepoStore (+12 more)

### Community 18 - "DependencyPolicyError"
Cohesion: 0.04
Nodes (67): _agreeing(), _apply_constraints(), CategorizedDependencies, _check_lock_source(), _discover(), _evaluate_marker(), _has_runtime_requirements(), _is_manifest_pyproject() (+59 more)

### Community 19 - "steps.py"
Cohesion: 0.03
Nodes (63): 7.4.4 Jira wording, commit_message(), build_pull_request(), _option_labels(), pull_request_title(), _result(), safe(), safe_path() (+55 more)

### Community 20 - "test_session.py"
Cohesion: 0.04
Nodes (76): BrowserLimits, BrowserSessionError, _docker(), reap_orphans(), dead(), _remove(), test_a_network_listing_failure_fails_the_session_closed(), test_deeply_nested_runner_output_is_an_invalid_response_not_a_crash() (+68 more)

### Community 21 - "DockerWorkspaceRuntime"
Cohesion: 0.04
Nodes (26): Workspace cleanup is a different mechanism, current_claim(), WorkspaceRuntimeError, BaselineSource, Clock, decide(), Evidence, OwnershipReader (+18 more)

### Community 22 - "MemoryChanges"
Cohesion: 0.05
Nodes (56): JobFailedError, IntakeHandler, MemoryChanges, annotations(), live_resolver(), mappings_of(), RepositoryJira, selected() (+48 more)

### Community 23 - "run"
Cohesion: 0.05
Nodes (83): FakePort, good_capture(), make(), make_open(), run(), test_a_click_that_leaves_the_story_site_blocks_reading_until_reopened(), test_a_failed_login_is_reported_and_attempts_are_limited(), test_a_failed_navigation_leaves_the_page_untrusted() (+75 more)

### Community 24 - "httpx"
Cohesion: 0.04
Nodes (63): _Budget, classify(), gate_key(), GitHubRateLimitedError, GitHubRequestBudgetError, http_date_epoch(), _int_header(), RateLimit (+55 more)

### Community 25 - "json"
Cohesion: 0.03
Nodes (52): e2e_ready(), _empty_bucket(), pytest_collection_modifyitems(), resources(), skip_reason(), pytest_collection_modifyitems(), acli(), cli() (+44 more)

### Community 26 - "pytest"
Cohesion: 0.04
Nodes (68): discover_repository_dependencies(), attested_files(), _https_fetch(), _is_tls_failure(), MetadataVerifier, trust_context(), discover_dependencies_from_files(), fetcher() (+60 more)

### Community 27 - "CheckStatus"
Cohesion: 0.09
Nodes (83): CheckStatus, FakeRunner, _answer(), test_a_base_run_without_a_verdict_is_blocked_never_passed_or_failed(), test_a_base_tree_that_cannot_be_restored_is_blocked(), broken(), test_a_green_script_never_runs_on_the_base(), test_a_reset_that_leaves_the_tree_different_from_the_base_is_blocked_not_run() (+75 more)

### Community 28 - "ArtifactKind"
Cohesion: 0.05
Nodes (36): ArtifactError, ArtifactIntegrityError, ArtifactNotFoundError, ArtifactRedactionError, ArtifactStorageError, ArtifactTooLargeError, ArtifactKind, decode_meta() (+28 more)

### Community 29 - "Decision"
Cohesion: 0.07
Nodes (77): Decision, class_source_path(), ClassCounts, _count(), fresh_reports(), _invalid(), _read_suite(), summarise() (+69 more)

### Community 30 - "test_pipeline_floci.py"
Cohesion: 0.05
Nodes (54): build_change_service(), docker(), Resources, KillOnFirstCall, main(), all_s3_objects(), assert_token_never_stored(), change_items() (+46 more)

### Community 31 - "Table"
Cohesion: 0.06
Nodes (64): _system_random(), Table, test_reports_and_the_dlq_are_observable_from_the_cli(), count_calls(), item(), test_100_items_commit_and_the_101st_is_refused_before_any_call(), test_a_token_replay_applies_once(), test_cancellation_at_index_2_of_3_writes_nothing() (+56 more)

### Community 32 - "ReviseHandler"
Cohesion: 0.05
Nodes (17): 6.2.1 Review revision job (`code_change.revise`, ADR-022), JiraComment, CommentReader, PullRequestReader, RevisionConflictError, RevisionStore, can_transition(), newest_delivered() (+9 more)

### Community 33 - "BaselineError"
Cohesion: 0.06
Nodes (32): 7.3 Workspace baseline (no git clone), BaselineReaders, opaque_reason(), OpaqueEntry, ProviderRepository, RepositoryBaselineReader, VerifiedBaseline, BaselineError (+24 more)

### Community 34 - "dataclasses"
Cohesion: 0.05
Nodes (62): ContainerLimits, _docker(), docker_ready(), baseline(), created(), ListBaseline, make_runtime(), spec() (+54 more)

### Community 35 - "test_dependency_inventory.py"
Cohesion: 0.06
Nodes (75): canonical_json(), compact_inventory(), failed_inventory(), InventoryNotice, LockfileRecord, ManifestRecord, RepositoryInventory, scan_repository() (+67 more)

### Community 36 - "BrowserSession"
Cohesion: 0.07
Nodes (57): BrowserCommandError, BrowserSession, _finish(), _labels(), _ro_mount(), bodies(), login(), _requirements() (+49 more)

### Community 37 - "test_browser_e2e_local.py"
Cohesion: 0.07
Nodes (50): tools(), evidence_context(), framed(), non_get(), _nothing_left_behind(), _requirements(), rig_with(), run_agent() (+42 more)

### Community 38 - "publish_rig"
Cohesion: 0.06
Nodes (70): Fault, publish_rig(), name(), settings(), someone_elses_branch(), test_a_bad_format_stops_the_start_with_the_reason(), test_a_branch_of_any_format_is_delivered_retried_and_revised(), test_a_branch_taken_between_the_read_and_the_create_is_left_alone() (+62 more)

### Community 39 - "test_login_adapter.py"
Cohesion: 0.07
Nodes (68): BrowserEvidenceContext, BrowserProvider, BrowserToolError, b64(), BrokenArtifacts, corrupted(), FakeSession, new_scope() (+60 more)

### Community 40 - "RepositoryProfile"
Cohesion: 0.04
Nodes (50): CommandSpec, Indexing, Limits, RepositoryProfile, _Strict, builtin_profile_document(), java_profile(), java_profile_document() (+42 more)

### Community 41 - "subprocess"
Cohesion: 0.05
Nodes (54): docker(), main(), default_run(), docker_ready(), gh_check(), _run(), worker_running(), _docker() (+46 more)

### Community 42 - "make_rig"
Cohesion: 0.06
Nodes (56): DeliveryOutcome, python_profile(), FakeReporter, make_rig(), _container(), durable(), FakePreparer, jira_reports() (+48 more)

### Community 43 - "Rig"
Cohesion: 0.06
Nodes (49): recovery_for(), RetryQueue, worker_for(), Rig, automatic_rig(), failing_validation(), FailingReporter, status() (+41 more)

### Community 44 - "test_dependency_preparer.py"
Cohesion: 0.07
Nodes (56): WheelVerification, PublishedVerifier, StaticEgress, test_every_dependency_container_shares_the_limits_including_the_ca_reader(), test_resolver_and_installer_carry_cpu_nofile_and_fsize_limits(), test_the_dependency_containers_run_by_the_image_id_they_were_keyed_under(), test_the_installer_may_write_files_larger_than_the_wheel_download_cap(), value_after() (+48 more)

### Community 45 - "test_outcome_classification.py"
Cohesion: 0.06
Nodes (73): _artifacts(), classify_captured(), classify_run(), _input(), _pytest_result(), rec(), _records(), _result() (+65 more)

### Community 46 - "test_linux_sandbox_acceptance_script.py"
Cohesion: 0.06
Nodes (57): _docker(), engine_facts(), fingerprint(), genuineness_reasons(), image_identity(), main(), _options(), Profile (+49 more)

### Community 47 - "keys.py"
Cohesion: 0.07
Nodes (55): 4.3 Entities and key patterns, approval_delete_statements(), delete_item_permitted(), encode_timestamp(), encode_uuid(), DynamoJiraReportStore, _Refused, active_attempt_guard() (+47 more)

### Community 48 - "publisher.py"
Cohesion: 0.07
Nodes (28): DeliveryError, DeliveryReceipt, DeliveryRequest, DeliveryStep, PullRequestState, tree_hash(), blob_sha(), commit_sha() (+20 more)

### Community 49 - "CheckRecord"
Cohesion: 0.05
Nodes (49): 7.4.2 Outcomes and aggregation, 7.4.3 Repair eligibility and routing, 7.4.6 Source coverage, 7.4.7 Tests are opt-in, 7.4 Validation, 2. Failure: `validation_failed` with `plan_scope: outside the approved plan: <test file>`, _as_list(), _requirements() (+41 more)

### Community 50 - "GitHubTokenAuth"
Cohesion: 0.04
Nodes (29): 8. GitHub integration, build_baseline_provider(), build_delivery_publishers(), build_github_auth(), build_live_repository_resolver(), GitHubTokenAuth, GitHubRequestPolicy, job_grants() (+21 more)

### Community 51 - "inventory.py"
Cohesion: 0.06
Nodes (20): ExcludedPath, _Facts, InventoryReader, _join(), load_ini(), _load_json(), _load_toml(), _manifest_root() (+12 more)

### Community 52 - "sandbox.py"
Cohesion: 0.05
Nodes (25): 7.8.1 Sandbox acceptance and execution image identity, build_sandbox_manager(), workspace_root_label(), DockerSandbox, _run_capped(), sandbox_run_argv(), SandboxLimits, SandboxManager (+17 more)

### Community 53 - "test_token.py"
Cohesion: 0.05
Nodes (31): _document(), _load_settings(), run_github(), _text(), _verify(), SubprocessSpawner, GitHubAuthError, rate_limited() (+23 more)

### Community 54 - "test_baseline_reader.py"
Cohesion: 0.08
Nodes (60): blob_bytes(), commit(), git(), reader_rig(), ReaderRig, add_member(), run(), copy_all() (+52 more)

### Community 55 - "JiraIssue"
Cohesion: 0.05
Nodes (33): JiraAttachment, JiraCommentList, JiraCustomField, JiraIssue, JiraProject, JiraRichText, JiraUser, _Model (+25 more)

### Community 56 - "run_launcher"
Cohesion: 0.08
Nodes (57): LauncherRun, run_launcher(), frame_of(), test_a_collect_only_configuration_executes_nothing(), test_a_fabricated_summary_after_the_session_is_ignored(), test_a_hookwrapper_rewriting_reports_is_a_known_forgery(), test_a_large_output_cannot_push_the_frame_away(), test_a_test_error_is_recorded_as_error() (+49 more)

### Community 57 - "ChangeConflictError"
Cohesion: 0.06
Nodes (33): 5.1 Unit of work, ChangeConflictError, ConcurrentModificationError, _attempt_refused(), failure(), DynamoChangeStore, _set_optional(), lost() (+25 more)

### Community 58 - "usage_store.py"
Cohesion: 0.06
Nodes (38): AttemptPointers, decode_decimal(), encode_decimal(), _AlreadyRecorded, _AttemptInfo, _bool(), _cost_text(), DynamoUsageStore (+30 more)

### Community 59 - "ProcessResult"
Cohesion: 0.06
Nodes (52): ProcessResult, captured(), answer(), honest_response(), _launcher(), launcher_module(), payload(), runs_tests() (+44 more)

### Community 60 - "test_credentials.py"
Cohesion: 0.10
Nodes (59): load_credentials(), code_of(), doc(), entry(), load_doc(), test_a_directory_instead_of_a_file_is_refused(), test_a_duplicate_host_inside_one_entry_is_refused(), test_a_fifo_is_not_a_regular_file() (+51 more)

### Community 61 - "ParentStatus"
Cohesion: 0.08
Nodes (35): 11.1 Request lifecycle, 11.2 Job lifecycle (`JobStatus`), 11.3 Attempt lifecycle (`AttemptStatus`), 11.4 Durable Jira report lifecycle (`ReportState`), 11.5 Multi-repository parent and child, 11. State machines, ParentStatus, _child_values() (+27 more)

### Community 62 - "ImplementationPlan"
Cohesion: 0.05
Nodes (31): 4.7 Checkpoints and S3 offload, 6.4 The Deep Agent, 9.4 Configuration (approved), Compatibility test, AgentRunUsage, ImplementationPlan, ImplementationReport, PlannedChange (+23 more)

### Community 63 - "node_checks.py"
Cohesion: 0.06
Nodes (33): CommandResult, CommandStatus, install_script_names(), ChecksBlocked, ChecksContext, BaselineBlock, blocked_by_baseline(), failed_before_change() (+25 more)

### Community 64 - "browser/test_evidence.py"
Cohesion: 0.07
Nodes (51): _check_pixel_stream(), _check_png(), _chunk_length_ok(), EvidenceStoreError, _one_line(), safe_page_url(), safe_title(), ScreenshotInvalidError (+43 more)

### Community 65 - "test_pytest_env.py"
Cohesion: 0.06
Nodes (40): 7.4.1 Pytest plugins, dependency_args(), _bundled_plugins(), _pytest11(), pytest_env(), _release(), _repository_mentions(), container_env() (+32 more)

### Community 66 - "test_revision_slots.py"
Cohesion: 0.06
Nodes (45): Ctx, before_start(), start(), _crash_naming_the_attempt(), _failing_release(), _overlapped(), _refused_start(), start_attempt() (+37 more)

### Community 67 - "DependencyFailureCode"
Cohesion: 0.08
Nodes (52): _bound(), _check_engines(), detect_node_project(), has_check_script(), _json_object(), _lower(), _names(), _next() (+44 more)

### Community 68 - "DynamoSqsJobQueue"
Cohesion: 0.08
Nodes (16): _code(), _Duplicate, DynamoSqsJobQueue, _ids(), _job_id(), job_id_of_message(), _owned_by(), _seconds_until() (+8 more)

### Community 69 - "revision.py"
Cohesion: 0.06
Nodes (23): Flow, run(), JiraAuthenticationError, JiraIntegrationError, JiraInvalidIssueReferenceError, JiraIssueNotFoundError, JiraPermissionError, JiraRateLimitError (+15 more)

### Community 70 - "ArtifactService"
Cohesion: 0.08
Nodes (39): ArtifactService, AttachmentCollector, JiraAttachmentReader, artifacts(), aws(), _blob_key(), _blobs(), bucket() (+31 more)

### Community 71 - "Outcome"
Cohesion: 0.09
Nodes (45): Outcome, PersistenceError, ProcessingStatus, DynamoWebhookRepository, Calls, calls(), item_size(), _size() (+37 more)

### Community 72 - "test_dead_jobs.py"
Cohesion: 0.07
Nodes (32): 5.6 Job kinds, parent_report_dead(), AttemptRecovery, _uuid(), attempt_in(), dead(), durable_intake(), FakeChild (+24 more)

### Community 73 - "ArtifactMeta"
Cohesion: 0.07
Nodes (10): ArtifactMeta, ArtifactStore, ScopedArtifacts, _prefix(), S3Backdoor, TestS3StoreContract, ArtifactBackdoor, ArtifactStoreContract (+2 more)

### Community 74 - "Settings"
Cohesion: 0.05
Nodes (12): 2.2 Worker (`worker_app`, `composition.py:517-664`), 2.3 Configuration loading, 2. Composition, open_change_service(), _create_checkout_storage_parent(), _local_endpoint(), repository_root(), resolve_path_setting() (+4 more)

### Community 75 - "browser/adapter.py"
Cohesion: 0.06
Nodes (19): 17. Slice 4: credentials, screenshots the model can see, browser evidence (implemented), Credential, CredentialError, CredentialStore, _host(), _parse(), _ports(), _text() (+11 more)

### Community 76 - "datetime"
Cohesion: 0.06
Nodes (32): DeliveryPublisher, DeliveryPublishers, commit_identity(), CommitIdentity, publishers(), later_policy(), _no_sleep(), client() (+24 more)

### Community 77 - "node.py"
Cohesion: 0.07
Nodes (31): decode_inputs(), encode_inputs(), _names(), NodeDependencyToolchain, NodePreparer, NodeProjectFiles, NodeLock, _ok() (+23 more)

### Community 78 - "ReferenceRefusedError"
Cohesion: 0.07
Nodes (40): ReferenceRefusedError, host_allowed(), _hosts(), load_reference_sources(), normalize_host(), ReferenceSources, url_refusal(), _fetchable() (+32 more)

### Community 79 - "DynamoUnitOfWork"
Cohesion: 0.06
Nodes (18): 4.1 Tables, 4.2 Index usage, 4.4 Conditional writes, `row_version` and transactions, 4.5 Idempotency guards, 4.6 Transactional outbox, 4.8 TTL and retention, 4. Persistence, expression_args() (+10 more)

### Community 80 - "Job"
Cohesion: 0.08
Nodes (39): Job, _dead(), job(), MemoryQueue, _ok(), _retry(), _RetryAfter, _slow() (+31 more)

### Community 81 - "test_operations.py"
Cohesion: 0.07
Nodes (30): FakeChanges, FakeQueue, FakeStores, local(), run(), _Sts, test_a_decision_wakes_the_workflow_through_the_dynamodb_job_queue(), test_a_reason_that_is_empty_multi_line_or_too_long_is_refused() (+22 more)

### Community 82 - "delivered"
Cohesion: 0.08
Nodes (43): FakePullRequests, RecordingReporter, delivered(), paused_at_final(), test_a_blocked_revision_leaves_the_pull_request_untouched_and_spends_no_repair(), test_a_closed_or_merged_pull_request_is_refused(), test_a_comment_whose_author_differs_from_the_signed_event_is_refused(), test_a_crash_after_the_attempt_started_resumes_it_and_never_starts_another() (+35 more)

### Community 83 - "ArtifactScope"
Cohesion: 0.11
Nodes (35): ArtifactScope, png_of_size(), FailingArtifacts, artifacts(), att(), collector(), issue(), limits() (+27 more)

### Community 84 - "AttemptStatus"
Cohesion: 0.11
Nodes (41): AttemptStatus, _patch_baseline_files(), _node_rig(), _plan(), _sandbox_commands(), test_a_check_already_red_before_the_change_ends_blocked_without_a_repair(), test_a_check_green_before_the_change_is_failed_and_repaired(), test_a_lockfile_over_one_mib_blocks_with_a_clear_code_not_a_missing_lockfile() (+33 more)

### Community 85 - "test_tool_trace.py"
Cohesion: 0.05
Nodes (27): 6.1 LangGraph workflow graph, 6.5 Model providers, 6.7 Tracing, 6. Agent orchestration, Known live-provider limits (not verified live), Multimodal Jira attachments (design), Not in scope, Provider representation (+19 more)

### Community 86 - "tools.py"
Cohesion: 0.05
Nodes (36): Architecture (fixed), Browser targets, Code graph, Engineering, Security invariants, Amendments (2026-11-25, owner-approved), Multi-repository, research and cost guards (2026-11-26), ADR-011: Harness-side reference fetching for the coding agent (+28 more)

### Community 87 - "attachments.py"
Cohesion: 0.07
Nodes (31): media_tokens(), _note(), Budget, Candidate, check_content(), check_metadata(), context_budget_reason(), _dictionary_top_level() (+23 more)

### Community 88 - "test_source_coverage.py"
Cohesion: 0.12
Nodes (42): coverage(), delete(), mod(), new(), passing(), run(), plan(), test_a_changed_module_imported_by_a_passing_test_passes() (+34 more)

### Community 89 - "StoryContext"
Cohesion: 0.08
Nodes (41): Do the role and description reach the agent?, StoryContext, _attachments_text(), _browser_block(), implementation_system(), implementation_task(), _multi_repo_block(), planning_system() (+33 more)

### Community 90 - "test_browser_e2e_offline.py"
Cohesion: 0.09
Nodes (34): anthropic_over_fake_http(), image_sha(), passwords(), scope_of(), status(), store(), test_a_cancellation_mid_phase_closes_the_session(), test_a_model_failure_mid_phase_closes_the_session_and_fails_the_attempt() (+26 more)

### Community 91 - "recorded_prs"
Cohesion: 0.06
Nodes (36): draft_pr_lines(), final_lines(), Plan, recorded_prs(), RecordedPr, run(), Snapshot, snapshot() (+28 more)

### Community 92 - "worker_app"
Cohesion: 0.07
Nodes (25): 15. Known code findings, 8.2 Flows, AWS services (DynamoDB, SQS, S3), build_artifact_service(), build_github_policy(), build_job_queue(), build_usage_store(), require_tables() (+17 more)

### Community 93 - "os"
Cohesion: 0.08
Nodes (21): _is_regular_file(), LocalFilesystemArtifactStore, _private_dir(), _read_file(), _write_new(), artifacts(), artifacts(), backdoor() (+13 more)

### Community 94 - "test_lambda_package.py"
Cohesion: 0.08
Nodes (36): application_files(), archive_contents(), build_package(), check_no_secret_names(), collect_site_files(), _install_dependencies(), main(), module_closure() (+28 more)

### Community 95 - "test_dependency_selection.py"
Cohesion: 0.09
Nodes (44): inventory_summary(), safe_policy_detail(), discover(), _names(), _refused(), test_a_conflict_between_requirements_and_pyproject_groups_surfaces(), test_a_dependency_bearing_or_unparseable_setup_cfg_alone_blocks(), test_a_dev_only_requirements_file_keeps_the_pyproject_selection() (+36 more)

### Community 96 - "test_java_image.py"
Cohesion: 0.08
Nodes (39): _image(), _dockerfile(), _inspect(), _manifests(), Probe, _prod(), _s(), _start() (+31 more)

### Community 97 - "TaskOption"
Cohesion: 0.06
Nodes (33): Architecture decisions (owner-approved 2026-11-25), Execution sandbox acceptance (2026-12-09), Local AWS emulator (2026-11-27), Persistence on DynamoDB, SQS and S3 (2026-11-27), Platform test result capture (2026-12-05), Review feedback (2026-12-04), SDK finding recorded during implementation, Simplified repository resolution (2026-12-02) (+25 more)

### Community 98 - "png"
Cohesion: 0.09
Nodes (44): Failure policy, Reason codes (prompt and Jira report show the code as is), Rejection, encrypted_pdf(), gif(), jpeg(), png(), _cand() (+36 more)

### Community 99 - "PlaywrightDriver"
Cohesion: 0.07
Nodes (9): redact(), _changes_state(), _cookie_domain_matches(), _host_of(), _origin_of(), _origin_path(), PlaywrightDriver, _port_of() (+1 more)

### Community 100 - "SubprocessRunner"
Cohesion: 0.11
Nodes (37): SubprocessRunner, _docker_run(), inspect(), mounts(), networks(), _node_sandbox(), _requirements(), test_a_browser_failure_leaves_nothing_of_either_runtime_behind() (+29 more)

### Community 101 - "usage.py"
Cohesion: 0.07
Nodes (21): 6.6 Cost ledger and budget, Capture, Persistence and idempotency, Runaway-cost guards (any model), BudgetExceededError, BudgetGuard, extract_usage(), _int() (+13 more)

### Community 102 - "test_story_and_reporting.py"
Cohesion: 0.07
Nodes (24): 9. Durable Jira reporting, build_jira_reporter(), _adf(), _adf_text(), _classify(), CommentStatus, JiraOutcomeReporter, ReportOutcome (+16 more)

### Community 103 - "test_maven_dependency_preparer.py"
Cohesion: 0.10
Nodes (37): project_request(), project_request(), classify_maven_failure(), maven_settings_xml(), mounts(), FakeDocker, preparer(), test_a_cached_bundle_is_reused() (+29 more)

### Community 104 - "ChangeStore"
Cohesion: 0.06
Nodes (10): ChangeStore, ChangeUnitOfWork, MemoryChangeUow, assigned(), LosingRaces, Sleeps, test_a_lost_race_reruns_start_attempt_in_a_new_unit_of_work(), test_every_mutation_is_retried() (+2 more)

### Community 105 - "mapper.py"
Cohesion: 0.09
Nodes (36): _full_jitter(), _custom_field(), _internal_note(), _is_option(), map_attachments(), map_comment(), map_issue(), map_project() (+28 more)

### Community 106 - "test_result_capture.py"
Cohesion: 0.10
Nodes (41): extract_frame(), output(), _remove_frames(), _strip_partial_header(), focus(), node_hash(), _base(), _focus() (+33 more)

### Community 107 - "cli/mappings.py"
Cohesion: 0.10
Nodes (24): add_mappings_parser(), _default_store(), _run(), run_mappings(), build_repository_mappings(), RepositoryMapping, DynamoRepositoryMappingStore, MappingExistsError (+16 more)

### Community 108 - "test_maven_project.py"
Cohesion: 0.09
Nodes (30): DirEntry, _dir_entry(), _SafeRepoReader, _check_well_formed(), detect_maven_project(), MavenProject, _pom_paths(), _refuse() (+22 more)

### Community 109 - "test_lambda_handler.py"
Cohesion: 0.13
Nodes (41): http_api_event(), call(), error_code(), _malformed(), _NoEncode, test_a_re_serialised_body_fails_the_signature(), test_a_reused_delivery_id_with_another_body_is_422_and_changes_nothing(), test_a_valid_request_id_header_wins() (+33 more)

### Community 110 - "costs/report.py"
Cohesion: 0.07
Nodes (22): CostQuery, CostRow, _line(), session_summary(), task_report(), Totals, totals(), CostReporter (+14 more)

### Community 111 - "test_llm_provider.py"
Cohesion: 0.09
Nodes (33): require_worker_environment(), _build(), build_chat_model(), _floci_bedrock(), bedrock(), floci_bedrock(), s(), test_an_empty_bedrock_endpoint_means_real_bedrock() (+25 more)

### Community 112 - "test_execution_adapters.py"
Cohesion: 0.12
Nodes (29): blocking_reason(), bound_tests(), check(), Counting, engine_run(), FakeChecks, FakeDependencies, passed_test() (+21 more)

### Community 113 - "test_node_image.py"
Cohesion: 0.08
Nodes (33): _dockerfile(), _fresh_manifest_cache(), _inspect(), _manifests(), Probe, _prod(), _s(), _start() (+25 more)

### Community 114 - "test_agent_integration.py"
Cohesion: 0.06
Nodes (17): Revision slots (2026-12-08), Review revisions (ADR-022), _single_agent_profile(), AgentPhase, BrowserPort, test_the_built_agent_has_one_summarisation_using_our_counter(), build(), captured() (+9 more)

### Community 115 - "test_jira_webhook_simulator.py"
Cohesion: 0.09
Nodes (28): build_event(), check_repositories(), check_story(), fetch_issue(), main(), printable(), RefusedError, repository_mappings() (+20 more)

### Community 116 - "workflow.py"
Cohesion: 0.06
Nodes (19): objstm_pdf(), webp(), zip_bomb_pdf(), FakeSandbox, FakeSandboxes, StaticProfiles, _attachment(), _blocks() (+11 more)

### Community 117 - "make_client"
Cohesion: 0.09
Nodes (29): make_client(), _get(), test_backoff_is_capped(), test_connection_error_retried_then_unavailable(), test_logs_never_contain_secrets(), test_malformed_json(), test_non_json_content_type_rejected(), test_non_object_json_rejected() (+21 more)

### Community 118 - "source_coverage.py"
Cohesion: 0.08
Nodes (25): _python_tree(), _ancestors(), _beside(), classify(), _computed_import(), evaluate(), Evidence, import_targets() (+17 more)

### Community 119 - "env_contract.py"
Cohesion: 0.09
Nodes (21): main(), DotenvFile, empty_is_unset_keys(), Entry, _env_name(), EnvFileError, forbidden_when_deployed(), _markers() (+13 more)

### Community 120 - "test_review_fixes.py"
Cohesion: 0.09
Nodes (33): _body_length(), parse_request(), artifacts(), big(), Captures, chunk(), crafted_png(), png_code() (+25 more)

### Community 121 - "test_queue_stubbed.py"
Cohesion: 0.14
Nodes (38): serialize_item(), claimed(), _client(), condition_failed(), FixedClock, job_item(), message(), receive() (+30 more)

### Community 122 - "test_intake_resolution.py"
Cohesion: 0.11
Nodes (26): repo_state(), ScriptedAccess, keyword_for(), mapping_item(), summary_for(), live_coordinator(), test_children_follow_dependencies_then_the_declared_order(), test_every_child_carries_the_target_the_live_check_authorised() (+18 more)

### Community 123 - "targets.py"
Cohesion: 0.10
Nodes (38): BrowserTarget, extract_targets(), _label_before(), Outcome, _rank(), _redacted(), RejectedUrl, Rejection (+30 more)

### Community 124 - "test_workflow_browser.py"
Cohesion: 0.11
Nodes (32): browser_for_phase(), _target_hosts(), _events(), test_a_cleanup_failure_after_the_agent_finished_is_still_closed_and_finished(), test_a_finished_run_logs_started_with_sorted_hosts_then_closed(), test_a_session_that_cannot_start_logs_neither_started_nor_closed(), test_an_agent_failure_is_logged_as_not_finished_and_still_propagates(), test_nothing_is_logged_without_a_provider_or_targets() (+24 more)

### Community 125 - "test_result_capture_fix_wave2.py"
Cohesion: 0.12
Nodes (36): id_hashes(), _baseline(), _collect(), _extract(), _partial(), test_a_baseline_with_collection_errors_keeps_the_files_that_collected(), test_a_change_that_repairs_a_collection_error_passes(), test_a_changed_plugin_file_or_an_incomplete_plugin_list_forces_the_check() (+28 more)

### Community 126 - "test_reference_fetcher.py"
Cohesion: 0.08
Nodes (30): fetcher(), html_to_text(), ok(), test_a_configured_redirect_limit_is_honoured(), once(), test_a_configured_url_cap_is_enforced_and_stated_in_the_tool_description(), handler(), test_a_host_resolving_to_public_and_private_addresses_is_refused() (+22 more)

### Community 127 - "aws_lambda_function.webhook"
Cohesion: 0.09
Nodes (43): aws_apigatewayv2_api.webhook, aws_apigatewayv2_integration.webhook, aws_apigatewayv2_route.jira, aws_apigatewayv2_stage.default, aws_cloudwatch_log_group.function, aws_iam_role_policy.webhook, aws_iam_role_policy.webhook_secret, aws_iam_role.webhook (+35 more)

### Community 128 - "test_workspace_reaper.py"
Cohesion: 0.12
Nodes (29): LeaseState, Attempts, Clock, Docker, ev(), home(), Ownership, runtime() (+21 more)

### Community 129 - "test_command_policy.py"
Cohesion: 0.08
Nodes (34): bad(), Finding, check(), test_allowed_commands(), test_bad_cwd(), test_cross_family_executables_are_rejected(), test_cwd_ok(), test_denied_commands() (+26 more)

### Community 130 - "FakeGitHub"
Cohesion: 0.11
Nodes (3): Request, MultiHub, FakeGitHub

### Community 131 - "org.junit.jupiter.api.Test"
Cohesion: 0.06
Nodes (14): Calculator, CalculatorTest, Calculator, CalculatorTest, Calculator, CalculatorTest, Calculator, CalculatorTest (+6 more)

### Community 132 - "pipeline.py"
Cohesion: 0.09
Nodes (20): AcceptanceCommandError, AcceptanceError, CommandResult, checkbox_state(), document_hashes(), _cases(), CommandRunner, _commands() (+12 more)

### Community 133 - "Worker"
Cohesion: 0.09
Nodes (8): _cancelled_by(), _code(), _lost(), Worker, test_a_dead_hook_cut_off_by_the_maintenance_budget_counts_as_a_failure(), test_the_dispatcher_relays_on_its_interval_and_sweeps_on_its_own(), test_the_relay_keeps_dispatching_while_jira_reporting_hangs(), test_worker_shutdown_with_a_hung_heartbeat_stops_cleanly()

### Community 134 - "test_workspace_reaper_dynamo.py"
Cohesion: 0.09
Nodes (17): JobLease, JobLeaseReader, AttemptGetter, AttemptStatusReader, ServiceAttemptStatus, StoreOwnershipReader, build_workspace_reaper(), now() (+9 more)

### Community 135 - "test_portable_paths.py"
Cohesion: 0.11
Nodes (32): find_repository_root(), ensure_private_root(), _refuse(), storage_root_diagnostic(), checkout(), make_checkout(), notes(), settings() (+24 more)

### Community 136 - "FakeDriver"
Cohesion: 0.14
Nodes (26): FakeDriver, one(), req(), run(), test_bad_arguments(), test_bad_ids_are_invalid_request_with_null_id(), test_close_ends_the_loop_and_later_requests_are_not_answered(), test_driver_errors_keep_their_code() (+18 more)

### Community 137 - "DurableJiraReporter"
Cohesion: 0.07
Nodes (4): 5.7 Dead hooks and maintenance, DurableJiraReporter, JiraReportStore, _Missing

### Community 138 - "fs.py"
Cohesion: 0.08
Nodes (22): 7.7 Workspace limits, meta.json and the reaper, _exact(), wrapper(), _has_exact_case(), InvalidChangeError, UnsupportedEntryError, _chmod_dir_nofollow(), delete_file() (+14 more)

### Community 139 - "PriceTable"
Cohesion: 0.09
Nodes (16): bedrock_base_model(), CallCost, _from_doc(), ModelPricing, PriceTable, Rates, _rates(), TokenUsage (+8 more)

### Community 140 - "test_proxy_ready_gate.py"
Cohesion: 0.11
Nodes (22): BrowserProxy, HostAddresses, main(), fake_dns(), make_proxy(), make(), failing(), started() (+14 more)

### Community 141 - "operations.py"
Cohesion: 0.09
Nodes (17): add_parsers(), _changes(), _costs(), _hard_exit(), _jobs(), _line_buffered_output(), _reason(), _report_row() (+9 more)

### Community 142 - "re"
Cohesion: 0.07
Nodes (20): test_every_approved_image_is_pulled_by_digest_and_never_built(), test_every_third_party_action_is_pinned_to_a_full_commit_sha(), test_it_runs_on_a_hosted_ubuntu_runner_with_a_timeout(), test_it_touches_no_secret_deployment_or_repository_write_path(), _steps(), test_checkout_does_not_keep_the_token(), test_every_third_party_action_is_pinned_to_a_full_commit_sha(), test_exactly_one_published_digest_is_required() (+12 more)

### Community 143 - "aws_local_test.py"
Cohesion: 0.10
Nodes (20): check(), check_instance(), check_resources(), check_sandbox(), check_webhook_to_worker(), post(), check_worker(), Instance (+12 more)

### Community 144 - "DestinationPolicy"
Cohesion: 0.09
Nodes (22): _browser_policy(), DestinationPolicy, _policy(), test_an_owner_denied_host_also_denies_its_subdomains_and_cidrs_are_honoured(), test_the_host_addresses_the_runtime_gives_the_container_are_collected(), test_non_routable_and_translated_addresses_are_refused(), test_private_and_public_addresses_stay_allowed(), test_acca_endpoints_add_their_names_ports_and_addresses() (+14 more)

### Community 145 - "unit/test_composition.py"
Cohesion: 0.09
Nodes (22): build_jira_reader(), _jira_authenticator(), workspace_reap_policy(), describe(), floci_settings(), stub_tables(), test_a_failing_workspace_reaper_does_not_abort_worker_startup(), test_intake_builds_the_dynamodb_webhook_repository_and_no_sqs_or_s3_client() (+14 more)

### Community 147 - "Result"
Cohesion: 0.10
Nodes (6): BrowserDriver, _dispatch(), _parse_args(), RunnerError, test_a_header_value_is_reduced_to_a_plain_code(), test_the_proxy_refusal_headers_become_clear_errors()

### Community 148 - "graph.py"
Cohesion: 0.13
Nodes (6): Nodes, _out(), WorkflowSteps, after(), after_validate(), WorkflowState

### Community 149 - "test_proxy.py"
Cohesion: 0.13
Nodes (25): fetch(), get(), ok(), start_server(), test_a_connect_timeout_is_a_502_not_a_hang(), test_a_long_one_way_download_is_not_cut_by_the_quiet_client_side(), test_a_redirect_is_a_new_request_and_is_judged_on_its_own(), test_a_server_that_never_answers_is_cut_off_at_the_idle_timeout() (+17 more)

### Community 150 - "test_makefile.py"
Cohesion: 0.13
Nodes (30): _cli(), _parsed(), _phony(), _recipe(), _repo_make(), _targets(), test_acceptance_cleans_up_on_any_exit(), test_approval_key_prints_a_new_key_and_writes_nothing() (+22 more)

### Community 151 - "browser_tools.py"
Cohesion: 0.11
Nodes (30): 15. Slice 3: agent tools, Story targets and worker wiring (implemented), 7. Agent tools (smallest surface), allowed_origins(), build_browser_tools(), browser_click(), browser_console(), browser_fill(), browser_login() (+22 more)

### Community 152 - "score.py"
Cohesion: 0.13
Nodes (28): _junit(), _terraform(), GateResult, GateSpec, _block(), blocked(), Case, _file_of() (+20 more)

### Community 153 - "test_stored_target.py"
Cohesion: 0.09
Nodes (21): sha256_hex(), StoredArtifact, ArtifactIntegrityError, WorkflowError, test_a_permanently_unreadable_failure_detail_falls_back_to_a_minimal_report(), corrupt(), RefusingPublisher, run() (+13 more)

### Community 154 - "test_reference_search.py"
Cohesion: 0.11
Nodes (23): SearchHit, SearchResult, AnthropicDocumentSearch, FakeMessages, FakeSearcher, provider(), result_block(), test_a_billed_search_error_is_recorded_and_refused_to_the_agent() (+15 more)

### Community 155 - "require_execution_image"
Cohesion: 0.08
Nodes (23): require_execution_image(), _require_python_image_state(), _has_digest(), image_identity_state(), _parse(), Docker, _settings(), test_a_different_image_id_is_a_mismatch() (+15 more)

### Community 156 - "safety.py"
Cohesion: 0.13
Nodes (24): GitInfo, credentials_are_dummy(), _git(), inspect_safety(), _load(), _place(), _primary(), read_git() (+16 more)

### Community 157 - "ConfigurationError"
Cohesion: 0.15
Nodes (25): Branch names, Configuration (environment contract), Local only: not settings, Repository mapping and the GitHub token, Settings you set, ConfigurationError, ReleaseManifest, _fresh_manifest_cache() (+17 more)

### Community 158 - "test_preflight.py"
Cohesion: 0.11
Nodes (21): MultiRepoBlockedError, ResolutionRetryableError, declarations_for(), safe_detail(), Hub, repo(), test_a_repository_the_token_was_not_given_says_how_to_fix_it(), test_the_one_token_is_sent_for_repositories_of_every_owner_to_the_api_only() (+13 more)

### Community 159 - "ManifestError"
Cohesion: 0.08
Nodes (20): _java_release_manifest(), _node_release_manifest(), _release_manifest(), _require_release_identity(), _ImageManifest, JavaReleaseManifest, _load(), load_java_release_manifest() (+12 more)

### Community 160 - "test_resolver_tls.py"
Cohesion: 0.13
Nodes (26): classify_resolver_failure(), corporate_ca_certificates(), ca_file(), _env(), FakeDocker, _mounts(), _pem_certificate(), _preparer() (+18 more)

### Community 161 - "repair.py"
Cohesion: 0.11
Nodes (24): _check_detail(), error_head(), _failed_commands(), failing_tests(), failure_fingerprint(), _names(), _normalized(), _one_line() (+16 more)

### Community 162 - "test_execution_release_candidate.py"
Cohesion: 0.12
Nodes (23): _browser_runtime(), build_candidate(), CandidateError, _inspect(), main(), _run_chrome(), browser_docker(), docker() (+15 more)

### Community 163 - "test_report_attachment_section.py"
Cohesion: 0.10
Nodes (15): AttachmentBundle, AttachmentInput, AttachmentNote, _list(), _records(), attachment_report_section(), _shown_type(), _Attachments (+7 more)

### Community 164 - "CommentJira"
Cohesion: 0.13
Nodes (24): marker(), report_text(), CommentJira, Rig, test_a_200_posts_once_with_the_marker_and_settles_posted(), test_a_429_waits_retry_after_then_posts_after_checking_for_the_marker(), test_a_comment_by_someone_else_carrying_the_marker_does_not_suppress_the_report(), test_a_failed_lookup_never_posts_blindly() (+16 more)

### Community 165 - "test_release_manifest.py"
Cohesion: 0.13
Nodes (22): docker_client_env(), image_label(), load_release_manifest(), release_image_state(), Docker, _load(), _state(), test_a_different_image_id_is_a_mismatch() (+14 more)

### Community 166 - "test_java_image_docker.py"
Cohesion: 0.10
Nodes (23): check_image_present(), _docker(), docker_ready(), _exec(), sandbox(), test_a_python_image_is_never_taken_for_the_java_image(), test_the_container_environment_is_the_toolchain_environment(), test_the_effective_controls_are_recorded() (+15 more)

### Community 167 - "test_change_store_dynamo.py"
Cohesion: 0.14
Nodes (25): attempt_at_plan_approval(), calls(), collection(), seed_request(), service(), StepClock, test_a_base_commit_change_is_refused(), test_a_lost_race_on_the_attempt_is_a_concurrent_modification() (+17 more)

### Community 168 - "test_execution_image.py"
Cohesion: 0.12
Nodes (25): _dockerfile(), FakeDocker, LabelledDocker, launcher_protocol(), _run(), _settings(), test_an_image_built_before_the_result_protocol_is_outdated_and_rebuilt(), test_an_image_with_the_current_protocol_is_present_and_not_rebuilt() (+17 more)

### Community 169 - "test_engine_fix_wave.py"
Cohesion: 0.16
Nodes (27): _hiding(), test_a_change_that_repairs_a_baseline_collection_error_passes(), answer(), test_a_hook_added_to_a_helper_module_is_compared_with_the_baseline(), test_a_module_named_in_pytest_plugins_is_compared_with_the_baseline(), test_a_plain_source_change_still_needs_no_baseline(), _cmd(), collect() (+19 more)

### Community 170 - "json_response"
Cohesion: 0.16
Nodes (30): comment_payload(), comments_page(), json_response(), handler(), _reader(), test_bad_comment_page_shape(), test_comment_total_cap_marks_truncation(), handler() (+22 more)

### Community 171 - "test_settings.py"
Cohesion: 0.13
Nodes (28): s(), test_a_deployed_worker_or_cli_loads_without_the_webhook_keys(), test_a_shells_aws_variables_never_configure_the_application(), test_aws_defaults_name_the_local_resources(), test_aws_resource_names_are_validated(), test_configured_github_outside_development_and_test_requires_a_manual_final_gate(), test_cost_settings_are_read_from_the_environment(), test_cost_settings_default_to_the_documented_values() (+20 more)

### Community 172 - "test_java_dependency_bundle_docker.py"
Cohesion: 0.12
Nodes (15): MavenDependencyToolchain, _listing(), _ok(), prepared(), Prepared, preparer(), recording(), _requirements() (+7 more)

### Community 173 - "test_slice4_config.py"
Cohesion: 0.16
Nodes (25): build_browser_provider(), clean_environment(), settings(), test_a_credentials_file_with_wrong_permissions_stops_start_up(), test_a_credentials_path_with_dotdot_is_refused(), test_a_disabled_browser_builds_nothing_and_never_reads_the_file(), test_a_group_readable_directory_stops_start_up(), test_a_missing_credentials_file_stops_start_up() (+17 more)

### Community 174 - "browser_proxy.py"
Cohesion: 0.09
Nodes (12): _close(), close_response_head(), default_gateways(), _Flow, forward_head(), is_upgrade(), log(), _pipe() (+4 more)

### Community 175 - "test_browser_release.py"
Cohesion: 0.17
Nodes (23): load_browser_release_manifest(), _fresh_cache(), _image_of(), _manifest(), Probe, _settings(), _start(), test_a_local_image_that_is_not_the_approved_artifact_is_refused() (+15 more)

### Community 176 - "._call"
Cohesion: 0.11
Nodes (7): resolve_failure(), transport_error(), deserialize_item(), _failure_args(), _single(), on_condition(), on_condition()

### Community 177 - "CheckKind"
Cohesion: 0.18
Nodes (27): CheckKind, check(), compiled(), compiler(), manifest_of(), refusals(), test_a_body_over_the_size_limit_is_still_rejected(), test_a_changed_test_file_fails_before_anything_runs() (+19 more)

### Community 178 - "test_costs.py"
Cohesion: 0.14
Nodes (20): AcceptingStore, anthropic_message(), _error_response(), handler(), MemoryQuery, MemoryStore, result(), _scenario() (+12 more)

### Community 179 - "test_blocked_validation.py"
Cohesion: 0.14
Nodes (20): assert_blocked_without_delivery(), bad(), FailingAfterImplementation, implement(), kinds(), on_test(), rig_with(), run() (+12 more)

### Community 180 - "test_graphify_hook.py"
Cohesion: 0.20
Nodes (22): repo(), Repo, runs(), test_added_renamed_and_deleted_files_are_reflected(), test_check_fails_when_graphify_fails(), test_check_passes_when_fresh_and_fails_when_stale(), test_commit_all_flag_includes_the_refreshed_graph(), test_commit_without_source_changes_does_not_rebuild() (+14 more)

### Community 181 - "test_checkpointer.py"
Cohesion: 0.09
Nodes (13): checkpoint_serde(), checkpoint_ttl_seconds(), dynamodb_checkpointer(), use_checkpoint_serde(), _build(), RecordingSaver, test_a_checkpoint_with_an_implementation_plan_round_trips_without_a_warning(), test_the_built_saver_uses_the_allow_listed_serializer_everywhere() (+5 more)

### Community 182 - "test_revision_dynamo.py"
Cohesion: 0.15
Nodes (18): DynamoRevisionStore, _SlotRefused, delivered_attempt(), items(), record(), service(), slot(), test_a_concurrent_release_and_start_have_exactly_one_winner() (+10 more)

### Community 183 - "test_model_fallback.py"
Cohesion: 0.14
Nodes (19): tool(), build_fallback_model(), answer(), down(), note(), plan_answer(), provider(), respond() (+11 more)

### Community 184 - "browser/runner.py"
Cohesion: 0.10
Nodes (18): _error(), _fixed_point(), _handle(), _key_names(), _line(), log(), _LoginGrant, main() (+10 more)

### Community 185 - "test_checkpointer_dynamo.py"
Cohesion: 0.12
Nodes (11): _blob_graph(), BlobState, _config(), env(), Env, _payload(), test_checkpoints_expire_after_the_configured_retention(), test_floci_enforces_the_dynamodb_item_size_limit() (+3 more)

### Community 186 - "headers"
Cohesion: 0.19
Nodes (24): adf(), body_bytes(), headers(), payload(), make(), reject_code(), test_content_type_must_be_json(), test_delivery_id_missing_or_malformed_rejected() (+16 more)

### Community 187 - "test_delivery_evidence.py"
Cohesion: 0.16
Nodes (24): honest(), automatic(), awaiting_final(), kinds(), _legacy(), on_test(), _other_attempt(), _other_changeset() (+16 more)

### Community 188 - "execution_references.py"
Cohesion: 0.14
Nodes (17): _aliases(), _argument(), _checked(), _dotted(), _hides_failure(), _ignored(), _literal(), _may_not_pass() (+9 more)

### Community 189 - "acca_pytest_launcher.py"
Cohesion: 0.10
Nodes (13): encode_frame(), _fail(), _final(), id_hash(), id_key(), ids_digest(), _inside(), main() (+5 more)

### Community 190 - "test_env_scripts.py"
Cohesion: 0.23
Nodes (25): assert_no_values(), files(), run(), test_a_file_that_is_not_utf8_is_reported_by_path_only(), test_an_advanced_setting_is_known_and_survives_a_sync(), test_an_empty_required_key_counts_as_missing(), test_an_unclosed_quote_never_turns_value_lines_into_key_names(), test_apply_backs_up_and_rewrites_with_the_example_comments() (+17 more)

### Community 191 - "graphify-validation.yml"
Cohesion: 0.08
Nodes (30): concurrency, cancel-in-progress, group, if, runs-on, steps, timeout-minutes, jobs (+22 more)

### Community 192 - "aws/outputs.tf"
Cohesion: 0.11
Nodes (30): aws_cloudwatch_log_group.worker, aws_cloudwatch_metric_alarm.jobs_dlq, aws_dynamodb_table.this, aws_iam_role_policy.worker, aws_s3_bucket_lifecycle_configuration.this, aws_s3_bucket_public_access_block.this, aws_s3_bucket_server_side_encryption_configuration.this, aws_s3_bucket.this (+22 more)

### Community 193 - "destinations.py"
Cohesion: 0.10
Nodes (15): canonical_host(), _embedded_ipv4(), endpoint_denials(), is_private(), parse_ip(), parse_legacy_ipv4(), target_sites(), valid_host_name() (+7 more)

### Community 194 - "test_local_status.py"
Cohesion: 0.16
Nodes (20): main(), _client(), _default_queue_name(), _missing(), _outbox_client(), _queue_stub(), _queue_with(), _Stub (+12 more)

### Community 195 - "test_dependency_bundle_docker.py"
Cohesion: 0.11
Nodes (18): validate_requests(), _ok(), preparer(), _requirements(), sandbox(), sandbox_without_bundle(), test_projects_with_very_large_index_pages_are_verified(), test_real_bundle_offline_install_cache_and_tamper_rejection() (+10 more)

### Community 196 - "to_rich_text"
Cohesion: 0.17
Nodes (24): _attr(), _blocks(), _children(), _inline(), _list(), _render(), _State, to_rich_text() (+16 more)

### Community 197 - "test_paths_fs_policy.py"
Cohesion: 0.11
Nodes (19): DirectoryBaseline, base(), cmd(), profile(), test_a_command_id_that_is_not_in_the_profile_is_blocked(), test_a_fifo_in_a_tree_never_blocks_a_read_or_a_write(), test_a_profile_command_becomes_an_approved_command(), test_create_never_overwrites_and_modify_needs_an_existing_file() (+11 more)

### Community 198 - "test_delivery_eligibility.py"
Cohesion: 0.21
Nodes (24): _evidence(), passed(), baseline(), refusals(), _runner(), test_a_blocked_source_coverage_check_is_refused_whatever_the_decision(), test_a_legacy_report_is_refused_first_as_missing_evidence(), test_a_legacy_report_without_evidence_is_never_deliverable() (+16 more)

### Community 199 - "AI Code Change Agent: Low-Level Design"
Cohesion: 0.09
Nodes (23): 5. Container and runtime architecture, 10. Artifact storage, 12.1 Fields, 12.2 Cross-field rules (`core/config.py:343-453`), 12. Configuration reference, 13. CLI reference, 14. Observability, 16. Deferred items (+15 more)

### Community 200 - "environment"
Cohesion: 0.07
Nodes (29): name, FLOCI_DEFAULT_REGION, FLOCI_SERVICES_DOCKER_NETWORK, FLOCI_SERVICES_UI_BIND_ADDRESS, FLOCI_SERVICES_UI_IMAGE, FLOCI_STORAGE_MODE, FLOCI_STORAGE_PERSISTENT_PATH, FLOCI_STORAGE_SERVICES_DYNAMODB_ITEM_LAYOUT (+21 more)

### Community 201 - "test_artifact_service.py"
Cohesion: 0.10
Nodes (19): find_secrets(), redact_text(), SecretFinding, prepare_for_storage(), _Doc, service(), test_a_fine_grained_pat_is_redacted_from_artifact_text(), test_a_kind_without_a_policy_fails_closed() (+11 more)

### Community 202 - "test_docker_workspace.py"
Cohesion: 0.19
Nodes (20): _docker(), docker_ready(), leftovers(), make(), probe(), rt(), sample(), test_attempts_cannot_see_each_others_workspaces() (+12 more)

### Community 203 - "browser-image-release.yml"
Cohesion: 0.07
Nodes (28): concurrency, cancel-in-progress, group, defaults, run, BUILDX_NO_DEFAULT_ATTESTATIONS, REFERENCE, jobs (+20 more)

### Community 204 - "execution-image-release.yml"
Cohesion: 0.07
Nodes (28): concurrency, cancel-in-progress, group, defaults, run, BUILDX_NO_DEFAULT_ATTESTATIONS, REFERENCE, jobs (+20 more)

### Community 205 - "node-image-release.yml"
Cohesion: 0.07
Nodes (28): concurrency, cancel-in-progress, group, defaults, run, BUILDX_NO_DEFAULT_ATTESTATIONS, REFERENCE, jobs (+20 more)

### Community 206 - "HttpReferenceFetcher"
Cohesion: 0.09
Nodes (7): ReferenceDocument, address_is_public(), HttpReferenceFetcher, _resolve(), _Text, test_a_hostile_content_type_is_replaced_and_stays_inside_the_frame(), test_unresolvable_hosts_are_refused()

### Community 207 - "GateStatus"
Cohesion: 0.18
Nodes (21): decide(), GateStatus, _filled(), _gate(), _replace(), test_a_blocked_mandatory_gate_is_blocked(), test_a_complete_local_pass_is_approved(), test_a_duplicate_gate_is_incomplete() (+13 more)

### Community 208 - "WorkflowRunner"
Cohesion: 0.15
Nodes (14): build_graph(), _config(), WorkflowRunner, test_the_runner_starts_on_one_saver_and_resumes_on_another(), run_dependent_with(), test_the_real_workflow_resumed_twice_for_one_child_advances_the_parent_once(), test_resume_with_a_checkpoint_resumes_the_thread(), test_resume_without_a_checkpoint_raises_checkpoint_expired_and_runs_nothing() (+6 more)

### Community 209 - "test_repair_cycles.py"
Cohesion: 0.19
Nodes (20): assert_not_delivered(), automatic(), bad(), kinds(), run(), test_a_change_that_passes_first_time_spends_no_repair_cycle(), test_a_failed_run_still_records_its_usage(), implement() (+12 more)

### Community 210 - "RejectionCode"
Cohesion: 0.17
Nodes (16): RejectionCode, VerificationResult, JiraCloudSignatureVerifier, sign(), test_altered_body_mismatch(), test_malformed_signature(), test_missing_signature(), test_rejects_short_secret() (+8 more)

### Community 211 - "frame"
Cohesion: 0.22
Nodes (23): verify_run(), frame(), _baseline(), _extract(), test_1001_created_tests_and_a_600_character_id_pass(), test_a_baseline_frame_keeps_per_file_counts_ids_and_deselection(), test_a_config_change_that_deselects_more_is_blocked(), test_a_config_change_that_drops_an_unchanged_test_file_is_blocked() (+15 more)

### Community 212 - "test_jira_architecture.py"
Cohesion: 0.11
Nodes (16): _imports(), test_application_depends_only_inward(), test_domain_has_no_http_or_web_imports(), test_httpx_is_a_runtime_dependency(), test_no_http_route_exposes_jira_rest(), test_no_http_write_calls_in_jira_integration(), test_the_reporter_only_adds_a_comment(), imports() (+8 more)

### Community 213 - "test_workspace_limits_docker.py"
Cohesion: 0.16
Nodes (14): assert_hardened(), Box, box(), _docker(), docker_ready(), inspect(), make(), sandbox() (+6 more)

### Community 214 - "test_webhook_items.py"
Cohesion: 0.12
Nodes (14): new_job(), NewJob, accepted(), FixedClock, issue_taken(), _no_sleep(), stubbed(), test_a_missing_guard_after_a_cancellation_is_a_persistence_error() (+6 more)

### Community 215 - "test_resolver_tls_docker.py"
Cohesion: 0.15
Nodes (14): EgressViaTestNetwork, Index, Pki, _preparer(), _request(), _requirements(), _run(), test_the_coding_sandbox_has_no_network() (+6 more)

### Community 216 - "test_aws_terraform.py"
Cohesion: 0.13
Nodes (18): allowed(), run_prepare(), setting_names(), statements(), test_artifacts_are_write_once(), test_delete_item_matches_the_application_access_policy(), test_every_environment_variable_the_stack_sets_is_a_setting(), test_no_wildcard_action_resource_or_scan() (+10 more)

### Community 217 - "JobQueue"
Cohesion: 0.09
Nodes (6): 8.1 State machine, 8.3 Outbox evaluated, 8.4 Duplicate safety, 8.6 Jira reports (durable reporting), 8. Job model: DynamoDB state, SQS delivery, transactional outbox, JobQueue

### Community 218 - "test_node_profile.py"
Cohesion: 0.14
Nodes (18): WorkflowPreconditionError, ProfileReader, builtin_profile(), test_a_stale_builtin_profile_id_is_actionable(), test_the_builtin_profile_is_read_by_its_version_id(), test_the_profile_reader_returns_the_java_profile_by_its_id(), _resolve(), test_a_node_repository_is_accepted_with_the_node_profile() (+10 more)

### Community 219 - "ReportState"
Cohesion: 0.13
Nodes (10): ReportState, rig(), test_a_permanent_failure_is_recorded_once(), test_a_report_is_stored_before_the_post_and_settles_out_of_the_retry_index(), test_a_stale_claim_is_recovered_once_and_concurrent_claims_get_one_winner(), test_cancel_settles_only_a_pending_report(), test_requeue_refuses_a_cancelled_report(), test_requeue_sends_only_a_permanent_failure_back_to_the_retry_index() (+2 more)

### Community 220 - "workspaces/errors.py"
Cohesion: 0.14
Nodes (13): ProtectedPathError, WorkspaceError, WorkspaceExistsError, WorkspaceNotFoundError, broken(), test_a_base_run_without_a_verdict_is_blocked_never_passed_or_failed(), test_a_base_tree_that_cannot_be_restored_is_blocked_and_not_run(), broken() (+5 more)

### Community 221 - "InMemoryWebhookRepository"
Cohesion: 0.15
Nodes (17): WebhookHandler, InMemoryWebhookRepository, _Exploding, handler(), json_logging(), _LoopRecordingRepository, repo(), service() (+9 more)

### Community 222 - "test_teardown_shield.py"
Cohesion: 0.15
Nodes (12): drain_teardowns(), tear_down(), _teardown_done(), Runtime, Sandboxes, test_a_second_cancellation_cannot_interrupt_the_teardown(), test_a_teardown_cut_off_by_cancellation_can_be_awaited_before_the_loop_closes(), test_both_steps_run_in_order() (+4 more)

### Community 223 - "test_pipeline.py"
Cohesion: 0.22
Nodes (15): h2_status(), test_a_marked_checkbox_is_still_not_granted_by_the_pipeline(), test_a_passing_report_does_not_authorize_anthropic_github_aws_or_h2(), FakeRunner, git_info(), settings(), test_a_changed_owner_document_blocks_the_run(), test_a_failing_suite_stays_blocked_and_owner_stays_unauthorized() (+7 more)

### Community 224 - "_env.sh"
Cohesion: 0.15
Nodes (20): ensure_queue(), queue_attribute(), 10-sqs.sh script, 20-s3.sh script, create_table(), ensure_table(), gsi_layout(), 60-dynamodb.sh script (+12 more)

### Community 225 - "s3.py"
Cohesion: 0.13
Nodes (11): _error_code(), list_keys(), put_if_absent(), read_bounded(), S3ObjectExists, S3ObjectMissing, S3ObjectTooLarge, S3Unavailable (+3 more)

### Community 226 - "test_verify_cli.py"
Cohesion: 0.17
Nodes (12): hub(), run(), settings(), test_a_missing_or_invalid_pat_fails_without_echoing_it(), test_a_next_page_on_another_host_is_refused(), test_a_transport_failure_is_sanitised(), test_an_unparseable_next_link_is_a_typed_failure_without_a_traceback(), test_json_output_is_one_document_without_the_token() (+4 more)

### Community 227 - "test_result_capture_runtime.py"
Cohesion: 0.14
Nodes (19): _command(), _pairs(), _stdin(), test_a_baseline_collect_only_request_is_marked_in_the_request(), test_a_captured_test_command_runs_through_the_launcher(), test_a_child_that_never_reads_stdin_does_not_hang_the_runner(), test_a_command_that_is_not_pytest_cannot_be_captured(), test_an_image_without_the_launcher_fails_closed() (+11 more)

### Community 228 - "FlakyQueue"
Cohesion: 0.09
Nodes (6): FlakyQueue, HangingBeatQueue, test_a_hung_heartbeat_does_not_delay_a_job_that_finishes_in_time(), quick(), claim(), claim()

### Community 229 - "aws_instance.worker"
Cohesion: 0.15
Nodes (23): aws_iam_instance_profile.worker, aws_iam_role_policy_attachment.worker_ssm, aws_iam_role.worker, aws_instance.worker, aws_s3_object.source, aws_security_group.worker, aws_vpc_security_group_egress_rule.worker, data.aws_iam_policy_document.assume_ec2 (+15 more)

### Community 230 - "queue.py"
Cohesion: 0.11
Nodes (10): claimed(), JobClaim, JobStatus, backoff_seconds(), _correlation_ids(), _LeaseLost, retry_delay_seconds(), _ShutdownCancelled (+2 more)

### Community 231 - ".run_once"
Cohesion: 0.10
Nodes (10): BeatScriptQueue, test_a_hung_heartbeat_times_out_before_the_lease_runs_out_and_records_nothing(), slow(), test_a_timeout_raised_by_the_heartbeat_call_itself_is_a_transient_failure(), test_each_job_runs_inside_its_own_job_context(), handler(), test_every_log_line_of_a_job_carries_its_correlation_ids_and_no_secret(), test_heartbeat_failures_never_escape_into_the_completion_path() (+2 more)

### Community 232 - "Multi-repository issues"
Cohesion: 0.09
Nodes (23): Choosing repositories: Summary keywords, Create a multi-repository issue, Cross-repository contracts, Declaration format, Description annotations (optional), Design, Example 1: one repository, Example 2: two independent repositories (+15 more)

### Community 233 - "aws/variables.tf"
Cohesion: 0.16
Nodes (20): data.aws_vpc.worker, Terraform module: infra/terraform/aws, local.worker_environment, module.webhook, provider.aws, var.app_env, var.aws_region, var.browser_enabled (+12 more)

### Community 234 - "issues.py"
Cohesion: 0.20
Nodes (16): fetch(), comment_page_items(), collect_pages(), Page, _fetcher(), fetch(), test_collects_all_pages(), test_empty_first_page() (+8 more)

### Community 235 - "Any"
Cohesion: 0.12
Nodes (7): Future worker deployment (proposed, not implemented), _discovery_summary(), _node_manifest_opaque(), Reporter, Runtime, SandboxStarter, _single_repository()

### Community 236 - "MemoryReportStore"
Cohesion: 0.12
Nodes (4): ReportClaim, ReportRecord, _record(), MemoryReportStore

### Community 237 - "main"
Cohesion: 0.13
Nodes (11): add_acceptance_parser(), add_github_parser(), build_parser(), main(), run(), _report(), test_a_blocked_report_exits_1(), test_acceptance_without_a_command_exits_2() (+3 more)

### Community 238 - "test_login_runner.py"
Cohesion: 0.16
Nodes (13): granted(), post(), PostRoute, test_a_route_decision_that_raises_is_a_refusal_never_a_hang(), test_a_valid_login_reaches_the_driver_with_the_default_timeout(), test_credentials_are_scrubbed_from_every_output_the_page_can_influence(), test_get_and_head_still_work_while_a_grant_is_open(), test_login_arguments_are_validated_and_errors_never_echo_values() (+5 more)

### Community 239 - "test_architecture.py"
Cohesion: 0.17
Nodes (14): files(), imports(), test_github_adapters_use_rest_only_and_keep_the_token_out_of_urls_and_processes(), test_github_writes_never_merge_force_or_touch_other_verbs(), test_no_redis_and_no_static_allowlist(), test_nothing_imports_a_sql_driver_orm_or_migration_tool(), test_only_the_anthropic_and_bedrock_providers_exist(), test_sdk_imports_are_confined() (+6 more)

### Community 240 - "DynamoDB data model, job model and checkpointer"
Cohesion: 0.10
Nodes (21): 10.1 DynamoDB (`docs/services/dynamodb.md` at 2.5.0), 10.2 SQS and S3 (used by the job model and artifact store), 10.3 Bedrock Runtime (`docs/services/bedrock-runtime.md` at 2.5.0), 10.4 Gaps to design and test around, 10. Floci 2.5.0 verification, 11. LLM modes, 12. Where data lives, 13. Cost (+13 more)

### Community 241 - "Local end-to-end run: one real Jira issue, one command"
Cohesion: 0.10
Nodes (21): Approval signing key, Approvals, reports and failed jobs, Command reference, Dry run, then the real run, Duplicates, `.env` settings for a real run, Issue Summary, Jira issues, runs and results (+13 more)

### Community 242 - "require_browser_image"
Cohesion: 0.13
Nodes (12): 19. Browser image release identity (implemented; the manifest `release/browser-image.json` is committed), _browser_image(), browser_in_use(), _browser_manifest(), _release_enforced(), require_browser_image(), _require_browser_reference(), _require_family_image() (+4 more)

### Community 243 - "doctor.py"
Cohesion: 0.20
Nodes (10): arch_label(), ca_status(), check_docker(), check_uv(), classify_error(), find_python(), find_tool(), main() (+2 more)

### Community 244 - "test_bedrock_proxy.py"
Cohesion: 0.17
Nodes (10): _docker(), _image(), MemoryStore, Proxy, proxy(), read_file(), settings(), test_a_stream_is_translated_into_bedrock_events() (+2 more)

### Community 246 - "test_jira_attachments.py"
Cohesion: 0.17
Nodes (11): _att(), _raw(), _reader(), test_attachment_metadata_is_kept_and_urls_are_dropped(), test_download_errors_map_to_jira_errors(), test_download_refuses_a_non_numeric_id_before_any_request(), test_download_timeouts_are_retried_then_raised_as_retryable(), test_download_uses_the_id_path_redirect_false_and_auth() (+3 more)

### Community 247 - "test_execution_references.py"
Cohesion: 0.22
Nodes (17): check(), run(), test_a_deleted_module_still_loaded_by_name_is_blocked(), test_a_hidden_assertion_or_an_aliased_block_is_not_evidence(), test_a_launch_inside_a_test_that_cannot_pass_is_not_evidence(), test_a_literal_dynamic_reference_links_the_module(), test_a_load_whose_failure_is_expected_or_swallowed_is_not_evidence(), test_a_test_helper_that_runs_the_command_counts() (+9 more)

### Community 248 - "JobRetryableError"
Cohesion: 0.13
Nodes (12): 6.2 Refusal, retry and failure paths, 3.3 Intake job (`code_change.intake`), 5.1 Queue and message format, 5.2 Relay, 5.3 Claim, lease and heartbeat, 5.4 Retries and failure, 5.5 DLQ, 5.8 Graceful shutdown (+4 more)

### Community 249 - "browser_app.py"
Cohesion: 0.12
Nodes (3): Handler, _redirect(), Handler

### Community 250 - "acceptance/report.py"
Cohesion: 0.19
Nodes (13): owner_authorization(), AcceptanceReport, _actual(), build_report(), _focus(), _gate(), _handoff(), _matrix() (+5 more)

### Community 251 - "test_webhook_ingress_policy.py"
Cohesion: 0.16
Nodes (12): _actions(), _policy(), _statement(), test_dynamodb_grants_exactly_the_intake_actions_on_the_table_only(), test_dynamodb_is_limited_to_the_intake_partitions(), test_logs_are_limited_to_the_function_log_group(), test_no_other_service_is_granted(), test_policy_has_only_the_dynamodb_and_logs_statements() (+4 more)

### Community 252 - "test_browser_image_release_workflow.py"
Cohesion: 0.15
Nodes (14): _steps(), test_checkout_does_not_keep_the_token(), test_every_third_party_action_is_pinned_to_a_full_commit_sha(), test_exactly_one_published_digest_is_required(), test_it_deploys_nothing_approves_nothing_and_writes_to_no_repository(), test_it_runs_the_existing_harness_unchanged_and_requires_linux(), test_the_evidence_is_kept_even_when_a_step_fails(), test_the_image_is_built_once_and_only_in_the_publish_job() (+6 more)

### Community 253 - "test_execution_image_release_workflow.py"
Cohesion: 0.15
Nodes (14): _steps(), test_checkout_does_not_keep_the_token(), test_every_third_party_action_is_pinned_to_a_full_commit_sha(), test_exactly_one_published_digest_is_required(), test_it_deploys_nothing_approves_nothing_and_writes_to_no_repository(), test_it_runs_the_existing_harness_unchanged_and_requires_linux(), test_the_evidence_is_kept_even_when_a_step_fails(), test_the_image_is_built_once_and_only_in_the_publish_job() (+6 more)

### Community 254 - "check_execution_image.py"
Cohesion: 0.21
Nodes (9): build_argv(), ca_file(), _dotenv_value(), expected_protocol(), image_protocol(), inspect_image(), main(), resolve_image() (+1 more)

### Community 255 - "test_composition_floci.py"
Cohesion: 0.19
Nodes (10): _count(), handler(), _items(), _settings(), test_a_filled_copy_of_env_example_starts_a_worker(), test_a_signed_webhook_is_one_dynamodb_transaction(), test_the_worker_app_enters_and_exits_cleanly_against_floci(), test_the_worker_refuses_to_start_on_a_missing_checkpoint_table() (+2 more)

### Community 256 - "test_issue_targets.py"
Cohesion: 0.17
Nodes (10): StoryBrowserTarget, with_browser_targets(), story(), test_a_documentation_link_in_the_environment_field_is_not_a_target(), test_a_url_in_the_environment_field_is_a_target(), test_an_ordinary_international_name_is_still_accepted(), test_every_issue_type_keeps_its_environment_field(), test_targets_of_both_fields_are_merged_and_deduplicated() (+2 more)

### Community 257 - "test_private_policy.py"
Cohesion: 0.20
Nodes (14): judged(), parse_policy(), policy_for(), test_a_named_host_cannot_move_to_other_private_addresses_during_the_session(), test_a_target_of_the_issue_may_resolve_to_any_private_form(), test_a_target_that_also_resolves_publicly_may_not_reach_private_addresses(), test_an_http_target_may_upgrade_to_https_but_not_the_reverse(), test_authorisation_is_for_the_host_and_port_only() (+6 more)

### Community 258 - "Advanced: the default is fine"
Cohesion: 0.12
Nodes (14): Advanced: the default is fine, Agent loop semantics, Budgets and limits, Common (all processes), GitHub, Jira REST, Lambda webhook intake, Model provider and Deep Agent (+6 more)

### Community 259 - "with"
Cohesion: 0.15
Nodes (17): GITHUB_TOKEN, IMAGE_PIN_SOURCE, steps, env, id, if, name, run (+9 more)

### Community 260 - "with"
Cohesion: 0.15
Nodes (17): GITHUB_TOKEN, IMAGE_PIN_SOURCE, steps, env, id, if, name, run (+9 more)

### Community 261 - "with"
Cohesion: 0.15
Nodes (17): GITHUB_TOKEN, IMAGE_PIN_SOURCE, steps, env, id, if, name, run (+9 more)

### Community 262 - "floci"
Cohesion: 0.12
Nodes (16): name, name, FLOCI_SERVICES_DOCKER_NETWORK, FLOCI_SERVICES_UI_ENABLED, container_name, environment, networks, ports (+8 more)

### Community 263 - "test_checkpoint_expiry.py"
Cohesion: 0.21
Nodes (8): FakeGraph, paused_rig(), resume_job(), test_a_successful_resume_posts_no_failure_report(), test_an_attempt_waiting_at_a_gate_can_fail(), test_an_expired_checkpoint_is_reported_to_jira_exactly_once(), test_the_cost_report_sees_the_expired_attempt_as_failed(), around()

### Community 264 - "parse_task_options"
Cohesion: 0.27
Nodes (10): parse_task_options(), TaskOptionError, checkboxes(), issue_with(), test_a_value_that_is_not_an_option_list_is_refused(), test_an_unknown_label_is_a_typed_refusal(), test_missing_null_or_empty_is_no_option_so_no_tests(), test_the_add_tests_checkbox_is_the_one_option() (+2 more)

### Community 265 - "test_settings_docs.py"
Cohesion: 0.22
Nodes (13): configuration_rows(), documented_names(), env_name(), example_blocks(), secret_names(), setting_names(), test_env_example_assigns_a_short_list_of_settings_once_each(), test_env_example_offers_the_optional_settings_commented_out() (+5 more)

### Community 266 - "ADR-010: Dynamic dependency provisioning by trusted infrastructure"
Cohesion: 0.12
Nodes (16): ADR-010: Dynamic dependency provisioning by trusted infrastructure, Alternatives, Amendment: manifest discovery (2026-12-04), Behaviour before this ADR (C2), Context, Decision, Hardening and verified behaviour (2026-11-26), Interim change already made (within current C2) (+8 more)

### Community 267 - "Operations runbook: local commands and troubleshooting"
Cohesion: 0.12
Nodes (16): 1. Daily commands, 3. How to read a failed issue, 4. Issue attachments: skipped files and attachment failures, 5. Why the draft PR line can be empty in `run-issue`, 6. Workspace limits and the workspace reaper, 7. Agent loop: repair cycles, budgets and retries, 8. Review revisions (`/revise`, ADR-022), Commit identity (+8 more)

### Community 268 - "S2138: dynamic browser access (architecture)"
Cohesion: 0.12
Nodes (16): 10. Downloads and uploads, 11. Events, 12. Limitations (stated up front), 13. Official documentation checked (and what it changed), 16. Security close-out (read-only browsing and denied host addresses), 18. AWS deployment notes (browser), 1. Goal and non-goals, 20. Combined Python + browser boundary review (policy changes) (+8 more)

### Community 269 - "linux-sandbox-acceptance.yml"
Cohesion: 0.12
Nodes (15): runs-on, timeout-minutes, concurrency, cancel-in-progress, group, defaults, run, jobs (+7 more)

### Community 270 - "test_maven_dependency_toolchain.py"
Cohesion: 0.30
Nodes (10): FakePreparer, repo(), test_a_gradle_only_repository_is_refused_not_ignored(), test_a_plan_that_adds_packages_is_refused(), test_every_maven_project_takes_the_same_discovery_and_bundle_path(), test_only_poms_are_carried_and_byte_for_byte(), test_pom_paths_are_checked_whatever_produced_them(), test_the_request_names_the_exact_poms() (+2 more)

### Community 272 - "AI Code Change Agent: High-Level Design"
Cohesion: 0.13
Nodes (15): 10. Known limitations, 11. Deferred decisions (not implemented), 12. Last verified, 1. Purpose, 2. Scope, 3. System overview, 4. System context, 6.1 Approval gates (+7 more)

### Community 273 - "build_cost_reporter"
Cohesion: 0.13
Nodes (9): Bedrock (staging and production), Bedrock through Floci (local only): provider `bedrock-floci`, Limitations, LLM API usage and cost tracking, Pricing, Provider and model, Reports, Verified run: KAN-7, 2026-11-25 (+1 more)

### Community 274 - "steps"
Cohesion: 0.13
Nodes (15): steps, IMAGE_PIN_SOURCE, REQUIRE_DOCKER, env, if, name, run, uses (+7 more)

### Community 275 - "esm/package.json"
Cohesion: 0.15
Nodes (11): yocto-queue, ms, q, dependencies, ms@2.1.3, yocto-queue@1.1.1, ms, name (+3 more)

### Community 276 - "branch.py"
Cohesion: 0.22
Nodes (8): branch_name(), checked_branch_format(), _fill(), is_delivery_branch(), _valid_ref(), valid_default_branch(), test_a_key_too_long_for_the_limit_is_refused(), test_jira_text_that_is_not_an_issue_key_is_never_put_into_a_name()

### Community 277 - "test_crash_recovery.py"
Cohesion: 0.30
Nodes (8): entries(), recover(), root(), run_worker(), test_a_crash_after_publication_is_reused_after_verification(), test_a_crash_before_publication_leaves_nothing_usable(), test_a_crashed_partial_bundle_never_verifies_as_a_cache_entry(), test_two_worker_processes_prepare_the_same_set_concurrently()

### Community 278 - "._generate"
Cohesion: 0.15
Nodes (3): _bedrock_error(), _generate(), _generate()

### Community 279 - "Getting started: setup and run"
Cohesion: 0.14
Nodes (14): 10. Local POC demo on Floci, 1. Prerequisites, 2. Install and configure, 3. Local AWS (Floci), images and the webhook Lambda, 4. Jira webhook, 5. Choose repositories (no registration), 6. Run the worker, 7. Create an issue (+6 more)

### Community 280 - "test_default_on.py"
Cohesion: 0.19
Nodes (4): settings(), test_a_deployment_that_configured_no_browser_image_starts_without_a_browser(), test_an_issue_without_a_website_never_needs_the_browser_image(), test_the_browser_is_on_by_default()

### Community 282 - "test_a_dead_hook_gets_the_code_and_a_failing_one_is_listed_again"
Cohesion: 0.16
Nodes (9): test_a_dead_hook_gets_the_code_and_a_failing_one_is_listed_again(), refused(), test_a_failing_on_dead_hook_never_escapes(), refused(), on_dead(), refused(), test_a_refusal_the_store_did_not_record_as_dead_runs_no_hook(), refused() (+1 more)

### Community 283 - "test_workflow.py"
Cohesion: 0.33
Nodes (9): approve(), status(), test_a_rejected_plan_ends_the_workflow(), test_a_thread_index_failure_never_fails_the_phase(), test_a_validation_failure_is_repaired_once_with_feedback(), test_an_operator_rejection_at_the_final_gate_names_that_gate(), test_each_agent_run_is_indexed_under_its_attempt(), test_story_to_draft_pull_request_with_two_human_gates() (+1 more)

### Community 284 - "Code graph (Graphify)"
Cohesion: 0.15
Nodes (12): Changing the Graphify version, CI validation (opt-in), Code graph (Graphify), Commands, Limits, Merge conflicts, Normal use, Required check (administrators) (+4 more)

### Community 285 - "redact_sensitive"
Cohesion: 0.19
Nodes (7): redact_sensitive(), _scrub(), test_a_token_in_any_logged_value_is_masked(), test_emits_json_without_secret(), test_every_sensitive_key_family_is_redacted(), test_github_token_and_authorization_log_fields_are_redacted(), test_redacts_sensitive_keys()

### Community 286 - "local/main.tf"
Cohesion: 0.27
Nodes (9): aws_dynamodb_table.local, aws_s3_bucket.artifacts, aws_sqs_queue.jobs, aws_sqs_queue.jobs_dlq, Terraform module: infra/terraform/local, local.dynamodb_tables, local.prefix, provider.aws (+1 more)

### Community 287 - "ts/package.json"
Cohesion: 0.20
Nodes (11): @types/node, typescript, devDependencies, @types/node@22.9.0, typescript@5.6.3, name, private, scripts (+3 more)

### Community 288 - "egress_proxy.py"
Cohesion: 0.30
Nodes (6): decide(), global_addresses(), handle(), log(), main(), pipe()

### Community 289 - "build_attachment_collector"
Cohesion: 0.23
Nodes (7): model_supports_attachments(), build_attachment_collector(), _settings(), test_an_unknown_allowed_type_is_a_configuration_error(), test_disabled_or_without_jira_rest_there_is_no_collector(), test_limits_come_from_settings_and_never_exceed_the_artifact_limit(), test_inference_profile_ids_are_multimodal()

### Community 290 - "host_name_addresses"
Cohesion: 0.18
Nodes (5): host_name_addresses(), HostLookupError, test_a_host_name_that_does_not_exist_is_skipped(), test_an_unanswered_host_name_lookup_is_a_failure_not_an_empty_answer(), lookup()

### Community 291 - "tests/conftest.py"
Cohesion: 0.24
Nodes (6): _isolated_cwd(), _no_real_github_or_jira(), guarded(), guarded_async(), _refuse_vendors(), settings()

### Community 292 - "test_e2e_support.py"
Cohesion: 0.26
Nodes (5): _docker(), ready(), test_a_live_sandbox_is_a_skip_with_a_reason(), test_everything_ready_means_no_skip(), test_missing_prerequisites_are_skips_with_a_reason()

### Community 293 - "test_table_schema.py"
Cohesion: 0.24
Nodes (7): _index_keys(), projections(), schema(), test_both_tables_are_on_demand_standard_class(), test_no_index_projects_all_attributes(), test_terraform_and_bootstrap_enable_the_same_ttl_attributes(), test_terraform_decodes_the_same_schema_files()

### Community 294 - "_approver"
Cohesion: 0.24
Nodes (5): 6.3 Approvals, _actor(), _approver(), ApproverIdentityError, caller_arn()

### Community 295 - "Docker debugging"
Cohesion: 0.18
Nodes (10): AWS CLI against Floci (read-only checks), Compose: status and logs, ctop (live resource use), dive (image layers), Docker debugging, Floci web console, lazydocker (terminal UI), Sandboxes and other worker containers: safe filters (+2 more)

### Community 296 - "AI Code Change Agent"
Cohesion: 0.18
Nodes (11): AI Code Change Agent, Documentation, End-to-end flow, Features, Not built yet, Opt-in and opt-out, Pending testing, Quick start (+3 more)

### Community 299 - "acceptance/test_runner.py"
Cohesion: 0.22
Nodes (4): test_a_timeout_is_exit_124(), test_apply_push_and_vendor_hosts_are_refused(), test_child_processes_see_no_vendor_credentials(), test_terraform_gate_initialises_each_root_without_a_backend_before_validate()

### Community 300 - "test_the_session_cost_summary_runs_before_the_worker_executor_shuts_down"
Cohesion: 0.18
Nodes (3): _ExecutorCostQuery, test_the_session_cost_summary_runs_before_the_worker_executor_shuts_down(), worker_app()

### Community 301 - "test_workspace_limit_failure.py"
Cohesion: 0.25
Nodes (5): small(), test_a_breach_during_implementation_cancels_the_agent_and_fails_the_attempt(), test_a_breach_reported_as_the_plan_finishes_never_yields_a_plan(), test_a_validation_command_over_the_entry_cap_fails_without_a_repair(), test_limit_codes_are_permanent()

### Community 302 - "Automated Jira-to-draft-PR pipeline"
Cohesion: 0.20
Nodes (10): Automated Jira-to-draft-PR pipeline, Automatic policy gates, Configuration (production-like), Failure, retry and idempotency, Flow, Jira reporting, LLM cost, Onboarding a repository (no registration, no redeploy) (+2 more)

### Community 303 - "Node.js execution (JavaScript and TypeScript, npm only)"
Cohesion: 0.20
Nodes (10): Acceptance, Command selection (deterministic, nothing invented), Deferred and known limits, Dependencies: `npm ci --ignore-scripts`, never in the sandbox, Image (Node 24), Node.js execution (JavaScript and TypeScript, npm only), Scope, Security (+2 more)

### Community 304 - "GitHub setup (personal access token)"
Cohesion: 0.20
Nodes (10): Classic tokens, Create the token, Diagnosing GitHub permission errors, GitHub setup (personal access token), Give it to the worker, How the platform uses the token, Limitations, Live authorisation (how a repository becomes allowed) (+2 more)

### Community 305 - "images"
Cohesion: 0.20
Nodes (9): defaultDockerImage, images, architecture, creationDate, description, dockerImage, guestRuntime, imageId (+1 more)

### Community 307 - "cjs/package.json"
Cohesion: 0.22
Nodes (9): dependencies, ms@2.1.3, ms, main, name, private, scripts, lint (+1 more)

### Community 308 - "test_opaque_entries.py"
Cohesion: 0.36
Nodes (5): _plan(), _run(), test_a_plan_test_path_under_an_opaque_entry_fails_before_any_agent_work(), test_a_plan_touching_an_opaque_path_fails_before_any_agent_work(), test_a_repository_with_opaque_entries_is_worked_on_and_reaches_final_approval()

### Community 309 - "Architecture"
Cohesion: 0.22
Nodes (9): Architecture, Attempt states, Components, Components, Flow, Issue attachments, Multi-repository issues and research, State and persistence (+1 more)

### Community 310 - "Python execution and documentation research"
Cohesion: 0.22
Nodes (9): A repository that is already red (baseline attribution), Allowed commands, Dependency preparation (ADR-010), Documentation research (harness side), Execution image, Pytest plugins and validation outcomes, Python execution and documentation research, Sandbox (+1 more)

### Community 311 - "Jira webhook setup"
Cohesion: 0.22
Nodes (9): Jira webhook setup, Local POC demo on Floci, Reporting (optional), Repository declaration in the Summary, Request contract, Responses and duplicate behaviour, Review revisions (`/revise`), Task option: Add tests (optional) (+1 more)

### Community 312 - "scripts/package.json"
Cohesion: 0.28
Nodes (8): bufferutil, esbuild, dependencies, bufferutil@4.0.8, esbuild@0.24.0, name, private, version

### Community 313 - "docker/__init__.py"
Cohesion: 0.28
Nodes (3): test_ordinary_paths_are_not_state_changing(), test_state_changing_paths_are_recognised_after_percent_decoding(), test_the_small_png_chunks_have_fixed_sizes_so_nothing_hides_in_them()

### Community 314 - "compilerOptions"
Cohesion: 0.22
Nodes (8): compilerOptions, module, noEmit, skipLibCheck, strict, target, types, include

### Community 315 - "Deploy ACCA"
Cohesion: 0.25
Nodes (8): 1. Test the whole stack locally on Floci, 2. What you need for AWS, 3. Apply, 4. Set the secrets, 5. Check, 6. Update and destroy, A real run on the local instance (optional; calls Jira, GitHub and a paid model), Deploy ACCA

### Community 316 - "Dynamic dependency provisioning"
Cohesion: 0.25
Nodes (8): Container lifecycle, Dynamic dependency provisioning, Failure codes, Flow, Opaque manifests, Packages that cannot be obtained, Supply chain, When it runs

### Community 317 - "How the project works (end to end)"
Cohesion: 0.25
Nodes (8): Components, How the project works (end to end), Local run from a fresh clone, Multi-repository issue, Optional: investigate a website the issue names, Safety in one place, Single-repository issue, Where to go next

### Community 322 - "test_both_phases_receive_the_validated_attachments_downloaded_once"
Cohesion: 0.33
Nodes (3): _record(), test_both_phases_receive_the_validated_attachments_downloaded_once(), test_without_a_collector_the_story_is_text_only_as_before()

### Community 323 - "AWS deployment readiness"
Cohesion: 0.33
Nodes (6): 1. What is proven locally, 2. Service-to-component map, 3. What a real deployment still needs (needs approval), 4. Floci gaps to remember, AWS deployment readiness, Cost (summary)

### Community 324 - "ADR-015: DynamoDB, SQS and S3 as the application's persistence"
Cohesion: 0.33
Nodes (6): ADR-015: DynamoDB, SQS and S3 as the application's persistence, Bedrock through Floci: canary (2026-11-27, owner-approved), Consequences, Context, Decision, Rejected alternatives

### Community 325 - "floci"
Cohesion: 0.33
Nodes (5): FLOCI_SERVICES_EC2_IMAGE_CATALOG_PATH, environment, volumes, services, floci

### Community 328 - "test_session_deny_args.py"
Cohesion: 0.47
Nodes (3): make(), test_a_hostile_value_stays_one_argument(), test_deny_additions_become_flag_value_pairs()

### Community 329 - "test_check_image_present_reads_the_result_protocol_label"
Cohesion: 0.40
Nodes (3): test_check_image_present_never_pulls(), fake_run(), test_check_image_present_reads_the_result_protocol_label()

### Community 331 - "ADR-012: LLM usage and cost ledger"
Cohesion: 0.40
Nodes (4): ADR-012: LLM usage and cost ledger, Consequences, Context, Decision

### Community 332 - "ADR-014: Floci as the local AWS emulator"
Cohesion: 0.40
Nodes (5): ADR-014: Floci as the local AWS emulator, Consequences, Context, Decision, Rejected alternatives

### Community 333 - "ADR-016: Native Lambda webhook ingress behind an API Gateway HTTP API"
Cohesion: 0.40
Nodes (5): ADR-016: Native Lambda webhook ingress behind an API Gateway HTTP API, Consequences, Context, Decision, Rejected alternatives

### Community 334 - "ADR-017: Jira Story attachments as multimodal agent input"
Cohesion: 0.40
Nodes (5): ADR-017: Jira Story attachments as multimodal agent input, Alternatives rejected, Consequences, Context, Decision

### Community 335 - "ADR-021: Owner-scoped credentials and Jira-field-authoritative repository selection"
Cohesion: 0.40
Nodes (5): ADR-021: Owner-scoped credentials and Jira-field-authoritative repository selection, Consequences, Context, Decision, GitHub App (future, out of scope)

### Community 336 - "ADR-023: The Jira Summary's keywords select repositories through a mapping table"
Cohesion: 0.40
Nodes (5): ADR-023: The Jira Summary's keywords select repositories through a mapping table, Consequences, Context, Decision, Relation to ADR-020

### Community 337 - "ADR-024: Platform-owned test result capture"
Cohesion: 0.40
Nodes (4): ADR-024: Platform-owned test result capture, Consequences, Context, Threat model and what stays open

### Community 338 - "reference_sources.yaml"
Cohesion: 0.50
Nodes (3): allowed_hosts, secondary_hosts, version

### Community 340 - "Architecture documentation"
Cohesion: 0.50
Nodes (4): Architecture documentation, Diagrams, Last verified, Regenerating the diagrams

### Community 341 - "ADR-013-multi-repository-fan-out.md"
Cohesion: 0.50
Nodes (3): ADR-013: Multi-repository Stories by parent/child fan-out, Decision, Rejected alternatives

### Community 342 - "ADR-018: Host-bound browser credentials, a single login POST, screenshots the model can see, browser evidence"
Cohesion: 0.50
Nodes (4): ADR-018: Host-bound browser credentials, a single login POST, screenshots the model can see, browser evidence, Consequences, Context, Decision

### Community 343 - "ADR-019: Live PAT repository resolution"
Cohesion: 0.50
Nodes (4): ADR-019: Live PAT repository resolution, Consequences, Context, Decision

### Community 344 - "ADR-022: Same-PR review revisions triggered by a Jira comment"
Cohesion: 0.50
Nodes (4): ADR-022: Same-PR review revisions triggered by a Jira comment, Consequences, Context, Decision

### Community 347 - "ADR-020: Repository registry removed"
Cohesion: 0.67
Nodes (3): ADR-020: Repository registry removed, Consequences, Context

## Knowledge Gaps
- **17 isolated node(s):** `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_DEFAULT_REGION`, `AWS_REGION`, `AWS_CONFIG_FILE` (+12 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 4398 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **97 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Settings` connect `Settings` to `uuid`, `orchestration/intake.py`, `lambda_handler.py`, `pathlib`, `DependencyRequest`, `test_coding_agent.py`, `typing`, `composition.py`, `test_run_issue.py`, `Coordinator`, `run`, `json`, `ArtifactKind`, `test_pipeline_floci.py`, `dataclasses`, `test_browser_e2e_local.py`, `publish_rig`, `GitHubTokenAuth`, `sandbox.py`, `test_token.py`, `ChangeConflictError`, `usage_store.py`, `ArtifactService`, `datetime`, `ReferenceRefusedError`, `test_operations.py`, `tools.py`, `worker_app`, `test_java_image.py`, `png`, `test_story_and_reporting.py`, `test_maven_dependency_preparer.py`, `cli/mappings.py`, `test_llm_provider.py`, `test_execution_adapters.py`, `test_node_image.py`, `test_agent_integration.py`, `test_jira_webhook_simulator.py`, `env_contract.py`, `pipeline.py`, `test_workspace_reaper_dynamo.py`, `test_portable_paths.py`, `PriceTable`, `operations.py`, `DestinationPolicy`, `unit/test_composition.py`, `require_execution_image`, `safety.py`, `ConfigurationError`, `ManifestError`, `test_resolver_tls.py`, `test_execution_image.py`, `test_settings.py`, `test_slice4_config.py`, `test_browser_release.py`, `test_checkpointer.py`, `test_model_fallback.py`, `test_checkpointer_dynamo.py`, `destinations.py`, `AI Code Change Agent: Low-Level Design`, `GateStatus`, `test_webhook_items.py`, `test_aws_terraform.py`, `InMemoryWebhookRepository`, `test_pipeline.py`, `test_verify_cli.py`, `require_browser_image`, `test_bedrock_proxy.py`, `test_webhook_ingress_policy.py`, `test_composition_floci.py`, `test_private_policy.py`, `Advanced: the default is fine`, `test_settings_docs.py`, `build_cost_reporter`, `test_default_on.py`, `build_attachment_collector`, `tests/conftest.py`, `_approver`, `test_the_session_cost_summary_runs_before_the_worker_executor_shuts_down`, `GitHub setup (personal access token)`, `CallerIdentityError`?**
  _High betweenness centrality (0.027) - this node is a cross-community bridge._
- **Are the 204 inferred relationships involving `Settings` (e.g. with `2.3 Configuration loading` and `Configuration (environment contract)`) actually correct?**
  _`Settings` has 204 INFERRED edges - model-reasoned connections that need verification._
- **What connects `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_DEFAULT_REGION` to the rest of the system?**
  _17 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `hashlib` be split into smaller, more focused modules?**
  _Cohesion score 0.020198209937930797 - nodes in this community are weakly interconnected._
- **Why does `DependencyPolicyError` connect `DependencyPolicyError` to `CodeChangeAttempt`, `DependencyRequest`, `composition.py`, `test_maven_dependency_toolchain.py`, `steps.py`, `pytest`, `test_resolver_tls.py`, `test_dependency_inventory.py`, `make_rig`, `test_java_dependency_bundle_docker.py`, `test_dependency_preparer.py`, `inventory.py`, `test_revision_slots.py`, `DependencyFailureCode`, `test_dependency_bundle_docker.py`, `node.py`, `AttemptStatus`, `test_resolver_tls_docker.py`, `test_dependency_selection.py`, `test_maven_dependency_preparer.py`, `test_maven_project.py`?**
  _High betweenness centrality (0.017) - this node is a cross-community bridge._
- **Are the 16 inferred relationships involving `Table` (e.g. with `DynamoChangeUnitOfWork` and `DynamoJiraReportStore`) actually correct?**
  _`Table` has 16 INFERRED edges - model-reasoned connections that need verification._
- **Should `uuid` be split into smaller, more focused modules?**
  _Cohesion score 0.029161125067730654 - nodes in this community are weakly interconnected._