# Graph Report - ai-code-change-agent

## Corpus Check
- 786 files · ~725,708 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 25 file(s) not represented in the graph (top: (none) 14, .tftpl 3, .example 2)

## Summary
- 16167 nodes · 54895 edges · 445 communities (342 shown, 103 thin omitted)
- Extraction: 84% EXTRACTED · 16% INFERRED · 0% AMBIGUOUS · INFERRED: 8921 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- MemoryChanges
- typing
- CheckKind
- runtime.py
- java_checks.py
- validation/test_runner.py
- stores.py
- CodeChangeAttempt
- test_multirepo.py
- DependencyPolicyError
- Coordinator
- test_coding_agent.py
- hashlib
- FileChange
- test_java_checks.py
- dynamodb/errors.py
- test_pipeline_floci.py
- agent.py
- ListBaseline
- Table
- test_outcome_classification.py
- S3ArtifactStore
- composition.py
- JobFailedError
- ProcessResult
- CheckStatus
- test_workspace_limits.py
- steps.py
- StepResult
- Settings
- Outcome
- test_transient_step_errors.py
- inventory.py
- make_rig
- BaselineError
- targets.py
- revision.py
- CommandPolicy
- test_linux_sandbox_acceptance_script.py
- DockerWorkspaceRuntime
- test_dependency_preparer.py
- test_lambda_handler.py
- deploy_webhook_lambda_floci.py
- change_store.py
- DynamoSqsJobQueue
- StoryContext
- test_login_adapter.py
- node_project.py
- run
- AwsClients
- JiraIssue
- run_launcher
- publisher.py
- keys.py
- test_baseline_reader.py
- ArtifactScope
- test_preflight.py
- test_slice5_security_fixes.py
- test_token.py
- GitHubTokenAuth
- lambda_handler.py
- receive.py
- test_browser_e2e_local.py
- test_dependency_inventory.py
- Decision
- test_session.py
- test_tool_trace.py
- ArtifactService
- usage_store.py
- publish_rig
- AttemptStatus
- DockerSandbox
- test_source_coverage.py
- MetadataVerifier
- test_workflow_browser.py
- test_dead_jobs.py
- test_run_issue.py
- safe_prose
- test_credentials.py
- maven.py
- ResolverEgress
- workflow.py
- test_pytest_env.py
- run_issue.py
- test_operations.py
- ChangeConflictError
- httpx
- attachments.py
- test_browser_e2e_offline.py
- jira/errors.py
- browser/test_evidence.py
- DynamoMultiRepoStore
- usage.py
- fake_github.py
- pytest
- test_execution_adapters.py
- test_lambda_package.py
- Any
- SubprocessRunner
- uuid
- cli.py
- test_java_image.py
- test_maven_dependency_preparer.py
- test_receive_webhook.py
- test_proxy_ready_gate.py
- DependencyFailureCode
- test_revision_slots.py
- CredentialStore
- test_node_image.py
- delivered
- test_llm_provider.py
- Rejection
- BrowserSession
- FakeGitHub
- test_revision_dynamo.py
- LocalFilesystemArtifactStore
- test_dependency_selection.py
- env_contract.py
- test_workspace_reaper.py
- test_queue_stubbed.py
- DestinationPolicy
- test_intake_resolution.py
- aws_lambda_function.webhook
- json_response
- source_coverage.py
- test_worker.py
- org.junit.jupiter.api.Test
- json
- ReferenceRefusedError
- test_slice4_config.py
- test_portable_paths.py
- test_review_fixes.py
- unique_name
- test_proxy.py
- FakeDriver
- test_result_capture_fix_wave2.py
- test_s2125_acceptance_smoke.py
- tools.py
- make_client
- ARCHITECTURE-DECISIONS.md
- pipeline.py
- PriceTable
- unit/test_composition.py
- test_linux_sandbox_workflow.py
- test_execution_image.py
- test_makefile.py
- DurableJiraReporter
- aws_local_test.py
- test_workspace_reaper_dynamo.py
- attachment_files.py
- ManifestError
- require_execution_image
- test_branch_format.py
- test_resolver_tls.py
- test_change_store_dynamo.py
- test_execution_release_candidate.py
- test_reference_hosts.py
- test_blocked_validation.py
- aws/outputs.tf
- costs/report.py
- FakeContext
- test_settings.py
- GateStatus
- ReportState
- test_docker_workspace.py
- test_costs.py
- test_graphify_hook.py
- Architecture decisions (owner-approved 2026-11-25)
- test_checkpointer_dynamo.py
- test_scrubbing_variants.py
- ConfigurationError
- test_pipeline.py
- test_model_fallback.py
- Job
- test_browser_release.py
- execution_references.py
- test_env_scripts.py
- graphify-validation.yml
- test_local_status.py
- test_agent_integration.py
- CliStores
- test_release_manifest.py
- test_release_enforcement.py
- test_delivery_evidence.py
- to_rich_text
- test_resolver_tls_docker.py
- test_revision_webhook.py
- test_repair_cycles.py
- test_delivery_eligibility.py
- environment
- subprocess
- shutil
- Worker
- acca_pytest_launcher.py
- ResumeHandler
- browser-image-release.yml
- node-image-release.yml
- score.py
- test_closeout_regressions.py
- test_stored_target.py
- local_status.py
- map_issue
- test_jira_architecture.py
- test_safety.py
- DynamoDB data model, job model and checkpointer
- dynamodb/__init__.py
- aws/variables.tf
- find_secrets
- PlaywrightDriver
- Page
- test_paths_fs_policy.py
- test_command_policy.py
- test_teardown_shield.py
- _env.sh
- Result
- test_boundaries.py
- .run_once
- Any
- GitHubRequestPolicy
- test_story_and_reporting.py
- test_verify_cli.py
- MemoryQueue
- BrowserSessionError
- JiraOutcomeReporter
- test_reference_search.py
- test_browser_login_redirect_docker.py
- Multi-repository issues
- acceptance/report.py
- AttachmentCollector
- doctor.py
- ChangeStore
- JobQueue
- test_webhook_ingress_policy.py
- test_workspace_limits_docker.py
- Ctx
- test_architecture.py
- test_java_image_release_workflow.py
- test_node_image_release_workflow.py
- test_execution_references.py
- Local end-to-end run: one real Jira issue, one command
- test_jira_attachments.py
- test_login_runner.py
- test_doctor.py
- node.py
- MemoryReportStore
- test_java_image_docker.py
- test_private_policy.py
- test_live_repository_check.py
- test_browser_image_release_workflow.py
- 2.2 Worker (`worker_app`, `composition.py:517-664`)
- worker.tf
- test_sandbox_cleanup.py
- check_execution_image.py
- HttpReferenceFetcher
- publish
- publish
- test_checkpointer.py
- parse_task_options
- ._serve
- test_node_image_docker.py
- test_webhook_items.py
- ADR-010: Dynamic dependency provisioning by trusted infrastructure
- S2138: dynamic browser access (architecture)
- with
- with
- with
- with
- floci
- ._check_login_targets
- CommentJira
- test_settings_docs.py
- Operations runbook: local commands and troubleshooting
- linux-sandbox-acceptance.yml
- CredentialError
- main
- jira_reports.py
- AI Code Change Agent: High-Level Design
- steps
- esm/package.json
- acceptance/test_runner.py
- build_parser
- test_crash_recovery.py
- test_dependency_bundle_docker.py
- test_java_prefetch_script_docker.py
- ._generate
- Getting started: setup and run
- test_table_schema.py
- .login
- Code graph (Graphify)
- redact_sensitive
- Captures
- test_a_file_that_grew_after_its_size_was_checked_is_refused
- test_node_command_policy.py
- Advanced: the default is fine
- local/main.tf
- ts/package.json
- tests/conftest.py
- test_mappings_cli.py
- test_sandbox_docker.py
- TraceRecorder
- test_manifest_generated_output.py
- test_each_job_runs_inside_its_own_job_context
- Docker debugging
- execution-image-release.yml
- java-image-release.yml
- AI Code Change Agent
- build_reference_tools
- Duplex
- _ProcessDuplex
- egress_proxy.py
- test_the_session_cost_summary_runs_before_the_worker_executor_shuts_down
- HangingBeatQueue
- Automated Jira-to-draft-PR pipeline
- Node.js execution (JavaScript and TypeScript, npm only)
- GitHub setup (personal access token)
- images
- scripts/__init__.py
- cjs/package.json
- test_opaque_entries.py
- Architecture
- Java execution (Maven only, JDK 21)
- Python execution and documentation research
- Jira webhook setup
- _Text
- scripts/package.json
- docker/__init__.py
- compilerOptions
- Deploy ACCA
- LLM API usage and cost tracking
- ._scrub
- JavaContainerToolchain
- NodeContainerToolchain
- AGENTS.md
- How the project works (end to end)
- run
- .run
- Handler
- AWS deployment readiness
- floci
- _size
- Handler
- test_session_deny_args.py
- test_check_image_present_reads_the_result_protocol_label
- .pytest_runtest_logreport
- ADR-012: LLM usage and cost ledger
- ADR-014: Floci as the local AWS emulator
- ADR-016: Native Lambda webhook ingress behind an API Gateway HTTP API
- ADR-017: Jira Story attachments as multimodal agent input
- ADR-021: Owner-scoped credentials and Jira-field-authoritative repository selection
- ADR-023: The Jira Summary's keywords select repositories through a mapping table
- ADR-024: Platform-owned test result capture
- test_an_overtaken_last_attempt_resumes_the_recorded_attempt
- reference_sources.yaml
- Architecture documentation
- ADR-013-multi-repository-fan-out.md
- ADR-019: Live PAT repository resolution
- ADR-022: Same-PR review revisions triggered by a Jira comment
- _in_monitor_thread
- FakePullRequests
- ADR-020: Repository registry removed
- provider_override.tf
- aws/.terraform.lock.hcl
- acca-prepare.sh
- webhook-ingress/.terraform.lock.hcl
- Calculator
- TypedJira
- test_a_stale_parent_is_refused_before_any_model_run
- AccaProbeTest.java
- local/.terraform.lock.hcl
- load-secret.sh
- acca.fixture:module-a
- install-uv-macos.sh
- seccomp_profile.NOTICE.md
- sample_service/README.md
- test_a_cancelled_browser_call_is_never_turned_into_a_tool_result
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
9. `CodeChangeAttempt` - 155 edges
10. `CodeChangeSteps` - 153 edges

## Surprising Connections (you probably didn't know these)
- `Decision` --references--> `CodingAgent`  [INFERRED]
  docs/decisions/ADR-012-llm-usage-and-cost-ledger.md → src/ai_code_change_agent/agents/coding/agent.py
- `Browser tools in the agent (S2138 slice 3, security close-out)` --references--> `browser_open()`  [INFERRED]
  docs/SECURITY.md → src/ai_code_change_agent/agents/coding/browser_tools.py
- `8. Security architecture` --references--> `search_docs()`  [INFERRED]
  docs/architecture/HLD.md → src/ai_code_change_agent/agents/coding/tools.py
- `12.1 Fields` --references--> `search_docs()`  [INFERRED]
  docs/architecture/LLD.md → src/ai_code_change_agent/agents/coding/tools.py
- `External integrations` --references--> `search_docs()`  [INFERRED]
  docs/EXTERNAL-INTEGRATIONS.md → src/ai_code_change_agent/agents/coding/tools.py

## Import Cycles
- None detected.

## Communities (445 total, 103 thin omitted)

### Community 0 - "MemoryChanges"
Cohesion: 0.02
Nodes (83): AttemptListing, ChangeUnitOfWork, CodeChangeService, retry_concurrent(), wrapper(), retry_delay(), RetryingService, actor_allowed() (+75 more)

### Community 1 - "typing"
Cohesion: 0.02
Nodes (48): _exact(), wrapper(), _has_exact_case(), ScopedArtifacts, redact_text(), _one_line(), safe_title(), _utc_now() (+40 more)

### Community 2 - "CheckKind"
Cohesion: 0.02
Nodes (110): 7.4.2 Outcomes and aggregation, 7.4.3 Repair eligibility and routing, 7.4.5 Platform test result capture, 7.4.7 Tests are opt-in, 7.8 Execution adapters, Decision, evidence_summary(), validation_detail() (+102 more)

### Community 3 - "runtime.py"
Cohesion: 0.02
Nodes (87): 7.1 Image, 7.2 Agent sandbox (one per phase), 7.3 Workspace baseline (no git clone), 7.4.4 Jira wording, 7.4 Validation, 7.6 Cleanup, 7.7 Workspace limits, meta.json and the reaper, 7. Docker execution (+79 more)

### Community 4 - "java_checks.py"
Cohesion: 0.02
Nodes (92): ApprovedCommand, CommandResult, CommandStatus, install_script_names(), CommandKind, add(), ChecksBlocked, ChecksContext (+84 more)

### Community 5 - "validation/test_runner.py"
Cohesion: 0.03
Nodes (116): 7.4.6 Source coverage, storable_text(), current_claim(), ResultCapture, _ids(), classify(), _first_party_names(), is_pytest() (+108 more)

### Community 6 - "stores.py"
Cohesion: 0.03
Nodes (71): Decision, check_repositories(), repository_mappings(), resolve_declared(), RepositoryAccess, plan_dependencies(), Preflight, preflight_repositories() (+63 more)

### Community 7 - "CodeChangeAttempt"
Cohesion: 0.03
Nodes (35): 6.2 Steps (`orchestration/steps.py`), MultiRepoBrief, load_verified(), sha256_hex(), store_model(), DeliveryManifest, DependencyToolchain, opaque_conflict() (+27 more)

### Community 8 - "test_multirepo.py"
Cohesion: 0.04
Nodes (104): 11.5 Multi-repository parent and child, ChildStatus, ParentStatus, CommentResult, test_children_resumed_after_their_gates_finish_the_parent_once(), declare(), artifact_service(), AttemptChanges (+96 more)

### Community 9 - "DependencyPolicyError"
Cohesion: 0.03
Nodes (77): inventory_summary(), DirEntry, _agreeing(), _apply_constraints(), CategorizedDependencies, _check_lock_source(), _dir_entry(), _discover() (+69 more)

### Community 10 - "Coordinator"
Cohesion: 0.03
Nodes (33): 3.3 Intake job (`code_change.intake`), 3.4 Repository resolution (live, PAT-authorised; no model), 3. Jira intake, _blocked_report(), ChildContext, Coordinator, MultiRepoBlockedError, parent_report_id() (+25 more)

### Community 11 - "test_coding_agent.py"
Cohesion: 0.05
Nodes (75): main(), AgentRunError, CodingAgent, AgentPhase, CodingAgentConfig, StoryAttachment, _transient(), transient_cause() (+67 more)

### Community 12 - "hashlib"
Cohesion: 0.04
Nodes (24): DependencyBundle, LockedPackage, NodeProjectFiles, DependencyRequest, DockerDependencyPreparer, _freeze(), _remove(), ResolverEgressPort (+16 more)

### Community 13 - "FileChange"
Cohesion: 0.05
Nodes (91): Platform test result capture (ADR-024), ChangeOp, FileChange, _names_changed_file(), ChangesetDocument, test_profile_commands_run_in_the_container_and_see_host_side_edits(), _docker(), docker_ready() (+83 more)

### Community 14 - "test_java_checks.py"
Cohesion: 0.06
Nodes (99): class_source_path(), ClassCounts, _count(), _invalid(), _read_suite(), summarise(), _Totals, Answer (+91 more)

### Community 15 - "dynamodb/errors.py"
Cohesion: 0.03
Nodes (34): 4.1 Tables, 4.2 Index usage, 4.4 Conditional writes, `row_version` and transactions, 4.5 Idempotency guards, 4.6 Transactional outbox, 4.8 TTL and retention, 4. Persistence, Classified (+26 more)

### Community 16 - "test_pipeline_floci.py"
Cohesion: 0.04
Nodes (59): build_change_service(), install(), Tally, docker(), Resources, KillOnFirstCall, main(), all_s3_objects() (+51 more)

### Community 17 - "agent.py"
Cohesion: 0.03
Nodes (43): _part_size(), request_bytes(), request_size(), task_message(), count_tokens(), media_block(), summarization_token_counter(), document_name() (+35 more)

### Community 18 - "ListBaseline"
Cohesion: 0.04
Nodes (79): claimed(), JobClaim, WorkspaceStatus, ContainerLimits, test_a_bundled_plugin_runs_async_tests_in_validation_and_the_sandbox(), baseline(), created(), ListBaseline (+71 more)

### Community 19 - "Table"
Cohesion: 0.05
Nodes (68): _system_random(), Table, _empty_bucket(), resources(), pytest_collection_modifyitems(), acli(), cli(), cli_env() (+60 more)

### Community 20 - "test_outcome_classification.py"
Cohesion: 0.05
Nodes (87): RepositoryProfile, ValidationEngine, change_limits(), make_runtime(), test_a_test_command_that_is_not_pytest_is_blocked(), _artifacts(), classify_captured(), classify_run() (+79 more)

### Community 21 - "S3ArtifactStore"
Cohesion: 0.04
Nodes (43): ArtifactError, ArtifactIntegrityError, ArtifactNotFoundError, ArtifactRedactionError, ArtifactStorageError, ArtifactTooLargeError, decode_meta(), encode_meta() (+35 more)

### Community 22 - "composition.py"
Cohesion: 0.04
Nodes (58): 9. Durable Jira reporting, Bedrock through Floci (local only): provider `bedrock-floci`, model_supports_attachments(), DependencyPreparer, PythonDependencyToolchain, DeliveryPublisher, DeliveryPublishers, JobLeaseReader (+50 more)

### Community 23 - "JobFailedError"
Cohesion: 0.05
Nodes (50): JobFailedError, IntakeHandler, test_a_refused_intake_leaves_the_request_item_blocked(), annotations(), live_resolver(), mappings_of(), RepositoryJira, selected() (+42 more)

### Community 24 - "ProcessResult"
Cohesion: 0.06
Nodes (75): ProcessResult, captured(), answer(), focus(), honest_response(), _launcher(), launcher_module(), payload() (+67 more)

### Community 25 - "CheckStatus"
Cohesion: 0.09
Nodes (83): CheckStatus, FakeRunner, _answer(), test_a_base_run_without_a_verdict_is_blocked_never_passed_or_failed(), test_a_base_tree_that_cannot_be_restored_is_blocked(), broken(), test_a_green_script_never_runs_on_the_base(), test_a_reset_that_leaves_the_tree_different_from_the_base_is_blocked_not_run() (+75 more)

### Community 26 - "test_workspace_limits.py"
Cohesion: 0.04
Nodes (47): evaluate(), _key(), LimitBreach, measure(), _SpaceArbiter, WorkspaceMonitor, WorkspaceQuota, TreeUsage (+39 more)

### Community 27 - "steps.py"
Cohesion: 0.03
Nodes (58): Future worker deployment (proposed, not implemented), canonical_json(), StoredArtifact, commit_message(), build_pull_request(), _option_labels(), pull_request_title(), _result() (+50 more)

### Community 28 - "StepResult"
Cohesion: 0.05
Nodes (38): ADR-015: DynamoDB, SQS and S3 as the application's persistence, Bedrock through Floci: canary (2026-11-27, owner-approved), Consequences, Context, Decision, Rejected alternatives, build_graph(), Nodes (+30 more)

### Community 29 - "Settings"
Cohesion: 0.04
Nodes (25): _host(), open_change_service(), _load_settings(), _create_checkout_storage_parent(), _local_endpoint(), repository_root(), resolve_path_setting(), Settings (+17 more)

### Community 30 - "Outcome"
Cohesion: 0.06
Nodes (51): 3.2 Dedupe and enqueue (one transaction), revision_id_for(), CommentRef, DeliveryIdReused, Outcome, PersistenceError, ProcessingStatus, ReceivedDelivery (+43 more)

### Community 31 - "test_transient_step_errors.py"
Cohesion: 0.04
Nodes (53): 6.2 Refusal, retry and failure paths, 5.4 Retries and failure, JobRetryableError, DeliveryOutcomeUnknownError, FailureReportError, TransientStepError, recovery_for(), RetryQueue (+45 more)

### Community 32 - "inventory.py"
Cohesion: 0.05
Nodes (32): compact_inventory(), head(), ExcludedPath, _Facts, failed_inventory(), InventoryNotice, InventoryReader, _join() (+24 more)

### Community 33 - "make_rig"
Cohesion: 0.06
Nodes (62): ArtifactKind, FakeReporter, make_rig(), _record(), test_both_phases_receive_the_validated_attachments_downloaded_once(), test_without_a_collector_the_story_is_text_only_as_before(), _container(), durable() (+54 more)

### Community 34 - "BaselineError"
Cohesion: 0.06
Nodes (32): BaselineReaders, opaque_reason(), OpaqueEntry, ProviderRepository, RepositoryBaselineReader, VerifiedBaseline, BaselineError, BaselineFile (+24 more)

### Community 35 - "targets.py"
Cohesion: 0.05
Nodes (74): Optional: investigate a website the issue names, 15. Slice 3: agent tools, Story targets and worker wiring (implemented), 20. Combined Python + browser boundary review (policy changes), 7. Agent tools (smallest surface), allowed_origins(), build_browser_tools(), browser_click(), browser_console() (+66 more)

### Community 36 - "revision.py"
Cohesion: 0.05
Nodes (17): 6.2.1 Review revision job (`code_change.revise`, ADR-022), PullRequestReader, RevisionConflictError, RevisionStore, can_transition(), newest_delivered(), predecessors(), Revision (+9 more)

### Community 37 - "CommandPolicy"
Cohesion: 0.04
Nodes (50): CommandPolicy, bad(), CommandRule, _rule(), ToolchainPolicy, Finding, CommandSpec, Indexing (+42 more)

### Community 38 - "test_linux_sandbox_acceptance_script.py"
Cohesion: 0.06
Nodes (62): 7.8.1 Sandbox acceptance and execution image identity, _docker(), engine_facts(), fingerprint(), genuineness_reasons(), image_identity(), main(), _options() (+54 more)

### Community 39 - "DockerWorkspaceRuntime"
Cohesion: 0.05
Nodes (19): WorkspaceRuntimeError, Clock, decide(), Evidence, OwnershipReader, OwnerState, quarantine_removable(), ReapDecision (+11 more)

### Community 40 - "test_dependency_preparer.py"
Cohesion: 0.06
Nodes (56): WheelVerification, PublishedVerifier, StaticEgress, test_every_dependency_container_shares_the_limits_including_the_ca_reader(), test_resolver_and_installer_carry_cpu_nofile_and_fsize_limits(), test_the_dependency_containers_run_by_the_image_id_they_were_keyed_under(), test_the_installer_may_write_files_larger_than_the_wheel_download_cap(), value_after() (+48 more)

### Community 41 - "test_lambda_handler.py"
Cohesion: 0.09
Nodes (67): reset(), http_api_event(), body_bytes(), headers(), payload(), InMemoryWebhookRepository, call(), error_code() (+59 more)

### Community 42 - "deploy_webhook_lambda_floci.py"
Cohesion: 0.05
Nodes (45): _code(), delete(), deploy(), DeployError, _ensure_api(), _ensure_function(), _ensure_role(), find_api_ids() (+37 more)

### Community 43 - "change_store.py"
Cohesion: 0.06
Nodes (32): _approval(), _attempt(), DynamoChangeStore, _encode_target(), _listing(), _opt_int(), _opt_str(), _opt_uuid() (+24 more)

### Community 44 - "DynamoSqsJobQueue"
Cohesion: 0.06
Nodes (23): JobStatus, encode_timestamp(), new_job(), NewJob, _code(), _Duplicate, DynamoSqsJobQueue, _ids() (+15 more)

### Community 45 - "StoryContext"
Cohesion: 0.05
Nodes (50): Revision slots (2026-12-08), Do the role and description reach the agent?, Review revisions (ADR-022), _single_agent_profile(), _without(), StoryAttachmentNote, StoryContext, _attachments_text() (+42 more)

### Community 46 - "test_login_adapter.py"
Cohesion: 0.08
Nodes (64): BrowserEvidenceContext, BrowserToolError, b64(), BrokenArtifacts, corrupted(), FakeSession, new_scope(), opened() (+56 more)

### Community 47 - "node_project.py"
Cohesion: 0.06
Nodes (55): _names(), _bound(), _check_engines(), detect_node_project(), has_check_script(), _json_object(), _lower(), _names() (+47 more)

### Community 48 - "run"
Cohesion: 0.07
Nodes (67): FakePort, good_capture(), make(), make_open(), run(), test_a_click_that_leaves_the_story_site_blocks_reading_until_reopened(), test_a_failed_login_is_reported_and_attempts_are_limited(), test_a_failed_navigation_leaves_the_page_untrusted() (+59 more)

### Community 49 - "AwsClients"
Cohesion: 0.05
Nodes (31): 15. Known code findings, 8.2 Flows, AWS services (DynamoDB, SQS, S3), build_artifact_service(), build_job_queue(), build_usage_store(), require_tables(), app_table() (+23 more)

### Community 50 - "JiraIssue"
Cohesion: 0.05
Nodes (30): JiraAttachment, JiraComment, JiraCommentList, JiraCustomField, JiraIssue, JiraProject, JiraRichText, JiraUser (+22 more)

### Community 51 - "run_launcher"
Cohesion: 0.07
Nodes (61): id_hashes(), LauncherRun, node_hash(), run_launcher(), frame_of(), test_a_collect_only_configuration_executes_nothing(), test_a_fabricated_summary_after_the_session_is_ignored(), test_a_hookwrapper_rewriting_reports_is_a_known_forgery() (+53 more)

### Community 52 - "publisher.py"
Cohesion: 0.07
Nodes (28): 8. GitHub integration, DeliveryError, DeliveryReceipt, DeliveryRequest, DeliveryStep, PullRequestState, tree_hash(), blob_sha() (+20 more)

### Community 53 - "keys.py"
Cohesion: 0.07
Nodes (50): 4.3 Entities and key patterns, DynamoJiraReportStore, _record(), _Refused, active_attempt_guard(), agent_thread(), approval(), approval_prefix() (+42 more)

### Community 54 - "test_baseline_reader.py"
Cohesion: 0.08
Nodes (60): blob_bytes(), commit(), git(), reader_rig(), ReaderRig, add_member(), run(), copy_all() (+52 more)

### Community 55 - "ArtifactScope"
Cohesion: 0.06
Nodes (11): ArtifactMeta, ArtifactScope, ArtifactStore, _prefix(), S3Backdoor, TestS3StoreContract, ArtifactBackdoor, ArtifactStoreContract (+3 more)

### Community 56 - "test_preflight.py"
Cohesion: 0.05
Nodes (40): _clean_ref(), DeclarationError, declarations_for(), dependency_order(), _match_name(), _parse(), reference_key(), safe_detail() (+32 more)

### Community 57 - "test_slice5_security_fixes.py"
Cohesion: 0.05
Nodes (47): secret_variants(), test_get_and_head_still_work_while_a_grant_is_open(), driver(), Route, test_console_and_page_errors_are_bounded_and_cleared_by_reading(), test_only_web_schemes_are_let_through(), test_the_browser_is_read_only_no_request_that_changes_state_leaves_it(), test_a_long_encoded_form_cut_at_the_limit_leaves_no_prefix() (+39 more)

### Community 58 - "test_token.py"
Cohesion: 0.05
Nodes (31): _document(), run_github(), _text(), _verify(), SubprocessSpawner, GitHubAuthError, rate_limited(), valid_token() (+23 more)

### Community 59 - "GitHubTokenAuth"
Cohesion: 0.05
Nodes (25): ProviderRepositoryState, RepositoryAccessError, _NoToken, GitHubTokenAuth, GitHubRequestBudgetError, http_date_epoch(), job_grants(), _body() (+17 more)

### Community 60 - "lambda_handler.py"
Cohesion: 0.04
Nodes (47): 5. Container and runtime architecture, 10. Artifact storage, 11.1 Request lifecycle, 11.2 Job lifecycle (`JobStatus`), 11.3 Attempt lifecycle (`AttemptStatus`), 11.4 Durable Jira report lifecycle (`ReportState`), 11. State machines, 12.1 Fields (+39 more)

### Community 61 - "receive.py"
Cohesion: 0.06
Nodes (43): 3.1 Webhook verification (Lambda), adf_text(), _Comment, comment_content_sha256(), comment_event(), _CommentAuthor, CommentEvent, _CommentEvent (+35 more)

### Community 62 - "test_browser_e2e_local.py"
Cohesion: 0.09
Nodes (45): tools(), evidence_context(), framed(), non_get(), _nothing_left_behind(), _requirements(), rig_with(), run_agent() (+37 more)

### Community 63 - "test_dependency_inventory.py"
Cohesion: 0.08
Nodes (61): inventory_repository_tree(), _bytes(), _codes(), _config(), _dump(), _excluded(), inventory_dependency_files(), _lock() (+53 more)

### Community 64 - "Decision"
Cohesion: 0.09
Nodes (55): Decision, _aica(), aica_before(), _check(), _codes(), _command(), _docker(), docker_ready() (+47 more)

### Community 65 - "test_session.py"
Cohesion: 0.08
Nodes (54): test_a_network_listing_failure_fails_the_session_closed(), test_deeply_nested_runner_output_is_an_invalid_response_not_a_crash(), test_every_docker_network_gateway_and_the_owner_cidrs_reach_the_proxy(), test_more_than_the_inspect_chunk_of_networks_is_covered_and_a_huge_count_fails(), test_session_ids_are_96_bits_and_tmpfs_is_nodev(), test_the_session_passes_only_this_jobs_targets_to_the_proxy_container(), test_a_failed_gateway_helper_is_removed_by_the_cleanup(), test_the_gateway_helper_has_a_name_and_small_limits() (+46 more)

### Community 66 - "test_tool_trace.py"
Cohesion: 0.04
Nodes (31): 6.5 Model providers, 6.7 Tracing, 6. Agent orchestration, Failure policy, Known live-provider limits (not verified live), Multimodal Jira attachments (design), Not in scope, Provider representation (+23 more)

### Community 67 - "ArtifactService"
Cohesion: 0.07
Nodes (44): ArtifactService, prepare_for_storage(), _blobs(), artifacts(), _att(), _Broken, _collector(), _issue() (+36 more)

### Community 68 - "usage_store.py"
Cohesion: 0.06
Nodes (37): AttemptPointers, encode_decimal(), _AlreadyRecorded, _AttemptInfo, _bool(), _cost_text(), DynamoUsageStore, _Joins (+29 more)

### Community 69 - "publish_rig"
Cohesion: 0.08
Nodes (53): DeliveryTarget, Fault, publish_rig(), test_an_open_pull_request_at_another_commit_is_never_taken_over(), test_the_default_branch_is_never_written_even_if_it_looks_like_ours(), base_request(), NoNetwork, posts() (+45 more)

### Community 70 - "AttemptStatus"
Cohesion: 0.09
Nodes (46): AttemptStatus, Rig, _patch_baseline_files(), _java_rig(), test_a_maven_project_discovers_and_prepares_its_bundle_without_any_task_option(), test_an_unsupported_java_project_is_blocked_before_any_agent_work(), _node_rig(), _plan() (+38 more)

### Community 71 - "DockerSandbox"
Cohesion: 0.05
Nodes (16): Execution adapters (2026-12-09), DockerSandbox, _run_capped(), sandbox_run_argv(), SandboxLimits, SandboxManager, ContainerToolchain, sandbox() (+8 more)

### Community 72 - "test_source_coverage.py"
Cohesion: 0.09
Nodes (51): runs_tests(), answer(), on_run(), run(), run(), run_cli(), coverage(), delete() (+43 more)

### Community 73 - "MetadataVerifier"
Cohesion: 0.06
Nodes (34): 7.5 Dependency provisioning and egress proxy, attested_files(), _https_fetch(), _is_tls_failure(), MetadataVerifier, published_hashes(), trust_context(), fetcher() (+26 more)

### Community 74 - "test_workflow_browser.py"
Cohesion: 0.07
Nodes (41): browser_for_phase(), _target_hosts(), story(), test_a_documentation_link_in_the_environment_field_is_not_a_target(), test_a_url_in_the_environment_field_is_a_target(), test_an_ordinary_international_name_is_still_accepted(), test_every_issue_type_keeps_its_environment_field(), test_targets_of_both_fields_are_merged_and_deduplicated() (+33 more)

### Community 75 - "test_dead_jobs.py"
Cohesion: 0.07
Nodes (32): 5.6 Job kinds, parent_report_dead(), AttemptRecovery, _uuid(), attempt_in(), dead(), durable_intake(), FakeChild (+24 more)

### Community 76 - "test_run_issue.py"
Cohesion: 0.10
Nodes (44): attachment_preview(), check_environment(), preflight(), test_run_issue_preflight_prints_the_live_fix_without_registering(), _adf(), _denied(), _failed(), _Fleet (+36 more)

### Community 77 - "safe_prose"
Cohesion: 0.05
Nodes (38): AttachmentNote, attachment_report_section(), _shown_type(), blocked_by_validation(), blocked_notice(), branch_exists_line(), branch_rejected_line(), clarification_detail() (+30 more)

### Community 78 - "test_credentials.py"
Cohesion: 0.12
Nodes (53): load_credentials(), code_of(), doc(), entry(), load_doc(), test_a_directory_instead_of_a_file_is_refused(), test_a_duplicate_host_inside_one_entry_is_refused(), test_a_fifo_is_not_a_regular_file() (+45 more)

### Community 79 - "maven.py"
Cohesion: 0.07
Nodes (31): decode_inputs(), encode_inputs(), MavenDependencyToolchain, MavenPreparer, project_digest(), MavenProjectFiles, _listing(), _ok() (+23 more)

### Community 80 - "ResolverEgress"
Cohesion: 0.06
Nodes (28): NodeDependencyToolchain, NodePreparer, _reap_dependency_orphans(), egress_hosts(), ResolverEgress, _ok(), prepared(), preparer() (+20 more)

### Community 81 - "workflow.py"
Cohesion: 0.05
Nodes (25): 4.7 Checkpoints and S3 offload, 6.4 The Deep Agent, 9.4 Configuration (approved), Compatibility test, AgentRunUsage, ImplementationPlan, ImplementationReport, PlannedChange (+17 more)

### Community 82 - "test_pytest_env.py"
Cohesion: 0.08
Nodes (37): 7.4.1 Pytest plugins, dependency_args(), pytest_env(), _release(), container_env(), launcher_argv(), PythonContainerToolchain, runs_pytest() (+29 more)

### Community 83 - "run_issue.py"
Cohesion: 0.07
Nodes (39): draft_pr_lines(), final_lines(), monitor(), Plan, recorded_prs(), RecordedPr, run(), _run() (+31 more)

### Community 84 - "test_operations.py"
Cohesion: 0.07
Nodes (30): FakeChanges, FakeQueue, FakeStores, local(), run(), _Sts, test_a_decision_wakes_the_workflow_through_the_dynamodb_job_queue(), test_a_reason_that_is_empty_multi_line_or_too_long_is_refused() (+22 more)

### Community 85 - "ChangeConflictError"
Cohesion: 0.08
Nodes (46): 5.1 Unit of work, ChangeConflictError, ConcurrentModificationError, _attempt_refused(), failure(), count_calls(), item(), test_100_items_commit_and_the_101st_is_refused_before_any_call() (+38 more)

### Community 86 - "httpx"
Cohesion: 0.09
Nodes (40): classify(), GitHubRateLimitedError, _int_header(), requests_left(), response_message(), pat_auth(), test_the_adapter_itself_refuses_dot_segments_without_a_request(), body() (+32 more)

### Community 87 - "attachments.py"
Cohesion: 0.07
Nodes (33): media_tokens(), AttachmentInput, _note(), Budget, Candidate, check_content(), check_metadata(), context_budget_reason() (+25 more)

### Community 88 - "test_browser_e2e_offline.py"
Cohesion: 0.08
Nodes (35): credentials_file(), anthropic_over_fake_http(), image_sha(), passwords(), scope_of(), status(), store(), test_a_cancellation_mid_phase_closes_the_session() (+27 more)

### Community 89 - "jira/errors.py"
Cohesion: 0.08
Nodes (19): run(), JiraAuthenticationError, JiraIntegrationError, JiraInvalidIssueReferenceError, JiraIssueNotFoundError, JiraPermissionError, JiraRateLimitError, JiraResponseError (+11 more)

### Community 90 - "browser/test_evidence.py"
Cohesion: 0.09
Nodes (46): _check_pixel_stream(), _check_png(), _chunk_length_ok(), EvidenceStoreError, safe_page_url(), ScreenshotInvalidError, validate_screenshot_b64(), b64() (+38 more)

### Community 91 - "DynamoMultiRepoStore"
Cohesion: 0.11
Nodes (26): parent(), _child_values(), DynamoMultiRepoStore, _in(), _Refused, all_items(), child(), count_calls() (+18 more)

### Community 92 - "usage.py"
Cohesion: 0.07
Nodes (20): 6.6 Cost ledger and budget, Capture, Persistence and idempotency, BudgetExceededError, BudgetGuard, extract_usage(), _int(), LlmCallRecord (+12 more)

### Community 93 - "fake_github.py"
Cohesion: 0.08
Nodes (31): DeliveryOutcome, commit_identity(), CommitIdentity, later_policy(), _no_sleep(), client(), handle(), PublishRig (+23 more)

### Community 94 - "pytest"
Cohesion: 0.09
Nodes (44): discover_repository_dependencies(), discover_dependencies_from_files(), Colour, test_decimals_are_plain_strings(), test_json_documents_over_300_kb_are_refused_with_a_domain_error(), test_json_is_compact_and_keeps_key_order_and_unicode(), test_malformed_timestamps_are_corrupt(), test_naive_timestamps_are_refused() (+36 more)

### Community 95 - "test_execution_adapters.py"
Cohesion: 0.10
Nodes (34): dependency_preparation(), python_profile(), test_dependencies_that_need_network_are_reported_not_enabled(), bound_tests(), check(), Counting, engine_run(), FakeChecks (+26 more)

### Community 96 - "test_lambda_package.py"
Cohesion: 0.08
Nodes (36): application_files(), archive_contents(), build_package(), check_no_secret_names(), collect_site_files(), _install_dependencies(), main(), module_closure() (+28 more)

### Community 97 - "Any"
Cohesion: 0.06
Nodes (27): issue_status(), main(), _Artifacts, healthy(), _status_stores(), _StatusTable, test_a_running_worker_is_reused(), test_an_unreadable_stored_state_still_prints_the_run_result() (+19 more)

### Community 98 - "SubprocessRunner"
Cohesion: 0.11
Nodes (39): SubprocessRunner, _docker_run(), inspect(), _java_sandbox(), mounts(), networks(), _node_sandbox(), test_a_browser_failure_leaves_nothing_of_either_runtime_behind() (+31 more)

### Community 99 - "uuid"
Cohesion: 0.12
Nodes (36): Flow, encrypted_pdf(), pdf(), png_of_size(), artifacts(), att(), collector(), issue() (+28 more)

### Community 100 - "cli.py"
Cohesion: 0.09
Nodes (29): build_event(), check_story(), describe_response(), fetch_issue(), main(), printable(), RefusedError, require_loopback() (+21 more)

### Community 101 - "test_java_image.py"
Cohesion: 0.08
Nodes (38): _image(), _dockerfile(), _inspect(), _manifests(), Probe, _prod(), _s(), _start() (+30 more)

### Community 102 - "test_maven_dependency_preparer.py"
Cohesion: 0.10
Nodes (38): project_request(), project_request(), classify_maven_failure(), maven_settings_xml(), mounts(), run(), FakeDocker, preparer() (+30 more)

### Community 103 - "test_receive_webhook.py"
Cohesion: 0.09
Nodes (37): RejectionCode, VerificationResult, build_webhook_service(), JiraCloudSignatureVerifier, sign(), make(), reject_code(), test_content_type_must_be_json() (+29 more)

### Community 104 - "test_proxy_ready_gate.py"
Cohesion: 0.08
Nodes (26): BrowserProxy, host_name_addresses(), HostAddresses, HostLookupError, main(), fake_dns(), make(), failing() (+18 more)

### Community 105 - "DependencyFailureCode"
Cohesion: 0.10
Nodes (41): Container lifecycle, Dynamic dependency provisioning, Failure codes, Flow, Opaque manifests, Packages that cannot be obtained, Supply chain, When it runs (+33 more)

### Community 106 - "test_revision_slots.py"
Cohesion: 0.09
Nodes (37): before_start(), start(), _crash_naming_the_attempt(), _overlapped(), _set(), test_a_change_before_the_agent_starts_runs_no_model_and_spends_no_slot(), test_a_crash_before_the_record_names_its_attempt_adopts_that_attempt(), crash() (+29 more)

### Community 107 - "CredentialStore"
Cohesion: 0.07
Nodes (16): 17. Slice 4: credentials, screenshots the model can see, browser evidence (implemented), Credential, CredentialStore, BrowserEvidenceSink, StoredEvidence, ValidatedScreenshot, LoginAttempts, SessionPort (+8 more)

### Community 108 - "test_node_image.py"
Cohesion: 0.08
Nodes (34): _dockerfile(), _fresh_manifest_cache(), _inspect(), _manifests(), Probe, _prod(), _s(), _start() (+26 more)

### Community 109 - "delivered"
Cohesion: 0.10
Nodes (40): delivered(), paused_at_final(), test_a_blocked_revision_leaves_the_pull_request_untouched_and_spends_no_repair(), test_a_closed_or_merged_pull_request_is_refused(), test_a_comment_whose_author_differs_from_the_signed_event_is_refused(), test_a_crash_after_the_attempt_started_resumes_it_and_never_starts_another(), test_a_dead_job_after_the_attempt_started_ends_and_reports_it(), test_a_deleted_or_invisible_comment_is_refused() (+32 more)

### Community 110 - "test_llm_provider.py"
Cohesion: 0.09
Nodes (33): require_worker_environment(), _build(), build_chat_model(), _floci_bedrock(), bedrock(), floci_bedrock(), s(), test_an_empty_bedrock_endpoint_means_real_bedrock() (+25 more)

### Community 111 - "Rejection"
Cohesion: 0.10
Nodes (40): Rejection, gif(), _cand(), _cand(), _check(), _limits(), test_8000_pixels_per_side_is_the_inclusive_limit(), test_a_truncated_or_pointerless_pdf_is_corrupt() (+32 more)

### Community 112 - "BrowserSession"
Cohesion: 0.16
Nodes (39): BrowserCommandError, BrowserSession, connect_via_proxy(), exec_in(), _hits(), _login(), proxy_log(), test_a_browser_crash_is_reported_and_cleaned_up() (+31 more)

### Community 113 - "FakeGitHub"
Cohesion: 0.10
Nodes (6): forward_head(), is_upgrade(), Request, FakeGitHub, _connect(), _timeout()

### Community 114 - "test_revision_dynamo.py"
Cohesion: 0.10
Nodes (26): DynamoRevisionStore, _opt_str(), _refused(), _Refused, revision_from_item(), _slot_taken(), _SlotRefused, _SlotTaken (+18 more)

### Community 115 - "LocalFilesystemArtifactStore"
Cohesion: 0.08
Nodes (19): LocalFilesystemArtifactStore, _private_dir(), _write_new(), artifacts(), artifacts(), backdoor(), files_of(), FilesystemBackdoor (+11 more)

### Community 116 - "test_dependency_selection.py"
Cohesion: 0.11
Nodes (42): discover(), _names(), _refused(), test_a_conflict_between_requirements_and_pyproject_groups_surfaces(), test_a_dependency_bearing_or_unparseable_setup_cfg_alone_blocks(), test_a_dev_only_requirements_file_keeps_the_pyproject_selection(), test_a_hostile_setup_cfg_line_is_parsed_in_linear_time(), test_a_huge_dotted_key_is_refused_quickly() (+34 more)

### Community 117 - "env_contract.py"
Cohesion: 0.09
Nodes (21): main(), DotenvFile, empty_is_unset_keys(), Entry, _env_name(), EnvFileError, forbidden_when_deployed(), _markers() (+13 more)

### Community 118 - "test_workspace_reaper.py"
Cohesion: 0.12
Nodes (29): LeaseState, Attempts, Clock, Docker, ev(), home(), Ownership, runtime() (+21 more)

### Community 119 - "test_queue_stubbed.py"
Cohesion: 0.14
Nodes (38): serialize_item(), claimed(), _client(), condition_failed(), FixedClock, job_item(), message(), receive() (+30 more)

### Community 120 - "DestinationPolicy"
Cohesion: 0.08
Nodes (24): _browser_policy(), DestinationPolicy, decide(), _policy(), _ports(), Verdict, test_an_owner_denied_host_also_denies_its_subdomains_and_cidrs_are_honoured(), test_the_host_addresses_the_runtime_gives_the_container_are_collected() (+16 more)

### Community 121 - "test_intake_resolution.py"
Cohesion: 0.11
Nodes (27): repo_state(), ScriptedAccess, mapping_item(), live_coordinator(), test_children_follow_dependencies_then_the_declared_order(), test_every_child_carries_the_target_the_live_check_authorised(), test_more_repositories_than_the_limit_are_refused_without_extra_requests(), test_one_bad_reference_fails_the_whole_story_before_any_child() (+19 more)

### Community 122 - "aws_lambda_function.webhook"
Cohesion: 0.09
Nodes (43): aws_apigatewayv2_api.webhook, aws_apigatewayv2_integration.webhook, aws_apigatewayv2_route.jira, aws_apigatewayv2_stage.default, aws_cloudwatch_log_group.function, aws_iam_role_policy.webhook, aws_iam_role_policy.webhook_secret, aws_iam_role.webhook (+35 more)

### Community 123 - "json_response"
Cohesion: 0.11
Nodes (37): adf(), comment_payload(), comments_page(), json_response(), user(), handler(), handler(), handler() (+29 more)

### Community 124 - "source_coverage.py"
Cohesion: 0.08
Nodes (24): _ancestors(), _beside(), classify(), _computed_import(), evaluate(), Evidence, import_targets(), _imports() (+16 more)

### Community 125 - "test_worker.py"
Cohesion: 0.09
Nodes (29): _dead(), job(), _ok(), _retry(), _RetryAfter, _slow(), test_a_claimed_job_is_logged_with_its_attempt_and_never_its_payload(), test_a_jira_rate_limit_carries_its_retry_after_into_the_queue() (+21 more)

### Community 126 - "org.junit.jupiter.api.Test"
Cohesion: 0.06
Nodes (14): Calculator, CalculatorTest, Calculator, CalculatorTest, Calculator, CalculatorTest, Calculator, CalculatorTest (+6 more)

### Community 127 - "json"
Cohesion: 0.08
Nodes (28): _as_list(), _requirements(), approval_delete_statements(), delete_item_permitted(), allowed(), run_prepare(), setting_names(), statements() (+20 more)

### Community 128 - "ReferenceRefusedError"
Cohesion: 0.09
Nodes (28): ReferenceRefusedError, fetcher(), ok(), test_a_configured_redirect_limit_is_honoured(), once(), test_a_configured_url_cap_is_enforced_and_stated_in_the_tool_description(), handler(), test_a_host_resolving_to_public_and_private_addresses_is_refused() (+20 more)

### Community 129 - "test_slice4_config.py"
Cohesion: 0.11
Nodes (29): build_browser_provider(), settings(), test_a_deployment_that_configured_no_browser_image_starts_without_a_browser(), test_an_issue_without_a_website_never_needs_the_browser_image(), test_the_browser_is_on_by_default(), clean_environment(), settings(), test_a_credentials_file_with_wrong_permissions_stops_start_up() (+21 more)

### Community 130 - "test_portable_paths.py"
Cohesion: 0.11
Nodes (32): find_repository_root(), ensure_private_root(), _refuse(), storage_root_diagnostic(), checkout(), make_checkout(), notes(), settings() (+24 more)

### Community 131 - "test_review_fixes.py"
Cohesion: 0.09
Nodes (29): _body_length(), parse_request(), split_authority(), artifacts(), chunk(), crafted_png(), png_code(), post() (+21 more)

### Community 132 - "unique_name"
Cohesion: 0.07
Nodes (23): artifacts(), aws(), bucket(), _docker(), _image(), Proxy, proxy(), read_file() (+15 more)

### Community 133 - "test_proxy.py"
Cohesion: 0.12
Nodes (28): fetch(), get(), make_proxy(), ok(), start_server(), test_a_connect_timeout_is_a_502_not_a_hang(), test_a_long_one_way_download_is_not_cut_by_the_quiet_client_side(), test_a_name_that_resolves_to_infrastructure_is_refused() (+20 more)

### Community 134 - "FakeDriver"
Cohesion: 0.14
Nodes (26): FakeDriver, one(), req(), run(), test_bad_arguments(), test_bad_ids_are_invalid_request_with_null_id(), test_close_ends_the_loop_and_later_requests_are_not_answered(), test_driver_errors_keep_their_code() (+18 more)

### Community 135 - "test_result_capture_fix_wave2.py"
Cohesion: 0.13
Nodes (35): _baseline(), _collect(), _extract(), _partial(), test_a_baseline_with_collection_errors_keeps_the_files_that_collected(), test_a_change_that_repairs_a_collection_error_passes(), test_a_changed_plugin_file_or_an_incomplete_plugin_list_forces_the_check(), test_a_config_file_or_rootdir_that_differs_from_the_baselines_forces_the_check() (+27 more)

### Community 136 - "test_s2125_acceptance_smoke.py"
Cohesion: 0.06
Nodes (19): 6.3 Approvals, _actor(), _approver(), ApproverIdentityError, caller_arn(), CallerIdentityError, e2e_ready(), skip_reason() (+11 more)

### Community 137 - "tools.py"
Cohesion: 0.09
Nodes (20): render(), build_reference_tool(), fetch_reference(), build_search_tool(), one_line(), safe_code(), safe_media_type(), ReferenceFetcher (+12 more)

### Community 138 - "make_client"
Cohesion: 0.11
Nodes (25): make_client(), _get(), test_backoff_is_capped(), test_connection_error_retried_then_unavailable(), test_logs_never_contain_secrets(), test_malformed_json(), test_non_json_content_type_rejected(), test_non_object_json_rejected() (+17 more)

### Community 140 - "pipeline.py"
Cohesion: 0.12
Nodes (21): AcceptanceCommandError, AcceptanceError, CommandResult, GitInfo, _cases(), CommandRunner, _commands(), _configured() (+13 more)

### Community 141 - "PriceTable"
Cohesion: 0.09
Nodes (16): bedrock_base_model(), CallCost, _from_doc(), ModelPricing, PriceTable, Rates, _rates(), TokenUsage (+8 more)

### Community 142 - "unit/test_composition.py"
Cohesion: 0.09
Nodes (19): describe(), floci_settings(), stub_tables(), test_a_failing_workspace_reaper_does_not_abort_worker_startup(), test_intake_builds_the_dynamodb_webhook_repository_and_no_sqs_or_s3_client(), test_startup_warns_when_automatic_mode_cannot_approve_final(), test_the_jira_reader_fetches_the_task_options_field_when_configured(), test_the_resume_handler_reports_through_the_cleanup_step_and_knows_the_coordinator() (+11 more)

### Community 143 - "test_linux_sandbox_workflow.py"
Cohesion: 0.06
Nodes (19): test_compose_pins_the_console_to_loopback(), _steps(), test_checkout_does_not_keep_the_token(), test_every_third_party_action_is_pinned_to_a_full_commit_sha(), test_exactly_one_published_digest_is_required(), test_it_deploys_nothing_approves_nothing_and_writes_to_no_repository(), test_it_runs_the_existing_harness_unchanged_and_requires_linux(), test_the_evidence_is_kept_even_when_a_step_fails() (+11 more)

### Community 144 - "test_execution_image.py"
Cohesion: 0.10
Nodes (25): _dockerfile(), FakeDocker, LabelledDocker, launcher_protocol(), _run(), _settings(), test_an_image_built_before_the_result_protocol_is_outdated_and_rebuilt(), test_an_image_with_the_current_protocol_is_present_and_not_rebuilt() (+17 more)

### Community 145 - "test_makefile.py"
Cohesion: 0.13
Nodes (30): _cli(), _parsed(), _phony(), _recipe(), _repo_make(), _targets(), test_acceptance_cleans_up_on_any_exit(), test_approval_key_prints_a_new_key_and_writes_nothing() (+22 more)

### Community 146 - "DurableJiraReporter"
Cohesion: 0.08
Nodes (4): 5.7 Dead hooks and maintenance, DurableJiraReporter, JiraReportStore, _Missing

### Community 147 - "aws_local_test.py"
Cohesion: 0.11
Nodes (18): check(), check_instance(), check_resources(), check_sandbox(), check_webhook_to_worker(), post(), check_worker(), Instance (+10 more)

### Community 148 - "test_workspace_reaper_dynamo.py"
Cohesion: 0.10
Nodes (15): JobLease, AttemptGetter, AttemptStatusReader, ServiceAttemptStatus, StoreOwnershipReader, now(), test_a_completed_job_removes_and_an_unreadable_state_skips(), test_a_lease_held_by_another_worker_is_kept() (+7 more)

### Community 149 - "attachment_files.py"
Cohesion: 0.07
Nodes (19): jpeg(), objstm_pdf(), webp(), zip_bomb_pdf(), _attachment(), _blocks(), _model(), test_a_pdf_reaches_the_model_unsummarised_on_every_turn() (+11 more)

### Community 150 - "ManifestError"
Cohesion: 0.08
Nodes (20): _java_release_manifest(), _node_release_manifest(), _release_manifest(), _require_release_identity(), _ImageManifest, JavaReleaseManifest, _load(), load_java_release_manifest() (+12 more)

### Community 151 - "require_execution_image"
Cohesion: 0.09
Nodes (22): require_execution_image(), _has_digest(), image_identity_state(), _parse(), Docker, _settings(), test_a_different_image_id_is_a_mismatch(), test_a_digest_reference_must_be_among_the_local_image_repo_digests() (+14 more)

### Community 152 - "test_branch_format.py"
Cohesion: 0.11
Nodes (26): branch_name(), checked_branch_format(), _fill(), is_delivery_branch(), _valid_ref(), valid_default_branch(), name(), settings() (+18 more)

### Community 153 - "test_resolver_tls.py"
Cohesion: 0.12
Nodes (26): classify_resolver_failure(), corporate_ca_certificates(), ca_file(), _env(), FakeDocker, _mounts(), _pem_certificate(), _preparer() (+18 more)

### Community 154 - "test_change_store_dynamo.py"
Cohesion: 0.13
Nodes (26): attempt_at_plan_approval(), calls(), collection(), seed_request(), service(), StepClock, test_a_base_commit_change_is_refused(), test_a_lost_race_on_the_attempt_is_a_concurrent_modification() (+18 more)

### Community 155 - "test_execution_release_candidate.py"
Cohesion: 0.12
Nodes (25): _browser_runtime(), build_candidate(), CandidateError, _inspect(), main(), _run_chrome(), browser_docker(), docker() (+17 more)

### Community 156 - "test_reference_hosts.py"
Cohesion: 0.12
Nodes (29): _hosts(), load_reference_sources(), ReferenceSources, hop(), _public(), site(), handler(), test_a_chain_of_listed_hosts_is_followed() (+21 more)

### Community 157 - "test_blocked_validation.py"
Cohesion: 0.13
Nodes (21): assert_blocked_without_delivery(), bad(), FailingAfterImplementation, implement(), kinds(), on_test(), rig_with(), run() (+13 more)

### Community 158 - "aws/outputs.tf"
Cohesion: 0.10
Nodes (32): aws_cloudwatch_log_group.worker, aws_cloudwatch_metric_alarm.jobs_dlq, aws_dynamodb_table.this, aws_iam_role_policy.worker, aws_s3_bucket_lifecycle_configuration.this, aws_s3_bucket_public_access_block.this, aws_s3_bucket_server_side_encryption_configuration.this, aws_s3_bucket.this (+24 more)

### Community 159 - "costs/report.py"
Cohesion: 0.11
Nodes (18): CostQuery, CostRow, _line(), session_summary(), task_report(), Totals, totals(), build_coordinator() (+10 more)

### Community 160 - "FakeContext"
Cohesion: 0.07
Nodes (7): FakeBrowser, FakeContext, _Loc, _LoginPage, __aenter__(), _targets(), test_a_second_submit_url_with_another_or_state_changing_query_is_refused()

### Community 161 - "test_settings.py"
Cohesion: 0.13
Nodes (28): s(), test_a_deployed_worker_or_cli_loads_without_the_webhook_keys(), test_a_shells_aws_variables_never_configure_the_application(), test_aws_defaults_name_the_local_resources(), test_aws_resource_names_are_validated(), test_configured_github_outside_development_and_test_requires_a_manual_final_gate(), test_cost_settings_are_read_from_the_environment(), test_cost_settings_default_to_the_documented_values() (+20 more)

### Community 162 - "GateStatus"
Cohesion: 0.15
Nodes (24): _junit(), _terraform(), decide(), GateSpec, GateStatus, _filled(), _gate(), _replace() (+16 more)

### Community 163 - "ReportState"
Cohesion: 0.12
Nodes (24): marker(), report_text(), ReportState, Rig, test_a_200_posts_once_with_the_marker_and_settles_posted(), test_a_429_waits_retry_after_then_posts_after_checking_for_the_marker(), test_a_comment_by_someone_else_carrying_the_marker_does_not_suppress_the_report(), test_a_failed_lookup_never_posts_blindly() (+16 more)

### Community 164 - "test_docker_workspace.py"
Cohesion: 0.15
Nodes (22): finish(), kill(), _image_missing(), _docker(), docker_ready(), leftovers(), make(), probe() (+14 more)

### Community 165 - "test_costs.py"
Cohesion: 0.14
Nodes (19): AcceptingStore, anthropic_message(), _error_response(), handler(), MemoryQuery, MemoryStore, result(), _scenario() (+11 more)

### Community 166 - "test_graphify_hook.py"
Cohesion: 0.20
Nodes (22): repo(), Repo, runs(), test_added_renamed_and_deleted_files_are_reflected(), test_check_fails_when_graphify_fails(), test_check_passes_when_fresh_and_fails_when_stale(), test_commit_all_flag_includes_the_refreshed_graph(), test_commit_without_source_changes_does_not_rebuild() (+14 more)

### Community 167 - "Architecture decisions (owner-approved 2026-11-25)"
Cohesion: 0.06
Nodes (33): Amendments (2026-11-25, owner-approved), Architecture decisions (owner-approved 2026-11-25), Execution sandbox acceptance (2026-12-09), Java adapter (2026-12-15), Local AWS emulator (2026-11-27), Multi-repository, research and cost guards (2026-11-26), Node.js adapter (2026-12-12), Persistence on DynamoDB, SQS and S3 (2026-11-27) (+25 more)

### Community 168 - "test_checkpointer_dynamo.py"
Cohesion: 0.11
Nodes (11): _blob_graph(), BlobState, _config(), env(), Env, _payload(), test_checkpoints_expire_after_the_configured_retention(), test_floci_enforces_the_dynamodb_item_size_limit() (+3 more)

### Community 169 - "test_scrubbing_variants.py"
Cohesion: 0.10
Nodes (16): Browser, Cdp, Context, encoded_forms(), Log, logged_in_driver(), _new_page(), _noop() (+8 more)

### Community 170 - "ConfigurationError"
Cohesion: 0.09
Nodes (21): Branch names, Configuration (environment contract), Local only: not settings, Repository mapping and the GitHub token, Settings you set, 19. Browser image release identity (implemented; the manifest `release/browser-image.json` is committed), _browser_image(), browser_in_use() (+13 more)

### Community 171 - "test_pipeline.py"
Cohesion: 0.15
Nodes (18): checkbox_state(), document_hashes(), h2_status(), owner_authorization(), test_a_marked_checkbox_is_still_not_granted_by_the_pipeline(), test_a_passing_report_does_not_authorize_anthropic_github_aws_or_h2(), FakeRunner, git_info() (+10 more)

### Community 172 - "test_model_fallback.py"
Cohesion: 0.14
Nodes (19): tool(), build_fallback_model(), answer(), down(), note(), plan_answer(), provider(), respond() (+11 more)

### Community 173 - "Job"
Cohesion: 0.09
Nodes (8): Job, backoff_seconds(), _cancelled_by(), _code(), _lost(), retry_delay_seconds(), Tracker, test_backoff_is_exponential_and_capped()

### Community 174 - "test_browser_release.py"
Cohesion: 0.19
Nodes (23): load_browser_release_manifest(), _fresh_cache(), _image_of(), _manifest(), Probe, _settings(), _start(), test_a_local_image_that_is_not_the_approved_artifact_is_refused() (+15 more)

### Community 175 - "execution_references.py"
Cohesion: 0.14
Nodes (17): _aliases(), _argument(), _checked(), _dotted(), _hides_failure(), _ignored(), _literal(), _may_not_pass() (+9 more)

### Community 176 - "test_env_scripts.py"
Cohesion: 0.23
Nodes (25): assert_no_values(), files(), run(), test_a_file_that_is_not_utf8_is_reported_by_path_only(), test_an_advanced_setting_is_known_and_survives_a_sync(), test_an_empty_required_key_counts_as_missing(), test_an_unclosed_quote_never_turns_value_lines_into_key_names(), test_apply_backs_up_and_rewrites_with_the_example_comments() (+17 more)

### Community 177 - "graphify-validation.yml"
Cohesion: 0.08
Nodes (30): concurrency, cancel-in-progress, group, if, runs-on, steps, timeout-minutes, jobs (+22 more)

### Community 178 - "test_local_status.py"
Cohesion: 0.16
Nodes (20): main(), _client(), _default_queue_name(), _missing(), _outbox_client(), _queue_stub(), _queue_with(), _Stub (+12 more)

### Community 179 - "test_agent_integration.py"
Cohesion: 0.10
Nodes (17): story(), test_a_multi_repository_run_is_told_what_the_other_repositories_are_for(), test_a_single_repository_run_is_told_what_its_repository_is_for(), test_nothing_is_added_without_a_mapping(), build(), captured(), _Session, settings() (+9 more)

### Community 180 - "CliStores"
Cohesion: 0.11
Nodes (12): _changes(), _costs(), _hard_exit(), _jobs(), _line_buffered_output(), _reports(), run(), _Signals (+4 more)

### Community 181 - "test_release_manifest.py"
Cohesion: 0.16
Nodes (20): load_release_manifest(), release_image_state(), Docker, _load(), _state(), test_a_different_image_id_is_a_mismatch(), test_a_missing_image_is_missing_and_other_docker_failures_fail_closed(), test_a_missing_manifest_is_refused() (+12 more)

### Community 182 - "test_release_enforcement.py"
Cohesion: 0.19
Nodes (19): ReleaseManifest, _fresh_manifest_cache(), _manifest(), _no_manifest(), Probe, _prod(), _start(), test_a_local_image_that_is_not_the_approved_artifact_is_refused() (+11 more)

### Community 183 - "test_delivery_evidence.py"
Cohesion: 0.18
Nodes (24): honest(), automatic(), awaiting_final(), kinds(), _legacy(), on_test(), _other_attempt(), _other_changeset() (+16 more)

### Community 184 - "to_rich_text"
Cohesion: 0.17
Nodes (24): _attr(), _blocks(), _children(), _inline(), _list(), _render(), _State, to_rich_text() (+16 more)

### Community 185 - "test_resolver_tls_docker.py"
Cohesion: 0.13
Nodes (15): EgressViaTestNetwork, Index, Pki, _preparer(), RecordingRunner, _request(), _requirements(), _run() (+7 more)

### Community 186 - "test_revision_webhook.py"
Cohesion: 0.18
Nodes (22): adf(), comment_payload(), policy(), send(), story_known(), test_a_comment_event_without_its_issue_or_comment_is_refused(), test_a_comment_in_another_project_is_out_of_scope(), test_a_comment_on_a_story_without_a_request_is_ignored() (+14 more)

### Community 187 - "test_repair_cycles.py"
Cohesion: 0.18
Nodes (21): assert_not_delivered(), automatic(), bad(), kinds(), run(), test_a_change_that_passes_first_time_spends_no_repair_cycle(), test_a_failed_run_still_records_its_usage(), implement() (+13 more)

### Community 188 - "test_delivery_eligibility.py"
Cohesion: 0.21
Nodes (24): _evidence(), passed(), baseline(), refusals(), _runner(), test_a_blocked_source_coverage_check_is_refused_whatever_the_decision(), test_a_legacy_report_is_refused_first_as_missing_evidence(), test_a_legacy_report_without_evidence_is_never_deliverable() (+16 more)

### Community 189 - "environment"
Cohesion: 0.07
Nodes (29): name, FLOCI_DEFAULT_REGION, FLOCI_SERVICES_DOCKER_NETWORK, FLOCI_SERVICES_UI_BIND_ADDRESS, FLOCI_SERVICES_UI_IMAGE, FLOCI_STORAGE_MODE, FLOCI_STORAGE_PERSISTENT_PATH, FLOCI_STORAGE_SERVICES_DYNAMODB_ITEM_LAYOUT (+21 more)

### Community 190 - "subprocess"
Cohesion: 0.09
Nodes (15): docker(), main(), docker_ready(), gh_check(), _docker(), docker_ready(), _requirements(), _docker() (+7 more)

### Community 191 - "shutil"
Cohesion: 0.16
Nodes (17): _delete_bucket(), _delete_queues(), _delete_tables(), _describe(), _queue_attributes(), _run(), _script_env(), _snapshot() (+9 more)

### Community 192 - "Worker"
Cohesion: 0.12
Nodes (10): _correlation_ids(), Worker, test_a_dead_hook_cut_off_by_the_maintenance_budget_counts_as_a_failure(), test_a_handler_that_swallows_the_shutdown_cancel_is_never_completed(), test_one_worker_consumes_several_jobs_and_keeps_no_state_per_job(), bad(), test_run_loop_respects_concurrency_and_stops(), test_shutdown_lets_a_short_job_finish() (+2 more)

### Community 193 - "acca_pytest_launcher.py"
Cohesion: 0.11
Nodes (11): encode_frame(), _fail(), id_hash(), id_key(), ids_digest(), _inside(), main(), node_hash() (+3 more)

### Community 194 - "ResumeHandler"
Cohesion: 0.12
Nodes (14): 6.1 LangGraph workflow graph, ResumeHandler, CheckpointExpiredError, handler(), FakeGraph, paused_rig(), resume_job(), test_a_successful_resume_posts_no_failure_report() (+6 more)

### Community 195 - "browser-image-release.yml"
Cohesion: 0.07
Nodes (28): concurrency, cancel-in-progress, group, defaults, run, BUILDX_NO_DEFAULT_ATTESTATIONS, REFERENCE, jobs (+20 more)

### Community 196 - "node-image-release.yml"
Cohesion: 0.07
Nodes (28): concurrency, cancel-in-progress, group, defaults, run, BUILDX_NO_DEFAULT_ATTESTATIONS, REFERENCE, jobs (+20 more)

### Community 197 - "score.py"
Cohesion: 0.17
Nodes (22): Case, _file_of(), _junit_gate(), parse_junit(), _result(), score_commands(), score_coverage(), score_suite() (+14 more)

### Community 198 - "test_closeout_regressions.py"
Cohesion: 0.09
Nodes (16): test_a_failed_refresh_never_shrinks_the_known_host_addresses(), test_a_longer_word_in_a_path_is_not_a_state_change(), test_a_run_together_action_value_is_refused(), test_a_slow_host_lookup_never_blocks_the_event_loop(), test_control_names_are_matched_as_whole_words_not_word_parts(), test_control_plane_ports_are_denied_by_default(), test_host_addresses_are_looked_up_once_per_refresh_and_kept(), test_more_runtime_host_names_are_denied() (+8 more)

### Community 199 - "test_stored_target.py"
Cohesion: 0.15
Nodes (16): RefusingPublisher, RevocableReader, run(), test_a_branch_pushed_by_an_earlier_delivery_run_is_still_named(), test_a_failure_after_the_branch_was_pushed_names_the_branch(), test_a_failure_before_any_branch_still_says_no_branch_exists(), test_a_grant_revoked_before_publishing_reaches_no_publisher(), test_a_grant_revoked_before_the_baseline_stops_without_a_workspace() (+8 more)

### Community 200 - "local_status.py"
Cohesion: 0.13
Nodes (14): Deployment, ngrok_command(), app_table_name(), _depths(), floci(), idle(), infra(), job_queue_name() (+6 more)

### Community 201 - "map_issue"
Cohesion: 0.15
Nodes (22): _full_jitter(), map_issue(), issue_payload(), test_client_refuses_non_api_paths(), test_custom_field_list_members(), test_default_jitter_is_bounded(), test_non_dict_user_and_project_are_none(), test_absent_custom_field_is_reported() (+14 more)

### Community 202 - "test_jira_architecture.py"
Cohesion: 0.11
Nodes (16): _imports(), test_application_depends_only_inward(), test_domain_has_no_http_or_web_imports(), test_httpx_is_a_runtime_dependency(), test_no_http_route_exposes_jira_rest(), test_no_http_write_calls_in_jira_integration(), test_the_reporter_only_adds_a_comment(), imports() (+8 more)

### Community 203 - "test_safety.py"
Cohesion: 0.18
Nodes (17): credentials_are_dummy(), inspect_safety(), _load(), _git(), _settings(), test_a_clean_loopback_checkout_may_run(), test_a_developer_profile_is_not_the_session_key(), test_a_dirty_tree_is_local_but_not_a_pass() (+9 more)

### Community 204 - "DynamoDB data model, job model and checkpointer"
Cohesion: 0.07
Nodes (27): 10.1 DynamoDB (`docs/services/dynamodb.md` at 2.5.0), 10.2 SQS and S3 (used by the job model and artifact store), 10.3 Bedrock Runtime (`docs/services/bedrock-runtime.md` at 2.5.0), 10.4 Gaps to design and test around, 10. Floci 2.5.0 verification, 11. LLM modes, 12. Where data lives, 13. Cost (+19 more)

### Community 205 - "dynamodb/__init__.py"
Cohesion: 0.12
Nodes (6): DynamoChangeUnitOfWork, Clock, SystemClock, _default_sleep(), _ts(), test_default_sleep_and_clock()

### Community 206 - "aws/variables.tf"
Cohesion: 0.16
Nodes (25): aws_instance.worker, data.aws_ssm_parameter.ubuntu, local.worker_environment, module.webhook, var.ami_id, var.app_env, var.associate_public_ip_address, var.aws_region (+17 more)

### Community 207 - "find_secrets"
Cohesion: 0.10
Nodes (11): find_secrets(), SecretFinding, host_allowed(), normalize_host(), url_refusal(), address_is_public(), _resolve(), _fetchable() (+3 more)

### Community 208 - "PlaywrightDriver"
Cohesion: 0.16
Nodes (4): PlaywrightDriver, RunnerError, test_a_header_value_is_reduced_to_a_plain_code(), test_the_proxy_refusal_headers_become_clear_errors()

### Community 209 - "Page"
Cohesion: 0.16
Nodes (18): fetch(), comment_page_items(), collect_pages(), Page, test_a_page_cannot_flood_the_model_with_a_giant_title_or_url(), test_a_popup_is_closed_but_the_main_page_is_not(), _fetcher(), fetch() (+10 more)

### Community 210 - "test_paths_fs_policy.py"
Cohesion: 0.13
Nodes (15): DirectoryBaseline, base(), test_a_fifo_in_a_tree_never_blocks_a_read_or_a_write(), test_create_never_overwrites_and_modify_needs_an_existing_file(), test_directory_baseline_refuses_symlinks_and_oversize_trees(), test_directory_baseline_streams_files_and_skips_git(), test_manifest_hashes_files_and_fails_closed_on_special_entries(), test_manifest_limits() (+7 more)

### Community 211 - "test_command_policy.py"
Cohesion: 0.14
Nodes (20): check(), test_allowed_commands(), test_bad_cwd(), test_cross_family_executables_are_rejected(), test_cwd_ok(), test_denied_commands(), test_empty_argv(), test_environment_is_allow_listed() (+12 more)

### Community 212 - "test_teardown_shield.py"
Cohesion: 0.15
Nodes (12): drain_teardowns(), tear_down(), _teardown_done(), Runtime, Sandboxes, test_a_second_cancellation_cannot_interrupt_the_teardown(), test_a_teardown_cut_off_by_cancellation_can_be_awaited_before_the_loop_closes(), test_both_steps_run_in_order() (+4 more)

### Community 213 - "_env.sh"
Cohesion: 0.15
Nodes (20): ensure_queue(), queue_attribute(), 10-sqs.sh script, 20-s3.sh script, create_table(), ensure_table(), gsi_layout(), 60-dynamodb.sh script (+12 more)

### Community 214 - "Result"
Cohesion: 0.17
Nodes (8): BrowserDriver, _dispatch(), _error(), _handle(), _line(), _send(), serve(), go()

### Community 215 - "test_boundaries.py"
Cohesion: 0.13
Nodes (16): acceptance_criteria(), Story, story_of(), imports(), story(), test_a_story_without_a_url_is_unchanged(), test_the_agent_package_sees_the_browser_only_through_the_port_and_the_url_rules(), test_the_browser_package_is_confined_to_the_worker_and_the_container() (+8 more)

### Community 216 - ".run_once"
Cohesion: 0.11
Nodes (14): test_a_dead_hook_gets_the_code_and_a_failing_one_is_listed_again(), refused(), test_a_failing_on_dead_hook_never_escapes(), refused(), test_a_hung_heartbeat_times_out_before_the_lease_runs_out_and_records_nothing(), test_a_job_that_ends_dead_runs_its_kind_on_dead_hook_once(), on_dead(), refused() (+6 more)

### Community 217 - "Any"
Cohesion: 0.11
Nodes (4): _changes_state(), log(), _parse_args(), _valid_id()

### Community 218 - "GitHubRequestPolicy"
Cohesion: 0.09
Nodes (3): gate_key(), GitHubRequestPolicy, RateLimit

### Community 219 - "test_story_and_reporting.py"
Cohesion: 0.16
Nodes (15): CommentStatus, ReportOutcome, reporter(), test_a_permanent_comment_failure_is_reported_as_permanent(), test_a_retryable_comment_failure_is_reported_as_failed_not_raised(), test_comment_post_failures_are_classified(), test_comment_post_returns_the_created_comment_id(), test_comment_post_timeout_is_retryable_and_never_retried_inside() (+7 more)

### Community 220 - "test_verify_cli.py"
Cohesion: 0.17
Nodes (12): hub(), run(), settings(), test_a_missing_or_invalid_pat_fails_without_echoing_it(), test_a_next_page_on_another_host_is_refused(), test_a_transport_failure_is_sanitised(), test_an_unparseable_next_link_is_a_typed_failure_without_a_traceback(), test_json_output_is_one_document_without_the_token() (+4 more)

### Community 221 - "MemoryQueue"
Cohesion: 0.11
Nodes (4): BeatScriptQueue, FlakyQueue, MemoryQueue, claim()

### Community 222 - "BrowserSessionError"
Cohesion: 0.13
Nodes (4): BrowserSessionError, _finish(), _ro_mount(), test_runner_stderr_is_logged_as_a_size_never_as_text()

### Community 223 - "JiraOutcomeReporter"
Cohesion: 0.12
Nodes (7): _adf(), _adf_text(), _classify(), JiraOutcomeReporter, _retry_after(), jira_reporter(), test_adf_always_has_a_block_node_even_for_blank_text()

### Community 224 - "test_reference_search.py"
Cohesion: 0.20
Nodes (14): AnthropicDocumentSearch, FakeMessages, provider(), result_block(), test_a_billed_search_error_is_recorded_and_refused_to_the_agent(), test_a_search_error_object_is_refused(), test_official_documentation_ranks_before_registries_and_raw_sources(), test_only_https_urls_on_allowed_hosts_are_returned_with_a_timestamp() (+6 more)

### Community 225 - "test_browser_login_redirect_docker.py"
Cohesion: 0.15
Nodes (12): bodies(), login(), _requirements(), test_a_307_or_308_answer_to_the_login_post_never_repeats_the_password(), test_a_get_redirect_chain_to_a_state_changing_path_never_reaches_it(), test_a_redirect_of_the_login_post_to_a_state_changing_path_is_not_followed(), test_a_second_submit_button_with_a_state_changing_query_makes_it_no_login_form(), test_the_plain_login_still_signs_in_with_exactly_one_post() (+4 more)

### Community 226 - "Multi-repository issues"
Cohesion: 0.09
Nodes (23): Choosing repositories: Summary keywords, Create a multi-repository issue, Cross-repository contracts, Declaration format, Description annotations (optional), Design, Example 1: one repository, Example 2: two independent repositories (+15 more)

### Community 227 - "acceptance/report.py"
Cohesion: 0.17
Nodes (16): GateResult, _block(), _failed(), AcceptanceReport, _actual(), build_report(), _focus(), _gate() (+8 more)

### Community 228 - "AttachmentCollector"
Cohesion: 0.15
Nodes (10): AttachmentBundle, AttachmentCollector, _list(), _records(), _blob_key(), _issue(), Reader, test_a_missing_or_wrong_blob_is_fetched_again_once() (+2 more)

### Community 229 - "doctor.py"
Cohesion: 0.18
Nodes (11): arch_label(), ca_status(), check_docker(), check_uv(), classify_error(), default_run(), find_python(), find_tool() (+3 more)

### Community 232 - "test_webhook_ingress_policy.py"
Cohesion: 0.14
Nodes (13): _actions(), _policy(), _statement(), test_dynamodb_grants_exactly_the_intake_actions_on_the_table_only(), test_dynamodb_is_limited_to_the_intake_partitions(), test_every_partition_intake_touches_matches_a_leading_key_prefix(), test_logs_are_limited_to_the_function_log_group(), test_no_other_service_is_granted() (+5 more)

### Community 233 - "test_workspace_limits_docker.py"
Cohesion: 0.22
Nodes (13): assert_hardened(), Box, box(), _docker(), docker_ready(), inspect(), make(), sandbox() (+5 more)

### Community 234 - "Ctx"
Cohesion: 0.11
Nodes (8): RecordingReporter, Ctx, RevisionAgent, _failing_release(), _refused_start(), start_attempt(), test_a_job_that_dies_between_claim_and_attempt_releases_the_slot(), test_a_refusal_after_the_claim_releases_the_slot()

### Community 235 - "test_architecture.py"
Cohesion: 0.17
Nodes (14): files(), imports(), test_github_adapters_use_rest_only_and_keep_the_token_out_of_urls_and_processes(), test_github_writes_never_merge_force_or_touch_other_verbs(), test_no_redis_and_no_static_allowlist(), test_nothing_imports_a_sql_driver_orm_or_migration_tool(), test_only_the_anthropic_and_bedrock_providers_exist(), test_sdk_imports_are_confined() (+6 more)

### Community 236 - "test_java_image_release_workflow.py"
Cohesion: 0.14
Nodes (16): _steps(), test_checkout_does_not_keep_the_token(), test_every_third_party_action_is_pinned_to_a_full_commit_sha(), test_exactly_one_published_digest_is_required(), test_it_deploys_nothing_approves_nothing_and_writes_to_no_repository(), test_it_runs_the_existing_harness_unchanged_and_requires_linux(), test_only_the_java_image_is_built_tagged_or_pushed(), test_the_evidence_is_kept_even_when_a_step_fails() (+8 more)

### Community 237 - "test_node_image_release_workflow.py"
Cohesion: 0.14
Nodes (16): _steps(), test_checkout_does_not_keep_the_token(), test_every_third_party_action_is_pinned_to_a_full_commit_sha(), test_exactly_one_published_digest_is_required(), test_it_deploys_nothing_approves_nothing_and_writes_to_no_repository(), test_it_runs_the_existing_harness_unchanged_and_requires_linux(), test_only_the_node_image_is_built_tagged_or_pushed(), test_the_evidence_is_kept_even_when_a_step_fails() (+8 more)

### Community 238 - "test_execution_references.py"
Cohesion: 0.20
Nodes (18): check(), run(), test_a_deleted_module_still_loaded_by_name_is_blocked(), test_a_hidden_assertion_or_an_aliased_block_is_not_evidence(), test_a_launch_inside_a_test_that_cannot_pass_is_not_evidence(), test_a_literal_dynamic_reference_links_the_module(), test_a_load_whose_failure_is_expected_or_swallowed_is_not_evidence(), test_a_test_helper_that_runs_the_command_counts() (+10 more)

### Community 239 - "Local end-to-end run: one real Jira issue, one command"
Cohesion: 0.10
Nodes (21): Approval signing key, Approvals, reports and failed jobs, Command reference, Dry run, then the real run, Duplicates, `.env` settings for a real run, Issue Summary, Jira issues, runs and results (+13 more)

### Community 240 - "test_jira_attachments.py"
Cohesion: 0.17
Nodes (11): _att(), _raw(), _reader(), test_attachment_metadata_is_kept_and_urls_are_dropped(), test_download_errors_map_to_jira_errors(), test_download_refuses_a_non_numeric_id_before_any_request(), test_download_timeouts_are_retried_then_raised_as_retryable(), test_download_uses_the_id_path_redirect_false_and_auth() (+3 more)

### Community 241 - "test_login_runner.py"
Cohesion: 0.17
Nodes (12): granted(), post(), PostRoute, test_a_route_decision_that_raises_is_a_refusal_never_a_hang(), test_a_valid_login_reaches_the_driver_with_the_default_timeout(), test_credentials_are_scrubbed_from_every_output_the_page_can_influence(), test_login_arguments_are_validated_and_errors_never_echo_values(), test_no_grant_expired_grant_and_used_grant_mean_read_only() (+4 more)

### Community 242 - "test_doctor.py"
Cohesion: 0.18
Nodes (13): fake_run(), test_ca_status_reports_names_and_never_contents(), test_classify_error(), test_docker_states(), test_main_explain_and_script_runs_with_plain_python(), test_make_doctor_target_exists_and_python_version_pinned(), test_make_guard_reports_missing_uv_instead_of_make_error(), test_python_found_via_uv_then_path_and_wrong_version_rejected() (+5 more)

### Community 243 - "node.py"
Cohesion: 0.22
Nodes (13): decode_inputs(), encode_inputs(), project(), tarball(), test_a_bundle_without_a_preparer_is_unavailable_and_nothing_is_a_no_op(), test_an_unsupported_project_is_refused_with_a_fixed_code(), test_every_ecosystem_takes_the_same_discovery_and_bundle_path(), test_no_lockfile_is_refused() (+5 more)

### Community 244 - "MemoryReportStore"
Cohesion: 0.13
Nodes (3): ReportClaim, ReportRecord, MemoryReportStore

### Community 245 - "test_java_image_docker.py"
Cohesion: 0.18
Nodes (12): check_image_present(), _docker(), docker_ready(), _exec(), sandbox(), test_a_python_image_is_never_taken_for_the_java_image(), test_the_container_environment_is_the_toolchain_environment(), test_the_effective_controls_are_recorded_for_the_linux_acceptance_run() (+4 more)

### Community 246 - "test_private_policy.py"
Cohesion: 0.19
Nodes (16): judged(), parse_policy(), policy_for(), test_a_named_host_cannot_move_to_other_private_addresses_during_the_session(), test_a_private_address_the_issue_does_not_name_is_refused(), test_a_target_of_the_issue_may_resolve_to_any_private_form(), test_a_target_that_also_resolves_publicly_may_not_reach_private_addresses(), test_an_http_target_may_upgrade_to_https_but_not_the_reverse() (+8 more)

### Community 247 - "test_live_repository_check.py"
Cohesion: 0.20
Nodes (13): body(), _no_sleep(), no_wait_policy(), resolve(), rig(), test_a_granted_python_repository_resolves_to_its_canonical_target(), test_a_malformed_provider_id_or_branch_is_unexpected(), test_a_rate_limit_carries_the_providers_wait() (+5 more)

### Community 248 - "test_browser_image_release_workflow.py"
Cohesion: 0.15
Nodes (14): _steps(), test_checkout_does_not_keep_the_token(), test_every_third_party_action_is_pinned_to_a_full_commit_sha(), test_exactly_one_published_digest_is_required(), test_it_deploys_nothing_approves_nothing_and_writes_to_no_repository(), test_it_runs_the_existing_harness_unchanged_and_requires_linux(), test_the_evidence_is_kept_even_when_a_step_fails(), test_the_image_is_built_once_and_only_in_the_publish_job() (+6 more)

### Community 249 - "2.2 Worker (`worker_app`, `composition.py:517-664`)"
Cohesion: 0.15
Nodes (7): 2.2 Worker (`worker_app`, `composition.py:517-664`), CostReporter, run(), test_failed_task_report_prints_its_accumulated_cost(), status(), test_paused_attempts_are_not_reported_until_they_finish(), test_worker_restart_recovers_session_and_task_totals_from_persisted_records()

### Community 250 - "worker.tf"
Cohesion: 0.16
Nodes (18): aws_iam_instance_profile.worker, aws_iam_role_policy_attachment.worker_ssm, aws_iam_role.worker, aws_s3_object.source, aws_security_group.worker, aws_vpc_security_group_egress_rule.worker, data.aws_iam_policy_document.assume_ec2, data.aws_partition.current (+10 more)

### Community 251 - "test_sandbox_cleanup.py"
Cohesion: 0.19
Nodes (7): _PlantsEntry, _Raises, test_an_agent_created_link_or_special_file_fails_the_attempt_closed(), test_the_sandbox_and_workspace_are_cleaned_when_the_agent_raises(), test_the_sandbox_and_workspace_are_cleaned_when_the_phase_is_cancelled(), _to_implementation(), _workspaces()

### Community 252 - "check_execution_image.py"
Cohesion: 0.21
Nodes (9): build_argv(), ca_file(), _dotenv_value(), expected_protocol(), image_protocol(), inspect_image(), main(), resolve_image() (+1 more)

### Community 253 - "HttpReferenceFetcher"
Cohesion: 0.16
Nodes (6): ReferenceDocument, HttpReferenceFetcher, test_every_redirect_hop_is_checked_against_the_allow_list(), test_html_with_megabytes_of_head_scripts_still_yields_its_body_text(), public(), test_unresolvable_hosts_are_refused()

### Community 254 - "publish"
Cohesion: 0.12
Nodes (18): BUILDX_NO_DEFAULT_ATTESTATIONS, REFERENCE, jobs, publish, verify, reference, contents, packages (+10 more)

### Community 255 - "publish"
Cohesion: 0.12
Nodes (18): BUILDX_NO_DEFAULT_ATTESTATIONS, REFERENCE, jobs, publish, verify, reference, contents, packages (+10 more)

### Community 256 - "test_checkpointer.py"
Cohesion: 0.20
Nodes (9): _build(), _plan(), RecordingSaver, test_a_checkpoint_with_an_implementation_plan_round_trips_without_a_warning(), test_the_built_saver_uses_the_allow_listed_serializer_everywhere(), test_the_checkpoint_ttl_follows_acca_checkpoint_ttl_days(), test_the_local_saver_uses_the_app_session_and_the_floci_endpoint_for_s3(), test_without_an_override_s3_offload_has_no_endpoint() (+1 more)

### Community 257 - "parse_task_options"
Cohesion: 0.25
Nodes (11): parse_task_options(), TaskOptionError, checkboxes(), issue_with(), test_a_value_that_is_not_an_option_list_is_refused(), test_an_unknown_label_is_a_typed_refusal(), test_free_text_in_the_description_is_never_an_option(), test_missing_null_or_empty_is_no_option_so_no_tests() (+3 more)

### Community 258 - "._serve"
Cohesion: 0.18
Nodes (5): _close(), close_response_head(), _Flow, log(), _pipe()

### Community 259 - "test_node_image_docker.py"
Cohesion: 0.20
Nodes (11): _docker(), docker_ready(), _exec(), sandbox(), test_a_python_image_is_never_taken_for_the_node_image(), test_node_options_are_empty_in_the_sandbox(), test_the_effective_controls_are_recorded_for_the_linux_acceptance_run(), test_the_fixed_npm_environment_takes_effect_and_runs_offline() (+3 more)

### Community 260 - "test_webhook_items.py"
Cohesion: 0.21
Nodes (10): accepted(), FixedClock, issue_taken(), _no_sleep(), stubbed(), test_a_missing_guard_after_a_cancellation_is_a_persistence_error(), test_duplicate_issue_uses_the_guard_image_without_a_read(), test_duplicate_issue_without_an_old_image_reads_the_guard() (+2 more)

### Community 261 - "ADR-010: Dynamic dependency provisioning by trusted infrastructure"
Cohesion: 0.12
Nodes (17): ADR-010: Dynamic dependency provisioning by trusted infrastructure, Alternatives, Amendment: manifest discovery (2026-12-04), Behaviour before this ADR (C2), Context, Decision, Hardening and verified behaviour (2026-11-26), Implemented form (+9 more)

### Community 262 - "S2138: dynamic browser access (architecture)"
Cohesion: 0.12
Nodes (17): 10. Downloads and uploads, 11. Events, 12. Limitations (stated up front), 13. Official documentation checked (and what it changed), 14. Slice 2: the browser runtime (implemented and verified on real Docker), 16. Security close-out (read-only browsing and denied host addresses), 18. AWS deployment notes (browser), 1. Goal and non-goals (+9 more)

### Community 263 - "with"
Cohesion: 0.15
Nodes (17): GITHUB_TOKEN, IMAGE_PIN_SOURCE, steps, env, id, if, name, run (+9 more)

### Community 264 - "with"
Cohesion: 0.15
Nodes (17): GITHUB_TOKEN, IMAGE_PIN_SOURCE, steps, env, id, if, name, run (+9 more)

### Community 265 - "with"
Cohesion: 0.15
Nodes (17): GITHUB_TOKEN, IMAGE_PIN_SOURCE, steps, env, id, if, name, run (+9 more)

### Community 266 - "with"
Cohesion: 0.15
Nodes (17): GITHUB_TOKEN, IMAGE_PIN_SOURCE, steps, env, id, if, name, run (+9 more)

### Community 267 - "floci"
Cohesion: 0.12
Nodes (16): name, name, FLOCI_SERVICES_DOCKER_NETWORK, FLOCI_SERVICES_UI_ENABLED, container_name, environment, networks, ports (+8 more)

### Community 268 - "._check_login_targets"
Cohesion: 0.17
Nodes (7): _cookie_domain_matches(), _host_of(), _LoginGrant, _origin_of(), _origin_path(), _port_of(), _request_target()

### Community 269 - "CommentJira"
Cohesion: 0.25
Nodes (9): rig(), test_a_permanent_failure_is_recorded_once(), test_a_report_is_stored_before_the_post_and_settles_out_of_the_retry_index(), test_a_stale_claim_is_recovered_once_and_concurrent_claims_get_one_winner(), test_cancel_settles_only_a_pending_report(), test_requeue_refuses_a_cancelled_report(), test_requeue_sends_only_a_permanent_failure_back_to_the_retry_index(), test_transient_rounds_are_retried_from_the_index_and_bounded() (+1 more)

### Community 270 - "test_settings_docs.py"
Cohesion: 0.22
Nodes (13): configuration_rows(), documented_names(), env_name(), example_blocks(), secret_names(), setting_names(), test_env_example_assigns_a_short_list_of_settings_once_each(), test_env_example_offers_the_optional_settings_commented_out() (+5 more)

### Community 271 - "Operations runbook: local commands and troubleshooting"
Cohesion: 0.12
Nodes (16): 1. Daily commands, 3. How to read a failed issue, 4. Issue attachments: skipped files and attachment failures, 5. Why the draft PR line can be empty in `run-issue`, 6. Workspace limits and the workspace reaper, 7. Agent loop: repair cycles, budgets and retries, 8. Review revisions (`/revise`, ADR-022), Commit identity (+8 more)

### Community 272 - "linux-sandbox-acceptance.yml"
Cohesion: 0.12
Nodes (15): runs-on, timeout-minutes, concurrency, cancel-in-progress, group, defaults, run, jobs (+7 more)

### Community 273 - "CredentialError"
Cohesion: 0.17
Nodes (10): CredentialError, _parse(), _ports(), _text(), test_host_case_and_trailing_dot_do_not_change_the_answer(), test_ip_literals_and_ipv6_resolve_in_every_spelling(), test_no_value_appears_in_any_repr_or_listing(), test_refs_for_hosts_returns_sorted_names_for_matching_hosts_only() (+2 more)

### Community 274 - "main"
Cohesion: 0.19
Nodes (7): run_acceptance(), main(), run(), _report(), test_a_blocked_report_exits_1(), test_acceptance_without_a_command_exits_2(), test_local_exits_0_only_for_technical_approval()

### Community 276 - "AI Code Change Agent: High-Level Design"
Cohesion: 0.13
Nodes (15): 10. Known limitations, 11. Deferred decisions (not implemented), 12. Last verified, 1. Purpose, 2. Scope, 3. System overview, 4. System context, 6.1 Approval gates (+7 more)

### Community 277 - "steps"
Cohesion: 0.13
Nodes (15): steps, IMAGE_PIN_SOURCE, REQUIRE_DOCKER, env, if, name, run, uses (+7 more)

### Community 278 - "esm/package.json"
Cohesion: 0.15
Nodes (11): yocto-queue, ms, q, dependencies, ms@2.1.3, yocto-queue@1.1.1, ms, name (+3 more)

### Community 279 - "acceptance/test_runner.py"
Cohesion: 0.17
Nodes (6): SubprocessRunner, test_a_timeout_is_exit_124(), test_apply_push_and_vendor_hosts_are_refused(), test_catalog_commands_are_allowed_and_do_not_apply(), test_child_processes_see_no_vendor_credentials(), test_terraform_gate_initialises_each_root_without_a_backend_before_validate()

### Community 280 - "build_parser"
Cohesion: 0.13
Nodes (8): add_acceptance_parser(), add_github_parser(), build_parser(), add_mappings_parser(), add_parsers(), _reason(), test_the_json_flag_is_parsed_and_strict_is_gone(), test_the_suggested_verify_command_parses_with_the_real_cli()

### Community 281 - "test_crash_recovery.py"
Cohesion: 0.30
Nodes (8): entries(), recover(), root(), run_worker(), test_a_crash_after_publication_is_reused_after_verification(), test_a_crash_before_publication_leaves_nothing_usable(), test_a_crashed_partial_bundle_never_verifies_as_a_cache_entry(), test_two_worker_processes_prepare_the_same_set_concurrently()

### Community 282 - "test_dependency_bundle_docker.py"
Cohesion: 0.23
Nodes (8): _ok(), preparer(), _requirements(), sandbox(), sandbox_without_bundle(), test_projects_with_very_large_index_pages_are_verified(), test_real_bundle_offline_install_cache_and_tamper_rejection(), test_unavailable_package_and_conflict_fail_closed()

### Community 283 - "test_java_prefetch_script_docker.py"
Cohesion: 0.31
Nodes (10): calls(), _ok(), project(), _requirements(), run_script(), test_a_corporate_ca_is_added_to_a_copy_of_the_jdk_trust_store(), test_the_exit_code_is_the_first_failing_mvn_exit_code(), test_the_script_and_probe_are_root_owned_and_not_writable() (+2 more)

### Community 284 - "._generate"
Cohesion: 0.15
Nodes (3): _bedrock_error(), _generate(), _generate()

### Community 285 - "Getting started: setup and run"
Cohesion: 0.14
Nodes (14): 10. Local POC demo on Floci, 1. Prerequisites, 2. Install and configure, 3. Local AWS (Floci), images and the webhook Lambda, 4. Jira webhook, 5. Choose repositories (no registration), 6. Run the worker, 7. Create an issue (+6 more)

### Community 286 - "test_table_schema.py"
Cohesion: 0.21
Nodes (8): _index_keys(), projections(), schema(), test_both_tables_are_on_demand_standard_class(), test_indexes_are_sparse(), test_no_index_projects_all_attributes(), test_terraform_and_bootstrap_enable_the_same_ttl_attributes(), test_terraform_decodes_the_same_schema_files()

### Community 287 - ".login"
Cohesion: 0.15
Nodes (4): ADR-018: Host-bound browser credentials, a single login POST, screenshots the model can see, browser evidence, Consequences, Context, Decision

### Community 288 - "Code graph (Graphify)"
Cohesion: 0.15
Nodes (12): Changing the Graphify version, CI validation (opt-in), Code graph (Graphify), Commands, Limits, Merge conflicts, Normal use, Required check (administrators) (+4 more)

### Community 289 - "redact_sensitive"
Cohesion: 0.19
Nodes (7): redact_sensitive(), _scrub(), test_a_token_in_any_logged_value_is_masked(), test_emits_json_without_secret(), test_every_sensitive_key_family_is_redacted(), test_github_token_and_authorization_log_fields_are_redacted(), test_redacts_sensitive_keys()

### Community 290 - "Captures"
Cohesion: 0.18
Nodes (6): SecretPort, big(), Captures, test_exactly_the_budget_is_allowed_and_one_byte_more_is_not(), test_images_over_the_phase_byte_budget_are_refused_and_not_counted(), test_the_byte_budget_is_per_tool_set_not_global()

### Community 291 - "test_a_file_that_grew_after_its_size_was_checked_is_refused"
Cohesion: 0.28
Nodes (9): code_of(), entry(), test_a_credentials_file_with_a_second_hard_link_is_refused(), test_a_fifo_without_a_writer_is_refused_at_once_instead_of_hanging(), load(), test_a_file_that_grew_after_its_size_was_checked_is_refused(), test_the_credentials_file_is_opened_through_the_checked_directory(), test_the_loader_refuses_a_credential_value_too_short_to_scrub() (+1 more)

### Community 292 - "test_node_command_policy.py"
Cohesion: 0.31
Nodes (10): check(), test_a_script_command_cannot_use_the_network(), test_brackets_stay_refused_where_a_rule_has_no_use_for_them(), test_everything_else_is_refused(), test_framework_route_paths_are_allowed_for_the_syntax_check(), test_route_path_characters_do_not_open_the_policy(), test_the_allowed_node_commands(), test_the_kind_must_match_the_rule() (+2 more)

### Community 293 - "Advanced: the default is fine"
Cohesion: 0.17
Nodes (12): Advanced: the default is fine, Agent loop semantics, Budgets and limits, Common (all processes), GitHub, Jira REST, Lambda webhook intake, Model provider and Deep Agent (+4 more)

### Community 294 - "local/main.tf"
Cohesion: 0.27
Nodes (9): aws_dynamodb_table.local, aws_s3_bucket.artifacts, aws_sqs_queue.jobs, aws_sqs_queue.jobs_dlq, Terraform module: infra/terraform/local, local.dynamodb_tables, local.prefix, provider.aws (+1 more)

### Community 295 - "ts/package.json"
Cohesion: 0.20
Nodes (11): @types/node, typescript, devDependencies, @types/node@22.9.0, typescript@5.6.3, name, private, scripts (+3 more)

### Community 296 - "tests/conftest.py"
Cohesion: 0.24
Nodes (6): _isolated_cwd(), _no_real_github_or_jira(), guarded(), guarded_async(), _refuse_vendors(), settings()

### Community 297 - "test_mappings_cli.py"
Cohesion: 0.44
Nodes (8): listed(), run(), table(), test_a_second_add_fails_and_keeps_the_first(), test_add_list_update_disable_and_enable(), test_an_invalid_keyword_and_an_empty_update_are_refused(), test_an_invalid_repository_is_never_stored(), test_an_unknown_keyword_fails_and_creates_nothing()

### Community 298 - "test_sandbox_docker.py"
Cohesion: 0.27
Nodes (7): box(), _docker(), docker_ready(), leftovers(), start(), test_the_planning_sandbox_cannot_change_the_workspace(), test_the_sandbox_is_isolated_and_bounded()

### Community 300 - "test_manifest_generated_output.py"
Cohesion: 0.41
Nodes (9): test_a_symlinked_target_still_fails_closed(), test_a_target_the_baseline_tracks_is_walked(), test_a_target_without_a_pom_beside_it_and_other_families_are_walked(), test_build_output_alone_crosses_the_entry_cap_without_the_rule(), test_build_output_is_not_counted_toward_the_byte_cap(), test_build_output_is_not_counted_with_the_rule(), test_without_the_rule_the_manifest_is_unchanged(), _tree() (+1 more)

### Community 301 - "test_each_job_runs_inside_its_own_job_context"
Cohesion: 0.17
Nodes (6): test_a_job_claimed_after_stop_is_given_back_with_its_attempt(), claim(), test_each_job_runs_inside_its_own_job_context(), handler(), test_every_log_line_of_a_job_carries_its_correlation_ids_and_no_secret(), test_heartbeat_failures_never_escape_into_the_completion_path()

### Community 302 - "Docker debugging"
Cohesion: 0.18
Nodes (10): AWS CLI against Floci (read-only checks), Compose: status and logs, ctop (live resource use), dive (image layers), Docker debugging, Floci web console, lazydocker (terminal UI), Sandboxes and other worker containers: safe filters (+2 more)

### Community 303 - "execution-image-release.yml"
Cohesion: 0.18
Nodes (10): concurrency, cancel-in-progress, group, defaults, run, name, on, workflow_dispatch (+2 more)

### Community 304 - "java-image-release.yml"
Cohesion: 0.18
Nodes (10): concurrency, cancel-in-progress, group, defaults, run, name, on, workflow_dispatch (+2 more)

### Community 305 - "AI Code Change Agent"
Cohesion: 0.18
Nodes (11): AI Code Change Agent, Documentation, End-to-end flow, Features, Not built yet, Opt-in and opt-out, Pending testing, Quick start (+3 more)

### Community 309 - "egress_proxy.py"
Cohesion: 0.33
Nodes (6): decide(), global_addresses(), handle(), log(), main(), pipe()

### Community 310 - "test_the_session_cost_summary_runs_before_the_worker_executor_shuts_down"
Cohesion: 0.18
Nodes (3): _ExecutorCostQuery, test_the_session_cost_summary_runs_before_the_worker_executor_shuts_down(), worker_app()

### Community 311 - "HangingBeatQueue"
Cohesion: 0.20
Nodes (6): HangingBeatQueue, test_a_handler_that_finishes_after_a_heartbeat_timeout_is_not_completed(), test_a_hung_heartbeat_does_not_delay_a_job_that_finishes_in_time(), quick(), stubborn(), test_worker_shutdown_with_a_hung_heartbeat_stops_cleanly()

### Community 312 - "Automated Jira-to-draft-PR pipeline"
Cohesion: 0.20
Nodes (10): Automated Jira-to-draft-PR pipeline, Automatic policy gates, Configuration (production-like), Failure, retry and idempotency, Flow, Jira reporting, LLM cost, Onboarding a repository (no registration, no redeploy) (+2 more)

### Community 313 - "Node.js execution (JavaScript and TypeScript, npm only)"
Cohesion: 0.20
Nodes (10): Acceptance, Command selection (deterministic, nothing invented), Deferred and known limits, Dependencies: `npm ci --ignore-scripts`, never in the sandbox, Image (Node 24), Node.js execution (JavaScript and TypeScript, npm only), Scope, Security (+2 more)

### Community 314 - "GitHub setup (personal access token)"
Cohesion: 0.20
Nodes (10): Classic tokens, Create the token, Diagnosing GitHub permission errors, GitHub setup (personal access token), Give it to the worker, How the platform uses the token, Limitations, Live authorisation (how a repository becomes allowed) (+2 more)

### Community 315 - "images"
Cohesion: 0.20
Nodes (9): defaultDockerImage, images, architecture, creationDate, description, dockerImage, guestRuntime, imageId (+1 more)

### Community 317 - "cjs/package.json"
Cohesion: 0.22
Nodes (9): dependencies, ms@2.1.3, ms, main, name, private, scripts, lint (+1 more)

### Community 318 - "test_opaque_entries.py"
Cohesion: 0.36
Nodes (5): _plan(), _run(), test_a_plan_test_path_under_an_opaque_entry_fails_before_any_agent_work(), test_a_plan_touching_an_opaque_path_fails_before_any_agent_work(), test_a_repository_with_opaque_entries_is_worked_on_and_reaches_final_approval()

### Community 319 - "Architecture"
Cohesion: 0.22
Nodes (9): Architecture, Attempt states, Components, Components, Flow, Issue attachments, Multi-repository issues and research, State and persistence (+1 more)

### Community 320 - "Java execution (Maven only, JDK 21)"
Cohesion: 0.22
Nodes (9): Command selection (deterministic, nothing invented), Deferred and known limits, Dependencies: an offline repository bundle, no lockfile, Image (JDK 21, Maven 3.9.16), Java execution (Maven only, JDK 21), Release and acceptance, Scope, Security (+1 more)

### Community 321 - "Python execution and documentation research"
Cohesion: 0.22
Nodes (9): A repository that is already red (baseline attribution), Allowed commands, Dependency preparation (ADR-010), Documentation research (harness side), Execution image, Pytest plugins and validation outcomes, Python execution and documentation research, Sandbox (+1 more)

### Community 322 - "Jira webhook setup"
Cohesion: 0.22
Nodes (9): Jira webhook setup, Local POC demo on Floci, Reporting (optional), Repository declaration in the Summary, Request contract, Responses and duplicate behaviour, Review revisions (`/revise`), Task option: Add tests (optional) (+1 more)

### Community 323 - "_Text"
Cohesion: 0.22
Nodes (3): _Text, html_to_text(), test_html_is_reduced_to_text_without_scripts()

### Community 324 - "scripts/package.json"
Cohesion: 0.28
Nodes (8): bufferutil, esbuild, dependencies, bufferutil@4.0.8, esbuild@0.24.0, name, private, version

### Community 325 - "docker/__init__.py"
Cohesion: 0.28
Nodes (3): test_ordinary_paths_are_not_state_changing(), test_state_changing_paths_are_recognised_after_percent_decoding(), test_the_small_png_chunks_have_fixed_sizes_so_nothing_hides_in_them()

### Community 326 - "compilerOptions"
Cohesion: 0.22
Nodes (8): compilerOptions, module, noEmit, skipLibCheck, strict, target, types, include

### Community 327 - "Deploy ACCA"
Cohesion: 0.25
Nodes (8): 1. Test the whole stack locally on Floci, 2. What you need for AWS, 3. Apply, 4. Set the secrets, 5. Check, 6. Update and destroy, A real run on the local instance (optional; calls Jira, GitHub and a paid model), Deploy ACCA

### Community 328 - "LLM API usage and cost tracking"
Cohesion: 0.25
Nodes (8): Bedrock (staging and production), Limitations, LLM API usage and cost tracking, Pricing, Provider and model, Reports, Runaway-cost guards (any model), Verified run: KAN-7, 2026-11-25

### Community 332 - "AGENTS.md"
Cohesion: 0.29
Nodes (5): Architecture (fixed), Browser targets, Code graph, Engineering, Security invariants

### Community 333 - "How the project works (end to end)"
Cohesion: 0.29
Nodes (7): Components, How the project works (end to end), Local run from a fresh clone, Multi-repository issue, Safety in one place, Single-repository issue, Where to go next

### Community 334 - "run"
Cohesion: 0.29
Nodes (3): run(), _stdin_reader(), _stdout()

### Community 337 - "AWS deployment readiness"
Cohesion: 0.33
Nodes (6): 1. What is proven locally, 2. Service-to-component map, 3. What a real deployment still needs (needs approval), 4. Floci gaps to remember, AWS deployment readiness, Cost (summary)

### Community 338 - "floci"
Cohesion: 0.33
Nodes (5): FLOCI_SERVICES_EC2_IMAGE_CATALOG_PATH, environment, volumes, services, floci

### Community 342 - "test_session_deny_args.py"
Cohesion: 0.47
Nodes (3): make(), test_a_hostile_value_stays_one_argument(), test_deny_additions_become_flag_value_pairs()

### Community 343 - "test_check_image_present_reads_the_result_protocol_label"
Cohesion: 0.40
Nodes (3): test_check_image_present_never_pulls(), fake_run(), test_check_image_present_reads_the_result_protocol_label()

### Community 344 - ".pytest_runtest_logreport"
Cohesion: 0.40
Nodes (3): _final(), _report_row(), when()

### Community 345 - "ADR-012: LLM usage and cost ledger"
Cohesion: 0.40
Nodes (4): ADR-012: LLM usage and cost ledger, Consequences, Context, Decision

### Community 346 - "ADR-014: Floci as the local AWS emulator"
Cohesion: 0.40
Nodes (5): ADR-014: Floci as the local AWS emulator, Consequences, Context, Decision, Rejected alternatives

### Community 347 - "ADR-016: Native Lambda webhook ingress behind an API Gateway HTTP API"
Cohesion: 0.40
Nodes (5): ADR-016: Native Lambda webhook ingress behind an API Gateway HTTP API, Consequences, Context, Decision, Rejected alternatives

### Community 348 - "ADR-017: Jira Story attachments as multimodal agent input"
Cohesion: 0.40
Nodes (5): ADR-017: Jira Story attachments as multimodal agent input, Alternatives rejected, Consequences, Context, Decision

### Community 349 - "ADR-021: Owner-scoped credentials and Jira-field-authoritative repository selection"
Cohesion: 0.40
Nodes (5): ADR-021: Owner-scoped credentials and Jira-field-authoritative repository selection, Consequences, Context, Decision, GitHub App (future, out of scope)

### Community 350 - "ADR-023: The Jira Summary's keywords select repositories through a mapping table"
Cohesion: 0.40
Nodes (5): ADR-023: The Jira Summary's keywords select repositories through a mapping table, Consequences, Context, Decision, Relation to ADR-020

### Community 351 - "ADR-024: Platform-owned test result capture"
Cohesion: 0.40
Nodes (4): ADR-024: Platform-owned test result capture, Consequences, Context, Threat model and what stays open

### Community 353 - "reference_sources.yaml"
Cohesion: 0.50
Nodes (3): allowed_hosts, secondary_hosts, version

### Community 355 - "Architecture documentation"
Cohesion: 0.50
Nodes (4): Architecture documentation, Diagrams, Last verified, Regenerating the diagrams

### Community 356 - "ADR-013-multi-repository-fan-out.md"
Cohesion: 0.50
Nodes (3): ADR-013: Multi-repository Stories by parent/child fan-out, Decision, Rejected alternatives

### Community 357 - "ADR-019: Live PAT repository resolution"
Cohesion: 0.50
Nodes (4): ADR-019: Live PAT repository resolution, Consequences, Context, Decision

### Community 358 - "ADR-022: Same-PR review revisions triggered by a Jira comment"
Cohesion: 0.50
Nodes (4): ADR-022: Same-PR review revisions triggered by a Jira comment, Consequences, Context, Decision

### Community 359 - "_in_monitor_thread"
Cohesion: 0.67
Nodes (3): _in_monitor_thread(), body(), settle()

### Community 361 - "ADR-020: Repository registry removed"
Cohesion: 0.67
Nodes (3): ADR-020: Repository registry removed, Consequences, Context

## Knowledge Gaps
- **17 isolated node(s):** `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_DEFAULT_REGION`, `AWS_REGION`, `AWS_CONFIG_FILE` (+12 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 4471 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **103 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Settings` connect `Settings` to `MemoryChanges`, `typing`, `test_slice4_config.py`, `test_checkpointer.py`, `unique_name`, `test_webhook_items.py`, `stores.py`, `test_portable_paths.py`, `test_s2125_acceptance_smoke.py`, `test_coding_agent.py`, `pipeline.py`, `PriceTable`, `hashlib`, `unit/test_composition.py`, `test_pipeline_floci.py`, `agent.py`, `ListBaseline`, `Table`, `test_execution_image.py`, `S3ArtifactStore`, `composition.py`, `require_execution_image`, `ManifestError`, `test_resolver_tls.py`, `test_branch_format.py`, `test_reference_hosts.py`, `costs/report.py`, `test_settings.py`, `GateStatus`, `tests/conftest.py`, `test_checkpointer_dynamo.py`, `ConfigurationError`, `deploy_webhook_lambda_floci.py`, `test_model_fallback.py`, `test_pipeline.py`, `test_browser_release.py`, `test_lambda_handler.py`, `AwsClients`, `build_reference_tools`, `test_agent_integration.py`, `CliStores`, `test_the_session_cost_summary_runs_before_the_worker_executor_shuts_down`, `test_release_enforcement.py`, `test_token.py`, `GitHub setup (personal access token)`, `lambda_handler.py`, `GitHubTokenAuth`, `usage_store.py`, `test_closeout_regressions.py`, `test_safety.py`, `test_run_issue.py`, `test_settings_docs.py`, `test_operations.py`, `ChangeConflictError`, `test_browser_e2e_offline.py`, `test_verify_cli.py`, `fake_github.py`, `test_execution_adapters.py`, `Any`, `cli.py`, `test_java_image.py`, `test_maven_dependency_preparer.py`, `test_receive_webhook.py`, `test_webhook_ingress_policy.py`, `test_node_image.py`, `test_llm_provider.py`, `Rejection`, `env_contract.py`, `test_private_policy.py`, `DestinationPolicy`, `json`?**
  _High betweenness centrality (0.023) - this node is a cross-community bridge._
- **Are the 206 inferred relationships involving `Settings` (e.g. with `2.3 Configuration loading` and `Configuration (environment contract)`) actually correct?**
  _`Settings` has 206 INFERRED edges - model-reasoned connections that need verification._
- **What connects `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_DEFAULT_REGION` to the rest of the system?**
  _17 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `MemoryChanges` be split into smaller, more focused modules?**
  _Cohesion score 0.02285490400940316 - nodes in this community are weakly interconnected._
- **Why does `Table` connect `Table` to `MemoryChanges`, `stores.py`, `test_multirepo.py`, `CommentJira`, `dynamodb/errors.py`, `test_workspace_reaper_dynamo.py`, `composition.py`, `JobFailedError`, `test_change_store_dynamo.py`, `Settings`, `Outcome`, `deploy_webhook_lambda_floci.py`, `change_store.py`, `DynamoSqsJobQueue`, `AwsClients`, `keys.py`, `test_preflight.py`, `lambda_handler.py`, `test_tool_trace.py`, `usage_store.py`, `dynamodb/__init__.py`, `test_operations.py`, `ChangeConflictError`, `DynamoMultiRepoStore`, `test_receive_webhook.py`, `test_revision_dynamo.py`?**
  _High betweenness centrality (0.016) - this node is a cross-community bridge._
- **Are the 16 inferred relationships involving `Table` (e.g. with `DynamoChangeUnitOfWork` and `DynamoJiraReportStore`) actually correct?**
  _`Table` has 16 INFERRED edges - model-reasoned connections that need verification._
- **Should `typing` be split into smaller, more focused modules?**
  _Cohesion score 0.022821909032671363 - nodes in this community are weakly interconnected._