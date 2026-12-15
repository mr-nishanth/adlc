# Graph Report - ai-code-change-agent

## Corpus Check
- 784 files · ~724,335 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 25 file(s) not represented in the graph (top: (none) 14, .tftpl 3, .example 2)

## Summary
- 16136 nodes · 54792 edges · 442 communities (345 shown, 97 thin omitted)
- Extraction: 84% EXTRACTED · 16% INFERRED · 0% AMBIGUOUS · INFERRED: 8908 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- workspaces/models.py
- CheckKind
- test_coding_agent.py
- composition.py
- typing
- test_multirepo.py
- CodeChangeAttempt
- RepositorySelectionError
- hashlib
- MemoryChanges
- test_workspace_limits.py
- DependencyPolicyError
- FileChange
- dynamodb/errors.py
- Decision
- ProcessResult
- pathlib
- CheckStatus
- S3ArtifactStore
- attachments.py
- changes/models.py
- pytest
- steps.py
- run
- revision.py
- ListBaseline
- inventory.py
- Table
- agent.py
- BaselineError
- StoryContext
- Rig
- ImplementationPlan
- test_lambda_handler.py
- pydantic
- StepResult
- dynamo.py
- make_rig
- deploy_webhook_lambda_floci.py
- receive.py
- test_linux_sandbox_acceptance_script.py
- test_dependency_preparer.py
- Coordinator
- httpx
- change_store.py
- ArtifactScope
- test_session.py
- os
- test_dependency_inventory.py
- publisher.py
- json
- node_project.py
- PlaywrightDriver
- GitHubTokenAuth
- test_baseline_reader.py
- keys.py
- CodeChangeRequest
- test_browser_e2e_local.py
- test_execution_adapters.py
- DynamoSqsJobQueue
- test_delivery_evidence.py
- test_credentials.py
- CredentialError
- test_revision_slots.py
- time
- test_java_dependency_bundle_docker.py
- test_dead_jobs.py
- ReferenceRefusedError
- test_login_adapter.py
- MetadataVerifier
- test_run_issue.py
- main.py
- Any
- test_slice5_security_fixes.py
- orchestration/intake.py
- Outcome
- subprocess
- test_pipeline_floci.py
- AttemptStatus
- test_job_queue_dynamo.py
- test_operations.py
- BrowserSession
- delivered
- test_source_coverage.py
- config.py
- ArtifactService
- jira/errors.py
- workspaces/errors.py
- JiraIssue
- templates.py
- usage_store.py
- test_pytest_env.py
- test_lambda_package.py
- DynamoMultiRepoStore
- test_review_fixes.py
- execution_adapters
- browser/test_evidence.py
- node_checks.py
- test_tool_trace.py
- delivery_refusals
- test_java_image.py
- test_execution_release_candidate.py
- publish_rig
- test_maven_dependency_preparer.py
- test_browser_e2e_offline.py
- shutil
- test_publisher_revision.py
- Worker
- test_intake_resolution.py
- targets.py
- ValidationReport
- test_branch_format.py
- test_node_image.py
- test_dependency_selection.py
- env_contract.py
- test_jira_webhook_simulator.py
- run_issue.py
- uuid
- test_queue_stubbed.py
- source_coverage.py
- require_execution_image
- make_client
- unit/test_composition.py
- DependencyFailureCode
- aws_lambda_function.webhook
- test_revision_dynamo.py
- test_result_capture.py
- UsageTracker
- test_llm_provider.py
- DockerWorkspaceRuntime
- test_result_capture_fix_wave2.py
- org.junit.jupiter.api.Test
- AI Code Change Agent: Low-Level Design
- test_slice4_config.py
- test_portable_paths.py
- run_launcher
- FakeDriver
- DurableJiraReporter
- test_collector.py
- Job
- ManifestError
- FakeGitHub
- test_java_image_docker.py
- AttachmentCollector
- LlmCallRecord
- session.py
- test_proxy_ready_gate.py
- test_login_runner.py
- test_proxy.py
- test_execution_image.py
- test_makefile.py
- score.py
- test_reference_search.py
- test_resolver_tls_docker.py
- safety.py
- ConfigurationError
- build_browser_tools
- aws_local_test.py
- ArtifactStore
- json_response
- browser_proxy.py
- ResolverEgress
- pipeline.py
- test_reference_hosts.py
- map_issue
- test_java_checks_docker.py
- aws/outputs.tf
- test_costs.py
- test_resolver_tls.py
- FakeContext
- test_settings.py
- lambda_handler.py
- test_checkpointer_dynamo.py
- test_maven_dependency_toolchain.py
- CommandStatus
- DestinationPolicy
- test_scrubbing_variants.py
- webhook_repository.py
- test_graphify_hook.py
- CliStores
- PriceTable
- CommentJira
- test_workflow_browser.py
- operations.py
- browser/runner.py
- dynamodb/__init__.py
- test_browser_release.py
- execution_references.py
- test_env_scripts.py
- graphify-validation.yml
- test_local_status.py
- to_rich_text
- test_errors.py
- test_delivery_without_tests.py
- test_stored_target.py
- test_artifact_service.py
- test_release_manifest.py
- test_workspace_reaper.py
- test_repair_cycles.py
- tools.py
- test_model_fallback.py
- environment
- test_docker_workspace.py
- test_revision_webhook.py
- test_delivery_eligibility.py
- browser-image-release.yml
- node-image-release.yml
- GateStatus
- local_status.py
- frame
- test_jira_architecture.py
- floci.py
- profile_reader.py
- OwnerState
- test_browser_login_redirect_docker.py
- JiraOutcomeReporter
- aws/variables.tf
- search_docs
- test_teardown_shield.py
- test_pipeline.py
- _env.sh
- test_receive_webhook.py
- test_story_and_reporting.py
- test_a_rate_limited_reference_stores_nothing_and_retries_the_intake_job
- test_verify_cli.py
- test_launcher_v2.py
- Multi-repository issues
- jira.py
- reaper.py
- test_private_policy.py
- test_java_coverage.py
- test_sandbox_cleanup.py
- build_github_auth
- ReportState
- StoreOwnershipReader
- .run_once
- test_linux_sandbox_workflow.py
- MemoryReportStore
- test_architecture.py
- test_java_image_release_workflow.py
- test_node_image_release_workflow.py
- test_execution_references.py
- DynamoDB data model, job model and checkpointer
- Local end-to-end run: one real Jira issue, one command
- test_node_dependency_toolchain.py
- test_doctor.py
- acceptance/report.py
- task_options.py
- MemoryQueue
- test_browser_image_release_workflow.py
- test_execution_image_release_workflow.py
- worker.tf
- check_execution_image.py
- acceptance/runner.py
- test_boundaries.py
- test_workspace_reaper_dynamo.py
- test_a_multi_repository_story_in_manual_mode_completes_its_parent_once
- publish
- publish
- CostReporter
- ._execute
- Page
- _reader
- test_webhook_items.py
- ADR-010: Dynamic dependency provisioning by trusted infrastructure
- Java execution (Maven only, JDK 21)
- with
- with
- with
- with
- floci
- Result
- test_settings_docs.py
- Operations runbook: local commands and troubleshooting
- S2138: dynamic browser access (architecture)
- linux-sandbox-acceptance.yml
- test_issue_targets.py
- RepositoryAccessError
- test_a_dead_hook_gets_the_code_and_a_failing_one_is_listed_again
- test_command_policy.py
- Runtime
- Getting started: setup and run
- steps
- test_worker_crash_dynamo.py
- esm/package.json
- test_report_attachment_section.py
- test_node_lock.py
- host_name_addresses
- Advanced: the default is fine
- Code graph (Graphify)
- HangingBeatQueue
- test_node_command_policy.py
- TransientStepError
- local/main.tf
- ts/package.json
- main
- browser_for_phase
- tests/conftest.py
- Tally
- tool_turn
- TraceRecorder
- execution-image-release.yml
- java-image-release.yml
- JobClaim
- AI Code Change Agent
- egress_proxy.py
- Browser
- test_the_session_cost_summary_runs_before_the_worker_executor_shuts_down
- test_each_job_runs_inside_its_own_job_context
- Automated Jira-to-draft-PR pipeline
- Docker debugging
- Node.js execution (JavaScript and TypeScript, npm only)
- GitHub setup (personal access token)
- images
- cjs/package.json
- test_opaque_entries.py
- test_java_command_policy.py
- test_plan_test_paths.py
- Architecture
- Jira webhook setup
- _Text
- scripts/package.json
- docker/__init__.py
- install
- compilerOptions
- _snap
- Deploy ACCA
- How the project works (end to end)
- execution/browser/__init__.py
- JavaContainerToolchain
- NodeContainerToolchain
- test_dynamo_call_counts.py
- _Port
- AGENTS.md
- LLM API usage and cost tracking
- Handler
- test_shutdown_cancels_a_long_job_after_the_grace_and_gives_its_lease_back
- AWS deployment readiness
- floci
- .handle
- SecretPort
- test_check_image_present_reads_the_result_protocol_label
- ADR-012: LLM usage and cost ledger
- ADR-014: Floci as the local AWS emulator
- ADR-017: Jira Story attachments as multimodal agent input
- ADR-021: Owner-scoped credentials and Jira-field-authoritative repository selection
- ADR-023: The Jira Summary's keywords select repositories through a mapping table
- test_a_failed_refresh_never_shrinks_the_known_host_addresses
- test_destination_ranges.py
- Docker
- reference_sources.yaml
- Architecture documentation
- ADR-018: Host-bound browser credentials, a single login POST, screenshots the model can see, browser evidence
- ADR-019: Live PAT repository resolution
- ADR-022: Same-PR review revisions triggered by a Jira comment
- ADR-024: Platform-owned test result capture
- test_acceptance_can_build_no_publisher_and_no_reporter
- ADR-013: Multi-repository Stories by parent/child fan-out
- ADR-020: Repository registry removed
- provider_override.tf
- aws/.terraform.lock.hcl
- acca-prepare.sh
- webhook-ingress/.terraform.lock.hcl
- _strip_partial_header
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
1. `Settings` - 273 edges
2. `Table` - 257 edges
3. `FileChange` - 246 edges
4. `DependencyPolicyError` - 228 edges
5. `CheckStatus` - 215 edges
6. `ArtifactScope` - 183 edges
7. `ChangeOp` - 168 edges
8. `Decision` - 167 edges
9. `CodeChangeAttempt` - 155 edges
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
- `Amendments (2026-11-25, owner-approved)` --references--> `search_docs()`  [INFERRED]
  docs/ARCHITECTURE-DECISIONS.md → src/ai_code_change_agent/agents/coding/tools.py

## Import Cycles
- None detected.

## Communities (442 total, 97 thin omitted)

### Community 0 - "workspaces/models.py"
Cohesion: 0.02
Nodes (125): 7.1 Image, 7.2 Agent sandbox (one per phase), 7.4.5 Platform test result capture, 7.6 Cleanup, 7.8 Execution adapters, 7. Docker execution, Decision, storable_text() (+117 more)

### Community 1 - "CheckKind"
Cohesion: 0.03
Nodes (147): 7.4.2 Outcomes and aggregation, 7.4.3 Repair eligibility and routing, 7.4.4 Jira wording, 7.4.6 Source coverage, 7.4.7 Tests are opt-in, 7.4 Validation, 2. Failure: `validation_failed` with `plan_scope: outside the approved plan: <test file>`, evidence_summary() (+139 more)

### Community 2 - "test_coding_agent.py"
Cohesion: 0.03
Nodes (96): Revision slots (2026-12-08), Review revisions (ADR-022), AgentRunError, CodingAgent, _log_attachments_sent(), _single_agent_profile(), _without(), AgentPhase (+88 more)

### Community 3 - "composition.py"
Cohesion: 0.02
Nodes (69): 8.2 Flows, AWS services (DynamoDB, SQS, S3), Bedrock through Floci (local only): provider `bedrock-floci`, main(), model_supports_attachments(), open_change_service(), _default_store(), build_artifact_service() (+61 more)

### Community 4 - "typing"
Cohesion: 0.02
Nodes (34): find_secrets(), redact_text(), SecretFinding, _utc_now(), BrowserPort, BrowserProvider, _from_doc(), Rates (+26 more)

### Community 5 - "test_multirepo.py"
Cohesion: 0.04
Nodes (105): 11.5 Multi-repository parent and child, ChildStatus, ParentStatus, ReportState, CommentResult, test_children_resumed_after_their_gates_finish_the_parent_once(), declare(), artifact_service() (+97 more)

### Community 6 - "CodeChangeAttempt"
Cohesion: 0.03
Nodes (35): 6.2 Steps (`orchestration/steps.py`), monitor(), MultiRepoBrief, StoryAttachmentNote, load_verified(), sha256_hex(), store_model(), DeliveryManifest (+27 more)

### Community 7 - "RepositorySelectionError"
Cohesion: 0.03
Nodes (70): 3.3 Intake job (`code_change.intake`), 3.4 Repository resolution (live, PAT-authorised; no model), 3. Jira intake, Decision, check_repositories(), repository_mappings(), RepositoryAccess, named_reference() (+62 more)

### Community 8 - "hashlib"
Cohesion: 0.03
Nodes (30): project_digest(), DependencyBundle, LockedPackage, MavenProjectFiles, NodeProjectFiles, _reap_dependency_orphans(), corporate_ca_certificates(), DockerDependencyPreparer (+22 more)

### Community 9 - "MemoryChanges"
Cohesion: 0.04
Nodes (54): CodeChangeService, retry_concurrent(), ChangeNotFoundError, IntakeHandler, test_agent_threads_are_indexed_once_in_run_order(), test_recent_attempts_come_newest_first_from_gsi2(), test_an_attempt_transition_is_three_reads_and_one_transaction(), test_hot_path_items_fit_one_write_unit() (+46 more)

### Community 10 - "test_workspace_limits.py"
Cohesion: 0.03
Nodes (63): 7.7 Workspace limits, meta.json and the reaper, WorkspaceDiskSpaceLowError, WorkspaceFileCountError, WorkspaceLimitError, ContainerLimits, evaluate(), _in_monitor_thread(), body() (+55 more)

### Community 11 - "DependencyPolicyError"
Cohesion: 0.04
Nodes (75): DependencyPreparer, inventory_summary(), PythonDependencyToolchain, setup_cfg_declares_dependencies(), _agreeing(), _apply_constraints(), CategorizedDependencies, _check_lock_source() (+67 more)

### Community 12 - "FileChange"
Cohesion: 0.04
Nodes (99): Platform test result capture (ADR-024), ChangeOp, FileChange, changed_paths(), changeset(), without_generated_output(), ChangesetDocument, _module_path() (+91 more)

### Community 13 - "dynamodb/errors.py"
Cohesion: 0.03
Nodes (32): 4.1 Tables, 4.2 Index usage, 4.4 Conditional writes, `row_version` and transactions, 4.5 Idempotency guards, 4.6 Transactional outbox, 4.8 TTL and retention, 4. Persistence, Classified (+24 more)

### Community 14 - "Decision"
Cohesion: 0.06
Nodes (87): TreeEntry, Decision, class_source_path(), ClassCounts, _count(), fresh_reports(), _invalid(), limit_exceeded() (+79 more)

### Community 15 - "ProcessResult"
Cohesion: 0.05
Nodes (73): ProcessResult, captured(), answer(), focus(), honest_response(), id_hashes(), _launcher(), launcher_module() (+65 more)

### Community 16 - "pathlib"
Cohesion: 0.03
Nodes (36): _docker(), reap_orphans(), dead(), _remove(), docker_client_env(), ProcessRunner, StdinProcessRunner, pid_alive() (+28 more)

### Community 17 - "CheckStatus"
Cohesion: 0.08
Nodes (87): CheckStatus, _answer(), respond(), test_a_base_run_without_a_verdict_is_blocked_never_passed_or_failed(), test_a_base_tree_that_cannot_be_restored_is_blocked(), broken(), test_a_green_script_never_runs_on_the_base(), test_a_reset_that_leaves_the_tree_different_from_the_base_is_blocked_not_run() (+79 more)

### Community 18 - "S3ArtifactStore"
Cohesion: 0.04
Nodes (40): ArtifactError, ArtifactIntegrityError, ArtifactNotFoundError, ArtifactRedactionError, ArtifactTooLargeError, decode_meta(), _mapped(), S3ArtifactStore (+32 more)

### Community 19 - "attachments.py"
Cohesion: 0.04
Nodes (72): media_tokens(), Budget, Candidate, check_content(), check_metadata(), context_budget_reason(), _dictionary_top_level(), estimated_tokens() (+64 more)

### Community 20 - "changes/models.py"
Cohesion: 0.04
Nodes (45): wrapper(), retry_delay(), RetryingService, actor_allowed(), _approval_payload(), ApprovalAuthority, format_timestamp(), _mac() (+37 more)

### Community 21 - "pytest"
Cohesion: 0.04
Nodes (72): discover_repository_dependencies(), runtime_image(), discover_dependencies_from_files(), DirectoryBaseline, require_loopback(), base(), cmd(), profile() (+64 more)

### Community 22 - "steps.py"
Cohesion: 0.03
Nodes (58): attachment_report_section(), _shown_type(), commit_message(), build_pull_request(), _option_labels(), pull_request_title(), _result(), safe() (+50 more)

### Community 23 - "run"
Cohesion: 0.05
Nodes (79): FakePort, good_capture(), make(), make_open(), run(), test_a_click_that_leaves_the_story_site_blocks_reading_until_reopened(), test_a_failed_login_is_reported_and_attempts_are_limited(), test_a_failed_navigation_leaves_the_page_untrusted() (+71 more)

### Community 24 - "revision.py"
Cohesion: 0.05
Nodes (20): 6.2.1 Review revision job (`code_change.revise`, ADR-022), JobRetryableError, CommentReader, PullRequestReader, RevisionConflictError, RevisionStore, can_transition(), newest_delivered() (+12 more)

### Community 25 - "ListBaseline"
Cohesion: 0.04
Nodes (73): WorkspaceStatus, _reap_browser_orphans(), SubprocessRunner, baseline(), baseline(), created(), ListBaseline, spec() (+65 more)

### Community 26 - "inventory.py"
Cohesion: 0.05
Nodes (25): DirEntry, ExcludedPath, _Facts, InventoryReader, _join(), load_ini(), _load_json(), _load_toml() (+17 more)

### Community 27 - "Table"
Cohesion: 0.05
Nodes (70): 5.1 Unit of work, ChangeConflictError, ConcurrentModificationError, _attempt_refused(), failure(), DynamoChangeUnitOfWork, Table, attempt_at_plan_approval() (+62 more)

### Community 28 - "agent.py"
Cohesion: 0.03
Nodes (42): _is_bad_request(), _is_request_too_large(), _part_size(), request_bytes(), request_size(), task_message(), count_tokens(), media_block() (+34 more)

### Community 29 - "BaselineError"
Cohesion: 0.05
Nodes (34): 7.3 Workspace baseline (no git clone), BaselineReaders, opaque_reason(), OpaqueEntry, ProviderRepository, RepositoryBaselineReader, VerifiedBaseline, BaselineError (+26 more)

### Community 30 - "StoryContext"
Cohesion: 0.05
Nodes (59): Do the role and description reach the agent?, StoryBrowserTarget, StoryContext, _attachments_text(), _browser_block(), implementation_system(), implementation_task(), _known() (+51 more)

### Community 31 - "Rig"
Cohesion: 0.05
Nodes (51): recovery_for(), RetryQueue, worker_for(), Rig, automatic_rig(), failing_validation(), FailingReporter, status() (+43 more)

### Community 32 - "ImplementationPlan"
Cohesion: 0.04
Nodes (39): 4.7 Checkpoints and S3 offload, 6.4 The Deep Agent, 9.4 Configuration (approved), Compatibility test, AgentRunUsage, _as_list(), ImplementationPlan, ImplementationReport (+31 more)

### Community 33 - "test_lambda_handler.py"
Cohesion: 0.08
Nodes (69): reset(), WebhookHandler, test_a_signed_webhook_is_one_dynamodb_transaction(), http_api_event(), post(), body_bytes(), headers(), payload() (+61 more)

### Community 34 - "pydantic"
Cohesion: 0.04
Nodes (39): _load_settings(), valid_token(), _Budget, classify(), gate_key(), GitHubRequestBudgetError, http_date_epoch(), _int_header() (+31 more)

### Community 35 - "StepResult"
Cohesion: 0.05
Nodes (37): ADR-015: DynamoDB, SQS and S3 as the application's persistence, Bedrock through Floci: canary (2026-11-27, owner-approved), Consequences, Context, Decision, Rejected alternatives, build_graph(), Nodes (+29 more)

### Community 36 - "dynamo.py"
Cohesion: 0.04
Nodes (42): e2e_ready(), _empty_bucket(), pytest_collection_modifyitems(), resources(), Resources, skip_reason(), _docker(), docker_ready() (+34 more)

### Community 37 - "make_rig"
Cohesion: 0.06
Nodes (57): ArtifactKind, complete_plan_scope(), FakeReporter, make_rig(), _record(), test_both_phases_receive_the_validated_attachments_downloaded_once(), test_without_a_collector_the_story_is_text_only_as_before(), _container() (+49 more)

### Community 38 - "deploy_webhook_lambda_floci.py"
Cohesion: 0.05
Nodes (46): _code(), delete(), deploy(), DeployError, _ensure_api(), _ensure_function(), _ensure_role(), find_api_ids() (+38 more)

### Community 39 - "receive.py"
Cohesion: 0.05
Nodes (48): 3.1 Webhook verification (Lambda), adf_text(), _Comment, comment_content_sha256(), comment_event(), _CommentAuthor, CommentEvent, _CommentEvent (+40 more)

### Community 40 - "test_linux_sandbox_acceptance_script.py"
Cohesion: 0.06
Nodes (62): 7.8.1 Sandbox acceptance and execution image identity, _docker(), engine_facts(), fingerprint(), genuineness_reasons(), image_identity(), main(), _options() (+54 more)

### Community 41 - "test_dependency_preparer.py"
Cohesion: 0.06
Nodes (56): WheelVerification, PublishedVerifier, StaticEgress, test_every_dependency_container_shares_the_limits_including_the_ca_reader(), test_resolver_and_installer_carry_cpu_nofile_and_fsize_limits(), test_the_dependency_containers_run_by_the_image_id_they_were_keyed_under(), test_the_installer_may_write_files_larger_than_the_wheel_download_cap(), value_after() (+48 more)

### Community 42 - "Coordinator"
Cohesion: 0.05
Nodes (21): 8.1 State machine, 8.3 Outbox evaluated, 8.4 Duplicate safety, 8.5 Dead jobs: every DEAD path runs the job kind's hook, 8.6 Jira reports (durable reporting), 8. Job model: DynamoDB state, SQS delivery, transactional outbox, JobQueue, _blocked_report() (+13 more)

### Community 43 - "httpx"
Cohesion: 0.06
Nodes (56): GitHubRateLimitedError, requests_left(), pat_auth(), client(), handle(), test_only_the_one_revised_branch_can_be_patched(), body(), _connect() (+48 more)

### Community 44 - "change_store.py"
Cohesion: 0.06
Nodes (31): _approval(), _attempt(), DynamoChangeStore, _encode_target(), _listing(), _opt_int(), _opt_str(), _opt_uuid() (+23 more)

### Community 45 - "ArtifactScope"
Cohesion: 0.06
Nodes (26): ArtifactStorageError, ArtifactMeta, ArtifactScope, ScopedArtifacts, encode_meta(), _prefix(), S3Backdoor, FailingArtifacts (+18 more)

### Community 46 - "test_session.py"
Cohesion: 0.07
Nodes (59): BrowserSessionError, test_a_network_listing_failure_fails_the_session_closed(), test_deeply_nested_runner_output_is_an_invalid_response_not_a_crash(), test_every_docker_network_gateway_and_the_owner_cidrs_reach_the_proxy(), test_more_than_the_inspect_chunk_of_networks_is_covered_and_a_huge_count_fails(), test_session_ids_are_96_bits_and_tmpfs_is_nodev(), test_the_session_passes_only_this_jobs_targets_to_the_proxy_container(), test_a_cleanup_that_raises_is_logged_by_type_and_still_removes_the_network() (+51 more)

### Community 47 - "os"
Cohesion: 0.04
Nodes (37): encode_frame(), _fail(), _final(), id_hash(), id_key(), ids_digest(), _inside(), main() (+29 more)

### Community 48 - "test_dependency_inventory.py"
Cohesion: 0.07
Nodes (67): failed_inventory(), LockfileRecord, ManifestRecord, RepositoryInventory, _scan(), scan_repository(), inventory_repository_tree(), _bytes() (+59 more)

### Community 49 - "publisher.py"
Cohesion: 0.08
Nodes (27): 8. GitHub integration, DeliveryError, DeliveryReceipt, DeliveryRequest, DeliveryStep, PullRequestState, tree_hash(), blob_sha() (+19 more)

### Community 50 - "json"
Cohesion: 0.05
Nodes (49): _parse(), _as_dict(), test_s3_object_lifecycle_and_presigned_get(), test_sqs_dead_letter_redrive_and_move_back(), test_sts_identity_and_iam_role_with_inline_policy(), _actions(), _policy(), _statement() (+41 more)

### Community 51 - "node_project.py"
Cohesion: 0.06
Nodes (46): encode_inputs(), _names(), _is_regular_file(), _SafeRepoReader, _bound(), _check_engines(), detect_node_project(), install_script_names() (+38 more)

### Community 52 - "PlaywrightDriver"
Cohesion: 0.05
Nodes (12): redact(), _changes_state(), _host_of(), log(), _origin_of(), _origin_path(), PlaywrightDriver, _port_of() (+4 more)

### Community 53 - "GitHubTokenAuth"
Cohesion: 0.04
Nodes (17): _document(), run_github(), _text(), _verify(), GitHubAuthError, GitHubTokenAuth, rate_limited(), GitHubRequestPolicy (+9 more)

### Community 54 - "test_baseline_reader.py"
Cohesion: 0.08
Nodes (60): blob_bytes(), commit(), git(), reader_rig(), ReaderRig, add_member(), run(), copy_all() (+52 more)

### Community 55 - "keys.py"
Cohesion: 0.07
Nodes (52): 4.3 Entities and key patterns, approval_delete_statements(), delete_item_permitted(), encode_uuid(), _Refused, active_attempt_guard(), agent_thread(), approval() (+44 more)

### Community 56 - "CodeChangeRequest"
Cohesion: 0.04
Nodes (14): AttemptListing, ChangeStore, ChangeUnitOfWork, CodeChangeRequest, MemoryChangeStore, MemoryChangeUow, _State, assigned() (+6 more)

### Community 57 - "test_browser_e2e_local.py"
Cohesion: 0.09
Nodes (47): tools(), evidence_context(), framed(), non_get(), _nothing_left_behind(), rig_with(), run_agent(), session_tools() (+39 more)

### Community 58 - "test_execution_adapters.py"
Cohesion: 0.07
Nodes (42): CommandSpec, Indexing, Limits, RepositoryProfile, _Strict, single_toolchain(), dependency_preparation(), blocking_reason() (+34 more)

### Community 59 - "DynamoSqsJobQueue"
Cohesion: 0.07
Nodes (19): encode_epoch_seconds(), encode_timestamp(), _code(), _Duplicate, DynamoSqsJobQueue, _ids(), _job_id(), job_id_of_message() (+11 more)

### Community 60 - "test_delivery_evidence.py"
Cohesion: 0.07
Nodes (50): honest(), runs_tests(), answer(), on_run(), assert_blocked_without_delivery(), bad(), FailingAfterImplementation, implement() (+42 more)

### Community 61 - "test_credentials.py"
Cohesion: 0.10
Nodes (59): load_credentials(), code_of(), doc(), entry(), load_doc(), test_a_directory_instead_of_a_file_is_refused(), test_a_duplicate_host_inside_one_entry_is_refused(), test_a_fifo_is_not_a_regular_file() (+51 more)

### Community 62 - "CredentialError"
Cohesion: 0.05
Nodes (28): 17. Slice 4: credentials, screenshots the model can see, browser evidence (implemented), Credential, CredentialError, CredentialStore, _parse(), _ports(), _text(), BrowserEvidenceContext (+20 more)

### Community 63 - "test_revision_slots.py"
Cohesion: 0.06
Nodes (45): Ctx, before_start(), start(), _crash_naming_the_attempt(), _failing_release(), _overlapped(), _refused_start(), start_attempt() (+37 more)

### Community 64 - "time"
Cohesion: 0.06
Nodes (32): entries(), recover(), root(), run_worker(), test_a_crash_after_publication_is_reused_after_verification(), test_a_crash_before_publication_leaves_nothing_usable(), test_a_crashed_partial_bundle_never_verifies_as_a_cache_entry(), test_two_worker_processes_prepare_the_same_set_concurrently() (+24 more)

### Community 65 - "test_java_dependency_bundle_docker.py"
Cohesion: 0.06
Nodes (31): MavenDependencyToolchain, MavenPreparer, NodeDependencyToolchain, NodePreparer, _listing(), _ok(), prepared(), Prepared (+23 more)

### Community 66 - "test_dead_jobs.py"
Cohesion: 0.07
Nodes (34): 2.2 Worker (`worker_app`, `composition.py:517-664`), 5.6 Job kinds, parent_report_dead(), AttemptRecovery, _uuid(), UnregisteredRepositoryJira, attempt_in(), dead() (+26 more)

### Community 67 - "ReferenceRefusedError"
Cohesion: 0.06
Nodes (35): ReferenceRefusedError, address_is_public(), HttpReferenceFetcher, _resolve(), fetcher(), ok(), test_a_configured_redirect_limit_is_honoured(), once() (+27 more)

### Community 68 - "test_login_adapter.py"
Cohesion: 0.09
Nodes (53): BrowserToolError, b64(), BrokenArtifacts, corrupted(), FakeSession, new_scope(), opened(), Opened (+45 more)

### Community 69 - "MetadataVerifier"
Cohesion: 0.06
Nodes (34): 7.5 Dependency provisioning and egress proxy, attested_files(), _https_fetch(), _is_tls_failure(), MetadataVerifier, published_hashes(), trust_context(), fetcher() (+26 more)

### Community 70 - "test_run_issue.py"
Cohesion: 0.09
Nodes (44): attachment_preview(), check_environment(), preflight(), keyword_for(), summary_for(), test_run_issue_preflight_prints_the_live_fix_without_registering(), _adf(), _denied() (+36 more)

### Community 71 - "main.py"
Cohesion: 0.07
Nodes (29): add_acceptance_parser(), add_github_parser(), build_parser(), add_mappings_parser(), _run(), run_mappings(), normalise_keyword(), RepositoryMapping (+21 more)

### Community 72 - "Any"
Cohesion: 0.05
Nodes (32): issue_status(), main(), send(), _Artifacts, healthy(), test_dry_run_prints_the_summary_and_sends_nothing(), test_malformed_key_is_refused_before_anything_else(), _post() (+24 more)

### Community 73 - "test_slice5_security_fixes.py"
Cohesion: 0.06
Nodes (45): 14. Slice 2: the browser runtime (implemented and verified on real Docker), driver(), code_of(), decide(), driver_with_context(), entry(), FakeGuard, hop() (+37 more)

### Community 74 - "orchestration/intake.py"
Cohesion: 0.05
Nodes (24): JobFailedError, JobLeaseReader, ReportRetryableError, story_text(), RepositoryMappingReader, ChildHandler, intake_report_id(), _not_started() (+16 more)

### Community 75 - "Outcome"
Cohesion: 0.10
Nodes (42): 3.2 Dedupe and enqueue (one transaction), DeliveryIdReused, Outcome, PersistenceError, ProcessingStatus, ReceivedDelivery, DynamoWebhookRepository, test_webhook_intake_is_one_transaction() (+34 more)

### Community 76 - "subprocess"
Cohesion: 0.09
Nodes (42): docker(), main(), _docker_run(), inspect(), _java_sandbox(), mounts(), networks(), _node_sandbox() (+34 more)

### Community 77 - "test_pipeline_floci.py"
Cohesion: 0.07
Nodes (34): build_change_service(), docker(), all_s3_objects(), assert_token_never_stored(), change_items(), deliver_twice(), depth(), _fresh_cli_settings() (+26 more)

### Community 78 - "AttemptStatus"
Cohesion: 0.11
Nodes (43): AttemptStatus, _patch_baseline_files(), FakeNodePreparer, _node_rig(), _plan(), _sandbox_commands(), test_a_check_already_red_before_the_change_ends_blocked_without_a_repair(), test_a_check_green_before_the_change_is_failed_and_repaired() (+35 more)

### Community 79 - "test_job_queue_dynamo.py"
Cohesion: 0.09
Nodes (39): JobStatus, item(), job_id_of(), make(), messages(), _NoSend, _outbox_only(), _RetryAfter (+31 more)

### Community 80 - "test_operations.py"
Cohesion: 0.07
Nodes (30): FakeChanges, FakeQueue, FakeStores, local(), run(), _Sts, test_a_decision_wakes_the_workflow_through_the_dynamodb_job_queue(), test_a_reason_that_is_empty_multi_line_or_too_long_is_refused() (+22 more)

### Community 81 - "BrowserSession"
Cohesion: 0.12
Nodes (43): BrowserCommandError, BrowserLimits, BrowserSession, connect_via_proxy(), exec_in(), _hits(), _login(), proxy_log() (+35 more)

### Community 82 - "delivered"
Cohesion: 0.08
Nodes (43): FakePullRequests, RecordingReporter, delivered(), paused_at_final(), test_a_blocked_revision_leaves_the_pull_request_untouched_and_spends_no_repair(), test_a_closed_or_merged_pull_request_is_refused(), test_a_comment_whose_author_differs_from_the_signed_event_is_refused(), test_a_crash_after_the_attempt_started_resumes_it_and_never_starts_another() (+35 more)

### Community 83 - "test_source_coverage.py"
Cohesion: 0.11
Nodes (44): work_tree_edited(), coverage(), delete(), mod(), new(), passing(), run(), plan() (+36 more)

### Community 84 - "config.py"
Cohesion: 0.06
Nodes (19): _host(), ReferenceDocument, _local_endpoint(), _split_set(), valid_github_token(), host_allowed(), normalize_host(), url_refusal() (+11 more)

### Community 85 - "ArtifactService"
Cohesion: 0.11
Nodes (42): Failure policy, Reason codes (prompt and Jira report show the code as is), ArtifactService, encrypted_pdf(), objstm_pdf(), pdf(), png_of_size(), artifacts() (+34 more)

### Community 86 - "jira/errors.py"
Cohesion: 0.07
Nodes (22): Flow, run(), JiraAuthenticationError, JiraIntegrationError, JiraInvalidIssueReferenceError, JiraIssueNotFoundError, JiraPermissionError, JiraRateLimitError (+14 more)

### Community 87 - "workspaces/errors.py"
Cohesion: 0.06
Nodes (27): InvalidChangeError, ProtectedPathError, UnsafePathError, UnsupportedEntryError, WorkspaceError, WorkspaceExistsError, WorkspaceNotFoundError, validate_relative_path() (+19 more)

### Community 88 - "JiraIssue"
Cohesion: 0.07
Nodes (27): JiraAttachment, JiraComment, JiraCustomField, JiraIssue, JiraProject, JiraRichText, JiraUser, _Model (+19 more)

### Community 89 - "templates.py"
Cohesion: 0.06
Nodes (39): builtin_profile_document(), java_profile(), java_profile_document(), node_profile(), node_profile_document(), profile_version_id_for_language(), standard_profile(), _check() (+31 more)

### Community 90 - "usage_store.py"
Cohesion: 0.07
Nodes (30): AttemptPointers, _AlreadyRecorded, _AttemptInfo, _bool(), _cost_text(), DynamoUsageStore, _Joins, _opt_str() (+22 more)

### Community 91 - "test_pytest_env.py"
Cohesion: 0.08
Nodes (39): 7.4.1 Pytest plugins, _bundled_plugins(), _pytest11(), pytest_env(), _release(), _repository_mentions(), container_env(), launcher_argv() (+31 more)

### Community 92 - "test_lambda_package.py"
Cohesion: 0.07
Nodes (36): application_files(), archive_contents(), build_package(), check_no_secret_names(), collect_site_files(), _install_dependencies(), main(), module_closure() (+28 more)

### Community 93 - "DynamoMultiRepoStore"
Cohesion: 0.11
Nodes (27): snapshot(), parent(), _child_values(), DynamoMultiRepoStore, _in(), _Refused, all_items(), child() (+19 more)

### Community 94 - "test_review_fixes.py"
Cohesion: 0.07
Nodes (42): _body_length(), parse_request(), a_sink(), big(), Captures, chunk(), crafted_png(), credential_store() (+34 more)

### Community 95 - "execution_adapters"
Cohesion: 0.06
Nodes (41): Amendments (2026-11-25, owner-approved), Architecture decisions (owner-approved 2026-11-25), Execution adapters (2026-12-09), Execution sandbox acceptance (2026-12-09), Java adapter (2026-12-15), Local AWS emulator (2026-11-27), Node.js adapter (2026-12-12), Persistence on DynamoDB, SQS and S3 (2026-11-27) (+33 more)

### Community 96 - "browser/test_evidence.py"
Cohesion: 0.09
Nodes (44): _check_pixel_stream(), _check_png(), _chunk_length_ok(), EvidenceStoreError, safe_page_url(), ScreenshotInvalidError, validate_screenshot_b64(), b64() (+36 more)

### Community 97 - "node_checks.py"
Cohesion: 0.06
Nodes (21): ChecksBlocked, ChecksContext, _Before, _approved(), _blocked(), _changed(), _edited_judge(), _executed() (+13 more)

### Community 98 - "test_tool_trace.py"
Cohesion: 0.06
Nodes (26): 6.1 LangGraph workflow graph, 6.5 Model providers, 6.7 Tracing, 6. Agent orchestration, Known live-provider limits (not verified live), Multimodal Jira attachments (design), Not in scope, Provider representation (+18 more)

### Community 99 - "delivery_refusals"
Cohesion: 0.06
Nodes (29): TaskOptions, add(), delivery_refusals(), evidence_unbound(), _options_differ(), _report_options(), _untested_inconsistent(), _untested_refusals() (+21 more)

### Community 100 - "test_java_image.py"
Cohesion: 0.08
Nodes (39): _image(), _dockerfile(), _inspect(), _manifests(), Probe, _prod(), _s(), _start() (+31 more)

### Community 101 - "test_execution_release_candidate.py"
Cohesion: 0.08
Nodes (34): 19. Browser image release identity (implemented; the manifest `release/browser-image.json` is committed), _browser_runtime(), build_candidate(), CandidateError, _inspect(), main(), _run_chrome(), _browser_image() (+26 more)

### Community 102 - "publish_rig"
Cohesion: 0.11
Nodes (42): Fault, publish_rig(), test_an_open_pull_request_at_another_commit_is_never_taken_over(), posts(), test_a_branch_that_exists_with_another_commit_is_never_overwritten(), test_a_change_touching_an_opaque_path_is_refused_before_any_write(), test_a_changed_file_whose_remote_bytes_differ_is_refused(), test_a_closed_or_merged_pull_request_for_the_branch_is_a_conflict() (+34 more)

### Community 103 - "test_maven_dependency_preparer.py"
Cohesion: 0.10
Nodes (37): project_request(), project_request(), classify_maven_failure(), maven_settings_xml(), mounts(), FakeDocker, preparer(), test_a_cached_bundle_is_reused() (+29 more)

### Community 104 - "test_browser_e2e_offline.py"
Cohesion: 0.10
Nodes (32): image_sha(), passwords(), scope_of(), status(), store(), test_a_cancellation_mid_phase_closes_the_session(), test_a_model_failure_mid_phase_closes_the_session_and_fails_the_attempt(), respond() (+24 more)

### Community 105 - "shutil"
Cohesion: 0.08
Nodes (32): docker_ready(), gh_check(), _delete_bucket(), _delete_queues(), _delete_tables(), _describe(), _queue_attributes(), _run() (+24 more)

### Community 106 - "test_publisher_revision.py"
Cohesion: 0.08
Nodes (30): DeliveryOutcome, commit_identity(), CommitIdentity, later_policy(), _no_sleep(), PublishRig, test_a_branch_of_any_format_is_delivered_retried_and_revised(), commits() (+22 more)

### Community 107 - "Worker"
Cohesion: 0.07
Nodes (8): _cancelled_by(), _code(), _correlation_ids(), _lost(), Worker, test_a_dead_hook_cut_off_by_the_maintenance_budget_counts_as_a_failure(), test_the_dispatcher_relays_on_its_interval_and_sweeps_on_its_own(), test_the_relay_keeps_dispatching_while_jira_reporting_hangs()

### Community 108 - "test_intake_resolution.py"
Cohesion: 0.10
Nodes (28): live_resolver(), repo_state(), ScriptedAccess, mapping_item(), live_coordinator(), test_children_follow_dependencies_then_the_declared_order(), test_every_child_carries_the_target_the_live_check_authorised(), test_more_repositories_than_the_limit_are_refused_without_extra_requests() (+20 more)

### Community 109 - "targets.py"
Cohesion: 0.10
Nodes (41): BrowserTarget, _canonical_target_host(), extract_targets(), _label_before(), normalize_url(), NormalizedUrl, Outcome, _rank() (+33 more)

### Community 110 - "ValidationReport"
Cohesion: 0.09
Nodes (29): _check_detail(), error_head(), _failed_commands(), failing_tests(), failure_fingerprint(), is_actionable(), _names(), _normalized() (+21 more)

### Community 111 - "test_branch_format.py"
Cohesion: 0.09
Nodes (33): DeliveryTarget, branch_name(), checked_branch_format(), _fill(), is_delivery_branch(), _valid_ref(), valid_default_branch(), name() (+25 more)

### Community 112 - "test_node_image.py"
Cohesion: 0.08
Nodes (32): _dockerfile(), _fresh_manifest_cache(), _inspect(), _manifests(), Probe, _prod(), _s(), _start() (+24 more)

### Community 113 - "test_dependency_selection.py"
Cohesion: 0.11
Nodes (42): discover(), _names(), _refused(), test_a_conflict_between_requirements_and_pyproject_groups_surfaces(), test_a_dependency_bearing_or_unparseable_setup_cfg_alone_blocks(), test_a_dev_only_requirements_file_keeps_the_pyproject_selection(), test_a_hostile_setup_cfg_line_is_parsed_in_linear_time(), test_a_huge_dotted_key_is_refused_quickly() (+34 more)

### Community 114 - "env_contract.py"
Cohesion: 0.09
Nodes (21): main(), DotenvFile, empty_is_unset_keys(), Entry, _env_name(), EnvFileError, forbidden_when_deployed(), _markers() (+13 more)

### Community 115 - "test_jira_webhook_simulator.py"
Cohesion: 0.09
Nodes (26): build_event(), check_story(), describe_response(), fetch_issue(), main(), printable(), RefusedError, require_loopback() (+18 more)

### Community 116 - "run_issue.py"
Cohesion: 0.09
Nodes (29): draft_pr_lines(), final_lines(), Plan, recorded_prs(), RecordedPr, run(), _run(), Snapshot (+21 more)

### Community 117 - "uuid"
Cohesion: 0.09
Nodes (25): declarations_for(), safe_detail(), test_the_owner_preflight_record_is_stored_without_any_token(), Hub, test_every_partition_intake_touches_matches_a_leading_key_prefix(), durable(), coordinator(), hub() (+17 more)

### Community 118 - "test_queue_stubbed.py"
Cohesion: 0.14
Nodes (38): serialize_item(), claimed(), _client(), condition_failed(), FixedClock, job_item(), message(), receive() (+30 more)

### Community 119 - "source_coverage.py"
Cohesion: 0.08
Nodes (25): _python_tree(), _ancestors(), _beside(), classify(), _computed_import(), evaluate(), Evidence, import_targets() (+17 more)

### Community 120 - "require_execution_image"
Cohesion: 0.07
Nodes (27): require_execution_image(), _require_family_image(), _require_image_identity(), _require_java_image(), _require_node_image(), _require_python_image_state(), _has_digest(), image_identity_state() (+19 more)

### Community 121 - "make_client"
Cohesion: 0.10
Nodes (29): make_client(), _get(), test_backoff_is_capped(), test_connection_error_retried_then_unavailable(), test_logs_never_contain_secrets(), test_malformed_json(), test_non_json_content_type_rejected(), test_non_object_json_rejected() (+21 more)

### Community 122 - "unit/test_composition.py"
Cohesion: 0.08
Nodes (22): _key(), _no_sleep(), stubbed(), test_keys_still_unprocessed_after_the_retries_fail(), test_unprocessed_keys_are_sent_again(), describe(), floci_settings(), stub_tables() (+14 more)

### Community 123 - "DependencyFailureCode"
Cohesion: 0.11
Nodes (38): Container lifecycle, Dynamic dependency provisioning, Failure codes, Flow, Opaque manifests, Packages that cannot be obtained, Supply chain, When it runs (+30 more)

### Community 124 - "aws_lambda_function.webhook"
Cohesion: 0.09
Nodes (43): aws_apigatewayv2_api.webhook, aws_apigatewayv2_integration.webhook, aws_apigatewayv2_route.jira, aws_apigatewayv2_stage.default, aws_cloudwatch_log_group.function, aws_iam_role_policy.webhook, aws_iam_role_policy.webhook_secret, aws_iam_role.webhook (+35 more)

### Community 125 - "test_revision_dynamo.py"
Cohesion: 0.10
Nodes (23): DynamoRevisionStore, _opt_str(), _refused(), _Refused, revision_from_item(), _slot_taken(), _SlotRefused, _SlotTaken (+15 more)

### Community 126 - "test_result_capture.py"
Cohesion: 0.11
Nodes (39): extract_frame(), _remove_frames(), node_hash(), _base(), _focus(), _node(), _raw(), _run_with() (+31 more)

### Community 127 - "UsageTracker"
Cohesion: 0.08
Nodes (17): 6.6 Cost ledger and budget, Capture, Persistence and idempotency, Runaway-cost guards (any model), BudgetExceededError, BudgetGuard, _int(), ReportedUsage (+9 more)

### Community 128 - "test_llm_provider.py"
Cohesion: 0.11
Nodes (31): require_worker_environment(), build_chat_model(), bedrock(), floci_bedrock(), s(), test_an_empty_bedrock_endpoint_means_real_bedrock(), test_anthropic_builds_the_claude_api_model_without_a_network_call(), test_anthropic_retries_rate_limits_within_the_policy() (+23 more)

### Community 129 - "DockerWorkspaceRuntime"
Cohesion: 0.09
Nodes (5): DockerWorkspaceRuntime, _empty_directory(), _lexists(), _mkdir_or_disk(), test_a_bundled_plugin_runs_async_tests_in_validation_and_the_sandbox()

### Community 130 - "test_result_capture_fix_wave2.py"
Cohesion: 0.12
Nodes (35): _baseline(), _collect(), _extract(), _partial(), test_a_baseline_with_collection_errors_keeps_the_files_that_collected(), test_a_change_that_repairs_a_collection_error_passes(), test_a_changed_plugin_file_or_an_incomplete_plugin_list_forces_the_check(), test_a_config_file_or_rootdir_that_differs_from_the_baselines_forces_the_check() (+27 more)

### Community 131 - "org.junit.jupiter.api.Test"
Cohesion: 0.06
Nodes (14): Calculator, CalculatorTest, Calculator, CalculatorTest, Calculator, CalculatorTest, Calculator, CalculatorTest (+6 more)

### Community 132 - "AI Code Change Agent: Low-Level Design"
Cohesion: 0.05
Nodes (41): 10. Known limitations, 11. Deferred decisions (not implemented), 12. Last verified, 1. Purpose, 2. Scope, 3. System overview, 4. System context, 5. Container and runtime architecture (+33 more)

### Community 133 - "test_slice4_config.py"
Cohesion: 0.11
Nodes (29): build_browser_provider(), settings(), test_a_deployment_that_configured_no_browser_image_starts_without_a_browser(), test_an_issue_without_a_website_never_needs_the_browser_image(), test_the_browser_is_on_by_default(), clean_environment(), settings(), test_a_credentials_file_with_wrong_permissions_stops_start_up() (+21 more)

### Community 134 - "test_portable_paths.py"
Cohesion: 0.11
Nodes (32): find_repository_root(), ensure_private_root(), _refuse(), storage_root_diagnostic(), checkout(), make_checkout(), notes(), settings() (+24 more)

### Community 135 - "run_launcher"
Cohesion: 0.15
Nodes (37): LauncherRun, run_launcher(), frame_of(), test_a_collect_only_configuration_executes_nothing(), test_a_fabricated_summary_after_the_session_is_ignored(), test_a_hookwrapper_rewriting_reports_is_a_known_forgery(), test_a_large_output_cannot_push_the_frame_away(), test_a_test_error_is_recorded_as_error() (+29 more)

### Community 136 - "FakeDriver"
Cohesion: 0.14
Nodes (26): FakeDriver, one(), req(), run(), test_bad_arguments(), test_bad_ids_are_invalid_request_with_null_id(), test_close_ends_the_loop_and_later_requests_are_not_answered(), test_driver_errors_keep_their_code() (+18 more)

### Community 138 - "DurableJiraReporter"
Cohesion: 0.07
Nodes (4): 5.7 Dead hooks and maintenance, DurableJiraReporter, JiraReportStore, _Missing

### Community 139 - "test_collector.py"
Cohesion: 0.12
Nodes (25): artifacts(), _att(), _Broken, _collector(), _issue(), _Reader, scope(), test_a_blob_that_cannot_be_fetched_again_is_reported_not_retried_forever() (+17 more)

### Community 140 - "Job"
Cohesion: 0.11
Nodes (29): Job, _dead(), job(), _ok(), _retry(), _RetryAfter, _slow(), test_a_claimed_job_is_logged_with_its_attempt_and_never_its_payload() (+21 more)

### Community 141 - "ManifestError"
Cohesion: 0.08
Nodes (24): _java_release_manifest(), _node_release_manifest(), _release_manifest(), _require_release_identity(), _ImageManifest, JavaReleaseManifest, _load(), load_browser_release_manifest() (+16 more)

### Community 143 - "test_java_image_docker.py"
Cohesion: 0.08
Nodes (24): check_image_present(), _image_missing(), _docker(), docker_ready(), _exec(), sandbox(), test_a_python_image_is_never_taken_for_the_java_image(), test_the_container_environment_is_the_toolchain_environment() (+16 more)

### Community 144 - "AttachmentCollector"
Cohesion: 0.08
Nodes (17): AttachmentBundle, AttachmentCollector, AttachmentInput, AttachmentNote, _list(), _note(), _records(), JiraAttachmentReader (+9 more)

### Community 145 - "LlmCallRecord"
Cohesion: 0.09
Nodes (20): CostQuery, CostRow, _line(), session_summary(), task_report(), Totals, totals(), LlmCallRecord (+12 more)

### Community 146 - "session.py"
Cohesion: 0.06
Nodes (8): target_sites(), Duplex, _labels(), _ProcessDuplex, _ro_mount(), Spawner, SubprocessSpawner, test_subprocess_spawner_exchanges_lines_with_a_real_process()

### Community 147 - "test_proxy_ready_gate.py"
Cohesion: 0.12
Nodes (20): BrowserProxy, HostAddresses, fake_dns(), make_proxy(), make(), failing(), started(), test_a_failing_lookup_keeps_the_proxy_refusing() (+12 more)

### Community 148 - "test_login_runner.py"
Cohesion: 0.08
Nodes (21): granted(), post(), PostRoute, test_a_route_decision_that_raises_is_a_refusal_never_a_hang(), test_a_valid_login_reaches_the_driver_with_the_default_timeout(), test_credentials_are_scrubbed_from_every_output_the_page_can_influence(), test_get_and_head_still_work_while_a_grant_is_open(), test_login_arguments_are_validated_and_errors_never_echo_values() (+13 more)

### Community 149 - "test_proxy.py"
Cohesion: 0.13
Nodes (25): fetch(), get(), ok(), start_server(), test_a_connect_timeout_is_a_502_not_a_hang(), test_a_long_one_way_download_is_not_cut_by_the_quiet_client_side(), test_a_redirect_is_a_new_request_and_is_judged_on_its_own(), test_a_server_that_never_answers_is_cut_off_at_the_idle_timeout() (+17 more)

### Community 150 - "test_execution_image.py"
Cohesion: 0.10
Nodes (25): _dockerfile(), FakeDocker, LabelledDocker, launcher_protocol(), _run(), _settings(), test_an_image_built_before_the_result_protocol_is_outdated_and_rebuilt(), test_an_image_with_the_current_protocol_is_present_and_not_rebuilt() (+17 more)

### Community 151 - "test_makefile.py"
Cohesion: 0.13
Nodes (30): _cli(), _parsed(), _phony(), _recipe(), _repo_make(), _targets(), test_acceptance_cleans_up_on_any_exit(), test_approval_key_prints_a_new_key_and_writes_nothing() (+22 more)

### Community 152 - "score.py"
Cohesion: 0.13
Nodes (28): _junit(), _terraform(), GateResult, GateSpec, _block(), blocked(), Case, _file_of() (+20 more)

### Community 153 - "test_reference_search.py"
Cohesion: 0.11
Nodes (23): SearchHit, SearchResult, AnthropicDocumentSearch, FakeMessages, FakeSearcher, provider(), result_block(), test_a_billed_search_error_is_recorded_and_refused_to_the_agent() (+15 more)

### Community 154 - "test_resolver_tls_docker.py"
Cohesion: 0.09
Nodes (17): _drain(), _feed(), EgressViaTestNetwork, Index, Pki, _preparer(), RecordingRunner, _request() (+9 more)

### Community 155 - "safety.py"
Cohesion: 0.13
Nodes (24): GitInfo, credentials_are_dummy(), _git(), inspect_safety(), _load(), _place(), _primary(), read_git() (+16 more)

### Community 156 - "ConfigurationError"
Cohesion: 0.15
Nodes (25): Branch names, Configuration (environment contract), Local only: not settings, Repository mapping and the GitHub token, Settings you set, ConfigurationError, ReleaseManifest, _fresh_manifest_cache() (+17 more)

### Community 157 - "build_browser_tools"
Cohesion: 0.11
Nodes (31): 15. Slice 3: agent tools, Story targets and worker wiring (implemented), 7. Agent tools (smallest surface), allowed_origins(), build_browser_tools(), browser_click(), browser_console(), render(), browser_fill() (+23 more)

### Community 158 - "aws_local_test.py"
Cohesion: 0.11
Nodes (17): check(), check_instance(), check_resources(), check_sandbox(), check_webhook_to_worker(), post(), check_worker(), Instance (+9 more)

### Community 159 - "ArtifactStore"
Cohesion: 0.13
Nodes (5): ArtifactStore, TestS3StoreContract, ArtifactBackdoor, ArtifactStoreContract, TestFilesystemStoreContract

### Community 160 - "json_response"
Cohesion: 0.15
Nodes (30): comment_payload(), comments_page(), json_response(), user(), _reader(), test_bad_comment_page_shape(), test_comment_total_cap_marks_truncation(), handler() (+22 more)

### Community 161 - "browser_proxy.py"
Cohesion: 0.09
Nodes (14): _close(), close_response_head(), default_gateways(), _Flow, forward_head(), is_upgrade(), log(), main() (+6 more)

### Community 162 - "ResolverEgress"
Cohesion: 0.10
Nodes (18): egress_hosts(), ResolverEgress, _index_reachable(), _ok(), _requirements(), test_a_proxy_left_by_a_sigkilled_worker_is_removed_by_the_next_route(), test_resolver_route_allows_only_the_index_through_the_proxy(), main() (+10 more)

### Community 163 - "pipeline.py"
Cohesion: 0.12
Nodes (17): AcceptanceCommandError, AcceptanceError, CommandResult, checkbox_state(), document_hashes(), _cases(), CommandRunner, _commands() (+9 more)

### Community 164 - "test_reference_hosts.py"
Cohesion: 0.12
Nodes (29): _hosts(), load_reference_sources(), ReferenceSources, hop(), _public(), site(), handler(), test_a_chain_of_listed_hosts_is_followed() (+21 more)

### Community 165 - "map_issue"
Cohesion: 0.11
Nodes (28): _full_jitter(), _internal_note(), map_comment(), map_issue(), parse_timestamp(), issue_payload(), test_adf_attribute_fallbacks(), test_client_refuses_non_api_paths() (+20 more)

### Community 166 - "test_java_checks_docker.py"
Cohesion: 0.19
Nodes (28): _aica(), aica_before(), _check(), _codes(), _command(), _docker(), docker_ready(), _exec() (+20 more)

### Community 167 - "aws/outputs.tf"
Cohesion: 0.10
Nodes (32): aws_cloudwatch_log_group.worker, aws_cloudwatch_metric_alarm.jobs_dlq, aws_dynamodb_table.this, aws_iam_role_policy.worker, aws_s3_bucket_lifecycle_configuration.this, aws_s3_bucket_public_access_block.this, aws_s3_bucket_server_side_encryption_configuration.this, aws_s3_bucket.this (+24 more)

### Community 168 - "test_costs.py"
Cohesion: 0.13
Nodes (21): extract_usage(), anthropic_message(), _error_response(), handler(), MemoryQuery, MemoryStore, result(), _scenario() (+13 more)

### Community 169 - "test_resolver_tls.py"
Cohesion: 0.13
Nodes (25): classify_resolver_failure(), ca_file(), _env(), FakeDocker, _mounts(), _pem_certificate(), _preparer(), _req() (+17 more)

### Community 170 - "FakeContext"
Cohesion: 0.07
Nodes (7): FakeBrowser, FakeContext, _Loc, _LoginPage, __aenter__(), _targets(), test_a_second_submit_url_with_another_or_state_changing_query_is_refused()

### Community 171 - "test_settings.py"
Cohesion: 0.13
Nodes (28): s(), test_a_deployed_worker_or_cli_loads_without_the_webhook_keys(), test_a_shells_aws_variables_never_configure_the_application(), test_aws_defaults_name_the_local_resources(), test_aws_resource_names_are_validated(), test_configured_github_outside_development_and_test_requires_a_manual_final_gate(), test_cost_settings_are_read_from_the_environment(), test_cost_settings_default_to_the_documented_values() (+20 more)

### Community 172 - "lambda_handler.py"
Cohesion: 0.10
Nodes (20): 1.1 Package tree, 1.2 Entry points, 1. Repository and module architecture, ADR-016: Native Lambda webhook ingress behind an API Gateway HTTP API, Consequences, Context, Decision, Rejected alternatives (+12 more)

### Community 173 - "test_checkpointer_dynamo.py"
Cohesion: 0.11
Nodes (12): _blob_graph(), BlobState, _config(), env(), Env, _payload(), test_checkpoints_expire_after_the_configured_retention(), test_floci_enforces_the_dynamodb_item_size_limit() (+4 more)

### Community 174 - "test_maven_dependency_toolchain.py"
Cohesion: 0.11
Nodes (21): canonical_json(), decode_inputs(), compact_inventory(), head(), InventoryNotice, RepositoryDependenciesDoc, _storable_inventory(), test_a_stored_inventory_is_bounded() (+13 more)

### Community 175 - "CommandStatus"
Cohesion: 0.14
Nodes (19): CommandResult, CommandStatus, BaselineBlock, blocked_by_baseline(), attribute(), Fakes, result(), test_a_base_exit_code_that_means_nothing_to_check_is_not_a_red_base() (+11 more)

### Community 176 - "DestinationPolicy"
Cohesion: 0.11
Nodes (20): _browser_policy(), DestinationPolicy, decide(), Verdict, test_an_owner_denied_host_also_denies_its_subdomains_and_cidrs_are_honoured(), test_the_host_addresses_the_runtime_gives_the_container_are_collected(), test_acca_endpoints_add_their_names_ports_and_addresses(), test_application_ports_are_allowed() (+12 more)

### Community 177 - "test_scrubbing_variants.py"
Cohesion: 0.09
Nodes (17): secret_variants(), _finish(), Cdp, Context, encoded_forms(), Log, logged_in_driver(), _new_page() (+9 more)

### Community 178 - "webhook_repository.py"
Cohesion: 0.10
Nodes (10): new_job(), NewJob, _comment_taken(), _CommentTaken, _delivery_exists(), _DeliveryExists, _issue_taken(), _IssueTaken (+2 more)

### Community 179 - "test_graphify_hook.py"
Cohesion: 0.20
Nodes (22): repo(), Repo, runs(), test_added_renamed_and_deleted_files_are_reflected(), test_check_fails_when_graphify_fails(), test_check_passes_when_fresh_and_fails_when_stale(), test_commit_all_flag_includes_the_refreshed_graph(), test_commit_without_source_changes_does_not_rebuild() (+14 more)

### Community 180 - "CliStores"
Cohesion: 0.11
Nodes (13): resolve_declared(), _changes(), _costs(), _hard_exit(), _jobs(), _line_buffered_output(), _reports(), run() (+5 more)

### Community 181 - "PriceTable"
Cohesion: 0.11
Nodes (12): bedrock_base_model(), CallCost, ModelPricing, PriceTable, TokenUsage, test_bedrock_usage_and_ids_are_understood(), test_haiku_long_prompt_pricing_counts_cache_reads_and_writes_in_the_prompt(), test_haiku_standard_pricing_at_the_100k_boundary() (+4 more)

### Community 182 - "CommentJira"
Cohesion: 0.15
Nodes (24): marker(), report_text(), CommentJira, Rig, test_a_200_posts_once_with_the_marker_and_settles_posted(), test_a_429_waits_retry_after_then_posts_after_checking_for_the_marker(), test_a_comment_by_someone_else_carrying_the_marker_does_not_suppress_the_report(), test_a_failed_lookup_never_posts_blindly() (+16 more)

### Community 183 - "test_workflow_browser.py"
Cohesion: 0.16
Nodes (24): FakeProvider, rig_for(), status(), test_a_browser_that_cannot_start_also_hides_the_credential_references(), test_a_browser_that_cannot_start_does_not_fail_the_attempt(), test_a_cleanup_failure_after_the_agent_finished_keeps_the_result(), test_a_labelled_target_gets_one_fresh_session_per_phase_run(), test_a_phase_timeout_still_closes_the_session() (+16 more)

### Community 184 - "operations.py"
Cohesion: 0.09
Nodes (13): 6.3 Approvals, _actor(), add_parsers(), _approver(), ApproverIdentityError, _reason(), caller_arn(), CallerIdentityError (+5 more)

### Community 185 - "browser/runner.py"
Cohesion: 0.09
Nodes (18): _cookie_domain_matches(), _error(), _fixed_point(), _handle(), _key_names(), _line(), _LoginGrant, main() (+10 more)

### Community 186 - "dynamodb/__init__.py"
Cohesion: 0.11
Nodes (7): ReportClaim, ReportRecord, Clock, SystemClock, DynamoJiraReportStore, _record(), _ts()

### Community 187 - "test_browser_release.py"
Cohesion: 0.18
Nodes (21): _fresh_cache(), _image_of(), _manifest(), Probe, _settings(), _start(), test_a_local_image_that_is_not_the_approved_artifact_is_refused(), test_a_manifest_edited_after_start_does_not_change_what_runs() (+13 more)

### Community 188 - "execution_references.py"
Cohesion: 0.14
Nodes (17): _aliases(), _argument(), _checked(), _dotted(), _hides_failure(), _ignored(), _literal(), _may_not_pass() (+9 more)

### Community 189 - "test_env_scripts.py"
Cohesion: 0.23
Nodes (25): assert_no_values(), files(), run(), test_a_file_that_is_not_utf8_is_reported_by_path_only(), test_an_advanced_setting_is_known_and_survives_a_sync(), test_an_empty_required_key_counts_as_missing(), test_an_unclosed_quote_never_turns_value_lines_into_key_names(), test_apply_backs_up_and_rewrites_with_the_example_comments() (+17 more)

### Community 190 - "graphify-validation.yml"
Cohesion: 0.08
Nodes (30): concurrency, cancel-in-progress, group, if, runs-on, steps, timeout-minutes, jobs (+22 more)

### Community 191 - "test_local_status.py"
Cohesion: 0.16
Nodes (20): main(), _client(), _default_queue_name(), _missing(), _outbox_client(), _queue_stub(), _queue_with(), _Stub (+12 more)

### Community 192 - "to_rich_text"
Cohesion: 0.17
Nodes (24): _attr(), _blocks(), _children(), _inline(), _list(), _render(), _State, to_rich_text() (+16 more)

### Community 193 - "test_errors.py"
Cohesion: 0.16
Nodes (22): _default_sleep(), assert_clean(), _Broken, cancelled(), failed(), sleeps(), Sleeps, stubbed() (+14 more)

### Community 194 - "test_delivery_without_tests.py"
Cohesion: 0.19
Nodes (25): check(), compiled(), compiler(), manifest_of(), refusals(), test_a_body_over_the_size_limit_is_still_rejected(), test_a_changed_test_file_fails_before_anything_runs(), test_a_compile_that_cannot_run_is_blocked_not_passed() (+17 more)

### Community 195 - "test_stored_target.py"
Cohesion: 0.13
Nodes (17): StoredArtifact, ArtifactIntegrityError, RefusingPublisher, run(), test_a_branch_pushed_by_an_earlier_delivery_run_is_still_named(), test_a_failure_after_the_branch_was_pushed_names_the_branch(), test_a_failure_before_any_branch_still_says_no_branch_exists(), test_a_grant_revoked_before_publishing_reaches_no_publisher() (+9 more)

### Community 196 - "test_artifact_service.py"
Cohesion: 0.09
Nodes (17): prepare_for_storage(), _Doc, service(), test_a_fine_grained_pat_is_redacted_from_artifact_text(), test_a_kind_without_a_policy_fails_closed(), test_a_real_looking_key_in_a_plan_is_stored_unchanged_by_owner_decision(), test_attachment_bytes_are_stored_verbatim_and_never_decoded(), test_binary_content_cannot_be_scanned_so_it_is_refused() (+9 more)

### Community 197 - "test_release_manifest.py"
Cohesion: 0.16
Nodes (19): release_image_state(), Docker, _load(), _state(), test_a_different_image_id_is_a_mismatch(), test_a_missing_image_is_missing_and_other_docker_failures_fail_closed(), test_a_missing_manifest_is_refused(), test_a_valid_manifest_names_the_immutable_reference() (+11 more)

### Community 198 - "test_workspace_reaper.py"
Cohesion: 0.23
Nodes (22): Clock, home(), Ownership, runtime(), test_a_directory_vanishing_mid_scan_never_stops_the_pass(), test_a_failed_claimed_deletion_is_quarantined_with_its_attempt_and_releasable(), test_a_new_run_of_the_attempt_kills_and_confirms_before_deleting(), test_a_running_container_without_meta_is_kept() (+14 more)

### Community 199 - "test_repair_cycles.py"
Cohesion: 0.18
Nodes (21): assert_not_delivered(), automatic(), bad(), kinds(), run(), test_a_change_that_passes_first_time_spends_no_repair_cycle(), test_a_failed_run_still_records_its_usage(), implement() (+13 more)

### Community 200 - "tools.py"
Cohesion: 0.11
Nodes (14): Multi-repository, research and cost guards (2026-11-26), Documentation research (harness side), lines(), render(), build_reference_tool(), fetch_reference(), build_search_tool(), one_line() (+6 more)

### Community 201 - "test_model_fallback.py"
Cohesion: 0.15
Nodes (16): build_fallback_model(), answer(), down(), note(), plan_answer(), provider(), respond(), run() (+8 more)

### Community 202 - "environment"
Cohesion: 0.07
Nodes (29): name, FLOCI_DEFAULT_REGION, FLOCI_SERVICES_DOCKER_NETWORK, FLOCI_SERVICES_UI_BIND_ADDRESS, FLOCI_SERVICES_UI_IMAGE, FLOCI_STORAGE_MODE, FLOCI_STORAGE_PERSISTENT_PATH, FLOCI_STORAGE_SERVICES_DYNAMODB_ITEM_LAYOUT (+21 more)

### Community 203 - "test_docker_workspace.py"
Cohesion: 0.19
Nodes (20): _docker(), docker_ready(), leftovers(), make(), probe(), rt(), sample(), test_attempts_cannot_see_each_others_workspaces() (+12 more)

### Community 204 - "test_revision_webhook.py"
Cohesion: 0.19
Nodes (21): adf(), comment_payload(), policy(), send(), story_known(), test_a_comment_event_without_its_issue_or_comment_is_refused(), test_a_comment_in_another_project_is_out_of_scope(), test_a_comment_on_a_story_without_a_request_is_ignored() (+13 more)

### Community 205 - "test_delivery_eligibility.py"
Cohesion: 0.22
Nodes (23): _evidence(), passed(), refusals(), _runner(), test_a_blocked_source_coverage_check_is_refused_whatever_the_decision(), test_a_legacy_report_is_refused_first_as_missing_evidence(), test_a_legacy_report_without_evidence_is_never_deliverable(), test_a_report_for_another_changeset_or_base_is_refused() (+15 more)

### Community 206 - "browser-image-release.yml"
Cohesion: 0.07
Nodes (28): concurrency, cancel-in-progress, group, defaults, run, BUILDX_NO_DEFAULT_ATTESTATIONS, REFERENCE, jobs (+20 more)

### Community 207 - "node-image-release.yml"
Cohesion: 0.07
Nodes (28): concurrency, cancel-in-progress, group, defaults, run, BUILDX_NO_DEFAULT_ATTESTATIONS, REFERENCE, jobs (+20 more)

### Community 208 - "GateStatus"
Cohesion: 0.18
Nodes (21): decide(), GateStatus, _filled(), _gate(), _replace(), test_a_blocked_mandatory_gate_is_blocked(), test_a_complete_local_pass_is_approved(), test_a_duplicate_gate_is_incomplete() (+13 more)

### Community 209 - "local_status.py"
Cohesion: 0.13
Nodes (14): Deployment, ngrok_command(), app_table_name(), _depths(), floci(), idle(), infra(), job_queue_name() (+6 more)

### Community 210 - "frame"
Cohesion: 0.22
Nodes (23): verify_run(), frame(), _baseline(), _extract(), test_1001_created_tests_and_a_600_character_id_pass(), test_a_baseline_frame_keeps_per_file_counts_ids_and_deselection(), test_a_config_change_that_deselects_more_is_blocked(), test_a_config_change_that_drops_an_unchanged_test_file_is_blocked() (+15 more)

### Community 211 - "test_jira_architecture.py"
Cohesion: 0.11
Nodes (16): _imports(), test_application_depends_only_inward(), test_domain_has_no_http_or_web_imports(), test_httpx_is_a_runtime_dependency(), test_no_http_route_exposes_jira_rest(), test_no_http_write_calls_in_jira_integration(), test_the_reporter_only_adds_a_comment(), imports() (+8 more)

### Community 212 - "floci.py"
Cohesion: 0.12
Nodes (12): tool(), _docker(), _image(), Proxy, proxy(), read_file(), settings(), test_a_stream_is_translated_into_bedrock_events() (+4 more)

### Community 213 - "profile_reader.py"
Cohesion: 0.12
Nodes (17): WorkflowError, WorkflowPreconditionError, ProfileReader, builtin_profile(), _is_java(), needs_packages(), packages_wanted(), StepDependencies (+9 more)

### Community 214 - "OwnerState"
Cohesion: 0.14
Nodes (6): OwnershipReader, OwnerState, quarantine_removable(), ReapPolicy, _uuid_or_none(), _workspace_dirs()

### Community 215 - "test_browser_login_redirect_docker.py"
Cohesion: 0.13
Nodes (13): _requirements(), bodies(), login(), _requirements(), test_a_307_or_308_answer_to_the_login_post_never_repeats_the_password(), test_a_get_redirect_chain_to_a_state_changing_path_never_reaches_it(), test_a_redirect_of_the_login_post_to_a_state_changing_path_is_not_followed(), test_a_second_submit_button_with_a_state_changing_query_makes_it_no_login_form() (+5 more)

### Community 216 - "JiraOutcomeReporter"
Cohesion: 0.11
Nodes (8): 9. Durable Jira reporting, _adf(), _adf_text(), _classify(), JiraOutcomeReporter, _retry_after(), jira_reporter(), test_adf_always_has_a_block_node_even_for_blank_text()

### Community 217 - "aws/variables.tf"
Cohesion: 0.16
Nodes (25): aws_instance.worker, data.aws_ssm_parameter.ubuntu, local.worker_environment, module.webhook, var.ami_id, var.app_env, var.associate_public_ip_address, var.aws_region (+17 more)

### Community 218 - "search_docs"
Cohesion: 0.09
Nodes (18): ADR-011: Harness-side reference fetching for the coding agent, Alternatives, Context, Decision, Security implications, Verification (2026-11-26), External integrations, AWS access (IAM) (+10 more)

### Community 219 - "test_teardown_shield.py"
Cohesion: 0.15
Nodes (12): drain_teardowns(), tear_down(), _teardown_done(), Runtime, Sandboxes, test_a_second_cancellation_cannot_interrupt_the_teardown(), test_a_teardown_cut_off_by_cancellation_can_be_awaited_before_the_loop_closes(), test_both_steps_run_in_order() (+4 more)

### Community 220 - "test_pipeline.py"
Cohesion: 0.22
Nodes (15): h2_status(), test_a_marked_checkbox_is_still_not_granted_by_the_pipeline(), test_a_passing_report_does_not_authorize_anthropic_github_aws_or_h2(), FakeRunner, git_info(), settings(), test_a_changed_owner_document_blocks_the_run(), test_a_failing_suite_stays_blocked_and_owner_stays_unauthorized() (+7 more)

### Community 221 - "_env.sh"
Cohesion: 0.15
Nodes (20): ensure_queue(), queue_attribute(), 10-sqs.sh script, 20-s3.sh script, create_table(), ensure_table(), gsi_layout(), 60-dynamodb.sh script (+12 more)

### Community 222 - "test_receive_webhook.py"
Cohesion: 0.21
Nodes (20): RejectionCode, make(), reject_code(), test_content_type_must_be_json(), test_delivery_id_missing_or_malformed_rejected(), test_duplicate_delivery_is_reported_duplicate(), test_every_issue_type_starts_a_change_request(), test_header_names_are_case_insensitive() (+12 more)

### Community 223 - "test_story_and_reporting.py"
Cohesion: 0.16
Nodes (15): CommentStatus, ReportOutcome, reporter(), test_a_permanent_comment_failure_is_reported_as_permanent(), test_a_retryable_comment_failure_is_reported_as_failed_not_raised(), test_comment_post_failures_are_classified(), test_comment_post_returns_the_created_comment_id(), test_comment_post_timeout_is_retryable_and_never_retried_inside() (+7 more)

### Community 224 - "test_a_rate_limited_reference_stores_nothing_and_retries_the_intake_job"
Cohesion: 0.12
Nodes (11): annotations(), mappings_of(), selected(), _never(), test_a_blocked_multi_repository_intake_is_reported_once(), get_issue(), test_a_rate_limited_reference_stores_nothing_and_retries_the_intake_job(), get_issue() (+3 more)

### Community 225 - "test_verify_cli.py"
Cohesion: 0.18
Nodes (12): hub(), run(), settings(), test_a_missing_or_invalid_pat_fails_without_echoing_it(), test_a_next_page_on_another_host_is_refused(), test_a_transport_failure_is_sanitised(), test_an_unparseable_next_link_is_a_typed_failure_without_a_traceback(), test_json_output_is_one_document_without_the_token() (+4 more)

### Community 226 - "test_launcher_v2.py"
Cohesion: 0.16
Nodes (16): raw_frame(), test_a_failing_pytest_subtest_fails_its_test(), test_a_failing_unittest_subtest_fails_its_test(), test_a_node_id_over_500_characters_is_hashed(), test_a_path_mode_that_is_not_a_boolean_is_refused(), test_a_test_that_closes_the_frame_descriptor_leaves_no_frame_and_keeps_its_exit(), test_every_collected_file_has_collected_and_passed_counts(), test_more_than_1000_focus_tests_are_listed_as_hashes() (+8 more)

### Community 227 - "Multi-repository issues"
Cohesion: 0.09
Nodes (23): Choosing repositories: Summary keywords, Create a multi-repository issue, Cross-repository contracts, Declaration format, Description annotations (optional), Design, Example 1: one repository, Example 2: two independent repositories (+15 more)

### Community 228 - "jira.py"
Cohesion: 0.18
Nodes (15): signature(), sign(), test_altered_body_mismatch(), test_malformed_signature(), test_missing_signature(), test_rejects_short_secret(), test_unicode_payload_over_exact_utf8_bytes(), test_unsupported_method_fails_closed() (+7 more)

### Community 229 - "reaper.py"
Cohesion: 0.14
Nodes (12): AttemptGetter, AttemptStatusReader, Clock, decide(), Evidence, LeaseState, ReapDecision, ev() (+4 more)

### Community 230 - "test_private_policy.py"
Cohesion: 0.17
Nodes (17): judged(), parse_policy(), policy_for(), test_a_named_host_cannot_move_to_other_private_addresses_during_the_session(), test_a_private_address_the_issue_does_not_name_is_refused(), test_a_target_of_the_issue_may_resolve_to_any_private_form(), test_a_target_that_also_resolves_publicly_may_not_reach_private_addresses(), test_an_http_target_may_upgrade_to_https_but_not_the_reverse() (+9 more)

### Community 231 - "test_java_coverage.py"
Cohesion: 0.27
Nodes (18): change(), evidence(), judge(), test_a_deleted_java_source_is_exempt_like_a_deletion_is_for_the_compile_to_judge(), test_a_name_inside_another_word_is_not_a_mention(), test_a_name_only_in_a_comment_is_not_a_mention(), test_a_passed_test_file_whose_text_was_not_read_is_not_a_witness(), test_a_source_a_passed_test_names_is_covered() (+10 more)

### Community 232 - "test_sandbox_cleanup.py"
Cohesion: 0.16
Nodes (7): _PlantsEntry, _Raises, test_an_agent_created_link_or_special_file_fails_the_attempt_closed(), test_the_sandbox_and_workspace_are_cleaned_when_the_agent_raises(), test_the_sandbox_and_workspace_are_cleaned_when_the_phase_is_cancelled(), _to_implementation(), _workspaces()

### Community 233 - "build_github_auth"
Cohesion: 0.12
Nodes (10): DeliveryPublisher, DeliveryPublishers, build_delivery_publishers(), build_github_auth(), publishers(), settings(), test_composition_passes_the_reference_limits_and_ranking_hosts_through(), test_composition_wires_one_auth_object_and_least_privilege() (+2 more)

### Community 234 - "ReportState"
Cohesion: 0.15
Nodes (10): ReportState, rig(), test_a_permanent_failure_is_recorded_once(), test_a_report_is_stored_before_the_post_and_settles_out_of_the_retry_index(), test_a_stale_claim_is_recovered_once_and_concurrent_claims_get_one_winner(), test_cancel_settles_only_a_pending_report(), test_requeue_refuses_a_cancelled_report(), test_requeue_sends_only_a_permanent_failure_back_to_the_retry_index() (+2 more)

### Community 235 - "StoreOwnershipReader"
Cohesion: 0.13
Nodes (6): JobLease, StoreOwnershipReader, Attempts, Leases, test_the_store_reader_compares_lease_expiry_itself(), reader()

### Community 236 - ".run_once"
Cohesion: 0.11
Nodes (9): BeatScriptQueue, test_a_hung_heartbeat_times_out_before_the_lease_runs_out_and_records_nothing(), slow(), test_a_successful_heartbeat_renews_the_lease_and_the_job_completes(), test_a_timeout_raised_by_the_heartbeat_call_itself_is_a_transient_failure(), test_a_transient_heartbeat_failure_is_retried_and_the_job_completes(), medium(), test_inner_timeouts_that_persist_give_up_before_the_lease_expires() (+1 more)

### Community 237 - "test_linux_sandbox_workflow.py"
Cohesion: 0.09
Nodes (5): test_compose_pins_the_console_to_loopback(), test_every_approved_image_is_pulled_by_digest_and_never_built(), test_every_third_party_action_is_pinned_to_a_full_commit_sha(), test_it_runs_on_a_hosted_ubuntu_runner_with_a_timeout(), test_it_touches_no_secret_deployment_or_repository_write_path()

### Community 238 - "MemoryReportStore"
Cohesion: 0.10
Nodes (3): MemoryReportStore, test_a_dead_intake_whose_request_got_an_attempt_meanwhile_cancels_its_report(), raced()

### Community 239 - "test_architecture.py"
Cohesion: 0.17
Nodes (14): files(), imports(), test_github_adapters_use_rest_only_and_keep_the_token_out_of_urls_and_processes(), test_github_writes_never_merge_force_or_touch_other_verbs(), test_no_redis_and_no_static_allowlist(), test_nothing_imports_a_sql_driver_orm_or_migration_tool(), test_only_the_anthropic_and_bedrock_providers_exist(), test_sdk_imports_are_confined() (+6 more)

### Community 240 - "test_java_image_release_workflow.py"
Cohesion: 0.14
Nodes (16): _steps(), test_checkout_does_not_keep_the_token(), test_every_third_party_action_is_pinned_to_a_full_commit_sha(), test_exactly_one_published_digest_is_required(), test_it_deploys_nothing_approves_nothing_and_writes_to_no_repository(), test_it_runs_the_existing_harness_unchanged_and_requires_linux(), test_only_the_java_image_is_built_tagged_or_pushed(), test_the_evidence_is_kept_even_when_a_step_fails() (+8 more)

### Community 241 - "test_node_image_release_workflow.py"
Cohesion: 0.14
Nodes (16): _steps(), test_checkout_does_not_keep_the_token(), test_every_third_party_action_is_pinned_to_a_full_commit_sha(), test_exactly_one_published_digest_is_required(), test_it_deploys_nothing_approves_nothing_and_writes_to_no_repository(), test_it_runs_the_existing_harness_unchanged_and_requires_linux(), test_only_the_node_image_is_built_tagged_or_pushed(), test_the_evidence_is_kept_even_when_a_step_fails() (+8 more)

### Community 242 - "test_execution_references.py"
Cohesion: 0.20
Nodes (18): check(), run(), test_a_deleted_module_still_loaded_by_name_is_blocked(), test_a_hidden_assertion_or_an_aliased_block_is_not_evidence(), test_a_launch_inside_a_test_that_cannot_pass_is_not_evidence(), test_a_literal_dynamic_reference_links_the_module(), test_a_load_whose_failure_is_expected_or_swallowed_is_not_evidence(), test_a_test_helper_that_runs_the_command_counts() (+10 more)

### Community 243 - "DynamoDB data model, job model and checkpointer"
Cohesion: 0.10
Nodes (21): 10.1 DynamoDB (`docs/services/dynamodb.md` at 2.5.0), 10.2 SQS and S3 (used by the job model and artifact store), 10.3 Bedrock Runtime (`docs/services/bedrock-runtime.md` at 2.5.0), 10.4 Gaps to design and test around, 10. Floci 2.5.0 verification, 11. LLM modes, 12. Where data lives, 13. Cost (+13 more)

### Community 244 - "Local end-to-end run: one real Jira issue, one command"
Cohesion: 0.10
Nodes (21): Approval signing key, Approvals, reports and failed jobs, Command reference, Dry run, then the real run, Duplicates, `.env` settings for a real run, Issue Summary, Jira issues, runs and results (+13 more)

### Community 245 - "test_node_dependency_toolchain.py"
Cohesion: 0.20
Nodes (13): decode_inputs(), FakePreparer, project(), tarball(), test_a_bundle_without_a_preparer_is_unavailable_and_nothing_is_a_no_op(), test_an_unsupported_project_is_refused_with_a_fixed_code(), test_every_ecosystem_takes_the_same_discovery_and_bundle_path(), test_no_lockfile_is_refused() (+5 more)

### Community 246 - "test_doctor.py"
Cohesion: 0.18
Nodes (13): fake_run(), test_ca_status_reports_names_and_never_contents(), test_classify_error(), test_docker_states(), test_main_explain_and_script_runs_with_plain_python(), test_make_doctor_target_exists_and_python_version_pinned(), test_make_guard_reports_missing_uv_instead_of_make_error(), test_python_found_via_uv_then_path_and_wrong_version_rejected() (+5 more)

### Community 247 - "acceptance/report.py"
Cohesion: 0.19
Nodes (13): owner_authorization(), AcceptanceReport, _actual(), build_report(), _focus(), _gate(), _handoff(), _matrix() (+5 more)

### Community 248 - "task_options.py"
Cohesion: 0.23
Nodes (11): parse_task_options(), TaskOptionError, checkboxes(), issue_with(), test_a_value_that_is_not_an_option_list_is_refused(), test_an_unknown_label_is_a_typed_refusal(), test_free_text_in_the_description_is_never_an_option(), test_missing_null_or_empty_is_no_option_so_no_tests() (+3 more)

### Community 249 - "MemoryQueue"
Cohesion: 0.14
Nodes (4): FlakyQueue, MemoryQueue, claim(), claim()

### Community 250 - "test_browser_image_release_workflow.py"
Cohesion: 0.15
Nodes (14): _steps(), test_checkout_does_not_keep_the_token(), test_every_third_party_action_is_pinned_to_a_full_commit_sha(), test_exactly_one_published_digest_is_required(), test_it_deploys_nothing_approves_nothing_and_writes_to_no_repository(), test_it_runs_the_existing_harness_unchanged_and_requires_linux(), test_the_evidence_is_kept_even_when_a_step_fails(), test_the_image_is_built_once_and_only_in_the_publish_job() (+6 more)

### Community 251 - "test_execution_image_release_workflow.py"
Cohesion: 0.15
Nodes (14): _steps(), test_checkout_does_not_keep_the_token(), test_every_third_party_action_is_pinned_to_a_full_commit_sha(), test_exactly_one_published_digest_is_required(), test_it_deploys_nothing_approves_nothing_and_writes_to_no_repository(), test_it_runs_the_existing_harness_unchanged_and_requires_linux(), test_the_evidence_is_kept_even_when_a_step_fails(), test_the_image_is_built_once_and_only_in_the_publish_job() (+6 more)

### Community 252 - "worker.tf"
Cohesion: 0.16
Nodes (18): aws_iam_instance_profile.worker, aws_iam_role_policy_attachment.worker_ssm, aws_iam_role.worker, aws_s3_object.source, aws_security_group.worker, aws_vpc_security_group_egress_rule.worker, data.aws_iam_policy_document.assume_ec2, data.aws_partition.current (+10 more)

### Community 253 - "check_execution_image.py"
Cohesion: 0.21
Nodes (9): build_argv(), ca_file(), _dotenv_value(), expected_protocol(), image_protocol(), inspect_image(), main(), resolve_image() (+1 more)

### Community 254 - "acceptance/runner.py"
Cohesion: 0.15
Nodes (7): guard_argv(), SubprocessRunner, test_a_timeout_is_exit_124(), test_apply_push_and_vendor_hosts_are_refused(), test_catalog_commands_are_allowed_and_do_not_apply(), test_child_processes_see_no_vendor_credentials(), test_terraform_gate_initialises_each_root_without_a_backend_before_validate()

### Community 255 - "test_boundaries.py"
Cohesion: 0.16
Nodes (13): acceptance_criteria(), story_of(), imports(), story(), test_a_story_without_a_url_is_unchanged(), test_the_agent_package_sees_the_browser_only_through_the_port_and_the_url_rules(), test_the_browser_package_is_confined_to_the_worker_and_the_container(), test_the_code_sandbox_and_the_dependency_proxy_do_not_know_about_the_browser() (+5 more)

### Community 256 - "test_workspace_reaper_dynamo.py"
Cohesion: 0.27
Nodes (8): ServiceAttemptStatus, now(), test_a_completed_job_removes_and_an_unreadable_state_skips(), test_a_lease_held_by_another_worker_is_kept(), test_an_active_lease_keeps_and_an_expired_one_removes(), test_an_expired_lease_within_the_grace_is_kept(), World, world()

### Community 257 - "test_a_multi_repository_story_in_manual_mode_completes_its_parent_once"
Cohesion: 0.14
Nodes (9): cli(), test_a_multi_repository_story_in_manual_mode_completes_its_parent_once(), at_final(), b_ended(), both_at_plan(), parent_reported(), status_of(), tree() (+1 more)

### Community 258 - "publish"
Cohesion: 0.12
Nodes (18): BUILDX_NO_DEFAULT_ATTESTATIONS, REFERENCE, jobs, publish, verify, reference, contents, packages (+10 more)

### Community 259 - "publish"
Cohesion: 0.12
Nodes (18): BUILDX_NO_DEFAULT_ATTESTATIONS, REFERENCE, jobs, publish, verify, reference, contents, packages (+10 more)

### Community 260 - "CostReporter"
Cohesion: 0.16
Nodes (6): CostReporter, run(), test_failed_task_report_prints_its_accumulated_cost(), status(), test_paused_attempts_are_not_reported_until_they_finish(), test_worker_restart_recovers_session_and_task_totals_from_persisted_records()

### Community 261 - "._execute"
Cohesion: 0.14
Nodes (6): WorkspaceRuntimeError, finish(), kill(), kill(), _ids(), _stale_image()

### Community 262 - "Page"
Cohesion: 0.26
Nodes (14): collect_pages(), Page, _fetcher(), fetch(), test_collects_all_pages(), test_empty_first_page(), fetch(), test_exact_boundary_is_not_truncated() (+6 more)

### Community 263 - "_reader"
Cohesion: 0.15
Nodes (11): _att(), _raw(), _reader(), test_attachment_metadata_is_kept_and_urls_are_dropped(), test_download_errors_map_to_jira_errors(), test_download_refuses_a_non_numeric_id_before_any_request(), test_download_timeouts_are_retried_then_raised_as_retryable(), test_download_uses_the_id_path_redirect_false_and_auth() (+3 more)

### Community 264 - "test_webhook_items.py"
Cohesion: 0.21
Nodes (11): accepted(), FixedClock, issue_taken(), _no_sleep(), stubbed(), test_a_missing_guard_after_a_cancellation_is_a_persistence_error(), test_duplicate_issue_uses_the_guard_image_without_a_read(), test_duplicate_issue_without_an_old_image_reads_the_guard() (+3 more)

### Community 265 - "ADR-010: Dynamic dependency provisioning by trusted infrastructure"
Cohesion: 0.12
Nodes (17): ADR-010: Dynamic dependency provisioning by trusted infrastructure, Alternatives, Amendment: manifest discovery (2026-12-04), Behaviour before this ADR (C2), Context, Decision, Hardening and verified behaviour (2026-11-26), Implemented form (+9 more)

### Community 266 - "Java execution (Maven only, JDK 21)"
Cohesion: 0.11
Nodes (17): Command selection (deterministic, nothing invented), Deferred and known limits, Dependencies: an offline repository bundle, no lockfile, Image (JDK 21, Maven 3.9.16), Java execution (Maven only, JDK 21), Release and acceptance, Scope, Security (+9 more)

### Community 267 - "with"
Cohesion: 0.15
Nodes (17): GITHUB_TOKEN, IMAGE_PIN_SOURCE, steps, env, id, if, name, run (+9 more)

### Community 268 - "with"
Cohesion: 0.15
Nodes (17): GITHUB_TOKEN, IMAGE_PIN_SOURCE, steps, env, id, if, name, run (+9 more)

### Community 269 - "with"
Cohesion: 0.15
Nodes (17): GITHUB_TOKEN, IMAGE_PIN_SOURCE, steps, env, id, if, name, run (+9 more)

### Community 270 - "with"
Cohesion: 0.15
Nodes (17): GITHUB_TOKEN, IMAGE_PIN_SOURCE, steps, env, id, if, name, run (+9 more)

### Community 271 - "floci"
Cohesion: 0.12
Nodes (16): name, name, FLOCI_SERVICES_DOCKER_NETWORK, FLOCI_SERVICES_UI_ENABLED, container_name, environment, networks, ports (+8 more)

### Community 272 - "Result"
Cohesion: 0.27
Nodes (3): BrowserDriver, _dispatch(), _parse_args()

### Community 273 - "test_settings_docs.py"
Cohesion: 0.22
Nodes (13): configuration_rows(), documented_names(), env_name(), example_blocks(), secret_names(), setting_names(), test_env_example_assigns_a_short_list_of_settings_once_each(), test_env_example_offers_the_optional_settings_commented_out() (+5 more)

### Community 274 - "Operations runbook: local commands and troubleshooting"
Cohesion: 0.12
Nodes (16): 1. Daily commands, 3. How to read a failed issue, 4. Issue attachments: skipped files and attachment failures, 5. Why the draft PR line can be empty in `run-issue`, 6. Workspace limits and the workspace reaper, 7. Agent loop: repair cycles, budgets and retries, 8. Review revisions (`/revise`, ADR-022), Commit identity (+8 more)

### Community 275 - "S2138: dynamic browser access (architecture)"
Cohesion: 0.12
Nodes (16): 10. Downloads and uploads, 11. Events, 12. Limitations (stated up front), 13. Official documentation checked (and what it changed), 16. Security close-out (read-only browsing and denied host addresses), 18. AWS deployment notes (browser), 1. Goal and non-goals, 20. Combined Python + browser boundary review (policy changes) (+8 more)

### Community 276 - "linux-sandbox-acceptance.yml"
Cohesion: 0.12
Nodes (15): runs-on, timeout-minutes, concurrency, cancel-in-progress, group, defaults, run, jobs (+7 more)

### Community 277 - "test_issue_targets.py"
Cohesion: 0.20
Nodes (9): with_browser_targets(), story(), test_a_documentation_link_in_the_environment_field_is_not_a_target(), test_a_url_in_the_environment_field_is_a_target(), test_an_ordinary_international_name_is_still_accepted(), test_every_issue_type_keeps_its_environment_field(), test_targets_of_both_fields_are_merged_and_deduplicated(), test_the_session_is_opened_for_exactly_the_issues_targets() (+1 more)

### Community 278 - "RepositoryAccessError"
Cohesion: 0.16
Nodes (3): ProviderRepositoryState, RepositoryAccessError, _NoToken

### Community 279 - "test_a_dead_hook_gets_the_code_and_a_failing_one_is_listed_again"
Cohesion: 0.15
Nodes (10): test_a_dead_hook_gets_the_code_and_a_failing_one_is_listed_again(), refused(), test_a_failing_on_dead_hook_never_escapes(), refused(), test_a_job_that_ends_dead_runs_its_kind_on_dead_hook_once(), on_dead(), refused(), test_a_refusal_the_store_did_not_record_as_dead_runs_no_hook() (+2 more)

### Community 280 - "test_command_policy.py"
Cohesion: 0.26
Nodes (13): check(), test_allowed_commands(), test_bad_cwd(), test_cross_family_executables_are_rejected(), test_cwd_ok(), test_denied_commands(), test_empty_argv(), test_environment_is_allow_listed() (+5 more)

### Community 281 - "Runtime"
Cohesion: 0.14
Nodes (4): Future worker deployment (proposed, not implemented), Reporter, Runtime, SandboxStarter

### Community 282 - "Getting started: setup and run"
Cohesion: 0.13
Nodes (15): 10. Local POC demo on Floci, 1. Prerequisites, 2. Install and configure, 3. Local AWS (Floci), images and the webhook Lambda, 4. Jira webhook, 5. Choose repositories (no registration), 6. Run the worker, 7. Create an issue (+7 more)

### Community 283 - "steps"
Cohesion: 0.13
Nodes (15): steps, IMAGE_PIN_SOURCE, REQUIRE_DOCKER, env, if, name, run, uses (+7 more)

### Community 284 - "test_worker_crash_dynamo.py"
Cohesion: 0.20
Nodes (7): _system_random(), _job_id(), make(), test_a_sigkilled_worker_job_is_reclaimed_once_after_its_lease(), test_randomised_kill_and_restart_loses_no_job_and_never_runs_one_twice_at_once(), worker(), Tracker

### Community 285 - "esm/package.json"
Cohesion: 0.15
Nodes (11): yocto-queue, ms, q, dependencies, ms@2.1.3, yocto-queue@1.1.1, ms, name (+3 more)

### Community 286 - "test_report_attachment_section.py"
Cohesion: 0.33
Nodes (7): _Attachments, _report(), _rig(), test_an_unreadable_manifest_does_not_block_the_report(), test_the_attachment_section_starts_on_its_own_line(), test_the_report_lists_skipped_attachments_and_screenshot_evidence(), test_without_attachments_the_report_has_no_attachment_lines()

### Community 287 - "test_node_lock.py"
Cohesion: 0.33
Nodes (11): entry(), lock(), refusal(), test_a_bundled_package_without_a_source_is_part_of_its_parent(), test_a_link_a_workspace_and_an_entry_without_a_source_are_refused(), test_a_lock_larger_than_the_limit_is_refused(), test_a_malformed_lock_is_refused(), test_a_missing_or_weak_integrity_is_refused() (+3 more)

### Community 288 - "host_name_addresses"
Cohesion: 0.15
Nodes (6): host_name_addresses(), HostLookupError, test_a_host_name_that_does_not_exist_is_skipped(), test_an_unanswered_host_name_lookup_is_a_failure_not_an_empty_answer(), test_main_reports_ready_only_after_the_host_lookup_completed(), lookup()

### Community 289 - "Advanced: the default is fine"
Cohesion: 0.15
Nodes (13): Advanced: the default is fine, Agent loop semantics, Budgets and limits, Common (all processes), GitHub, Jira REST, Lambda webhook intake, Model provider and Deep Agent (+5 more)

### Community 290 - "Code graph (Graphify)"
Cohesion: 0.15
Nodes (12): Changing the Graphify version, CI validation (opt-in), Code graph (Graphify), Commands, Limits, Merge conflicts, Normal use, Required check (administrators) (+4 more)

### Community 291 - "HangingBeatQueue"
Cohesion: 0.17
Nodes (7): HangingBeatQueue, test_a_handler_that_finishes_after_a_heartbeat_timeout_is_not_completed(), test_a_handler_that_swallows_the_shutdown_cancel_is_never_completed(), test_a_hung_heartbeat_does_not_delay_a_job_that_finishes_in_time(), quick(), stubborn(), test_worker_shutdown_with_a_hung_heartbeat_stops_cleanly()

### Community 292 - "test_node_command_policy.py"
Cohesion: 0.31
Nodes (10): check(), test_a_script_command_cannot_use_the_network(), test_brackets_stay_refused_where_a_rule_has_no_use_for_them(), test_everything_else_is_refused(), test_framework_route_paths_are_allowed_for_the_syntax_check(), test_route_path_characters_do_not_open_the_policy(), test_the_allowed_node_commands(), test_the_kind_must_match_the_rule() (+2 more)

### Community 293 - "TransientStepError"
Cohesion: 0.23
Nodes (5): 6.2 Refusal, retry and failure paths, 5.4 Retries and failure, DeliveryOutcomeUnknownError, FailureReportError, TransientStepError

### Community 294 - "local/main.tf"
Cohesion: 0.27
Nodes (9): aws_dynamodb_table.local, aws_s3_bucket.artifacts, aws_sqs_queue.jobs, aws_sqs_queue.jobs_dlq, Terraform module: infra/terraform/local, local.dynamodb_tables, local.prefix, provider.aws (+1 more)

### Community 295 - "ts/package.json"
Cohesion: 0.20
Nodes (11): @types/node, typescript, devDependencies, @types/node@22.9.0, typescript@5.6.3, name, private, scripts (+3 more)

### Community 296 - "main"
Cohesion: 0.29
Nodes (6): main(), run(), _report(), test_a_blocked_report_exits_1(), test_acceptance_without_a_command_exits_2(), test_local_exits_0_only_for_technical_approval()

### Community 297 - "browser_for_phase"
Cohesion: 0.30
Nodes (7): browser_for_phase(), _events(), test_a_cleanup_failure_after_the_agent_finished_is_still_closed_and_finished(), test_a_finished_run_logs_started_with_sorted_hosts_then_closed(), test_a_session_that_cannot_start_logs_neither_started_nor_closed(), test_an_agent_failure_is_logged_as_not_finished_and_still_propagates(), test_nothing_is_logged_without_a_provider_or_targets()

### Community 298 - "tests/conftest.py"
Cohesion: 0.24
Nodes (6): _isolated_cwd(), _no_real_github_or_jira(), guarded(), guarded_async(), _refuse_vendors(), settings()

### Community 300 - "tool_turn"
Cohesion: 0.23
Nodes (7): child_implementation_script(), dump(), implementation_script(), planning_script(), reply(), settings_document(), tool_turn()

### Community 302 - "execution-image-release.yml"
Cohesion: 0.18
Nodes (10): concurrency, cancel-in-progress, group, defaults, run, name, on, workflow_dispatch (+2 more)

### Community 303 - "java-image-release.yml"
Cohesion: 0.18
Nodes (10): concurrency, cancel-in-progress, group, defaults, run, name, on, workflow_dispatch (+2 more)

### Community 304 - "JobClaim"
Cohesion: 0.22
Nodes (3): claimed(), JobClaim, one()

### Community 305 - "AI Code Change Agent"
Cohesion: 0.18
Nodes (11): AI Code Change Agent, Documentation, End-to-end flow, Features, Not built yet, Opt-in and opt-out, Pending testing, Quick start (+3 more)

### Community 306 - "egress_proxy.py"
Cohesion: 0.33
Nodes (6): decide(), global_addresses(), handle(), log(), main(), pipe()

### Community 307 - "Browser"
Cohesion: 0.18
Nodes (3): Browser, test_a_closed_guard_session_marks_the_runner_crashed(), test_the_guard_is_enabled_for_every_request_before_any_page_opens()

### Community 308 - "test_the_session_cost_summary_runs_before_the_worker_executor_shuts_down"
Cohesion: 0.18
Nodes (3): _ExecutorCostQuery, test_the_session_cost_summary_runs_before_the_worker_executor_shuts_down(), worker_app()

### Community 309 - "test_each_job_runs_inside_its_own_job_context"
Cohesion: 0.18
Nodes (5): test_each_job_runs_inside_its_own_job_context(), handler(), test_every_log_line_of_a_job_carries_its_correlation_ids_and_no_secret(), test_heartbeat_failures_never_escape_into_the_completion_path(), test_run_loop_respects_concurrency_and_stops()

### Community 310 - "Automated Jira-to-draft-PR pipeline"
Cohesion: 0.20
Nodes (10): Automated Jira-to-draft-PR pipeline, Automatic policy gates, Configuration (production-like), Failure, retry and idempotency, Flow, Jira reporting, LLM cost, Onboarding a repository (no registration, no redeploy) (+2 more)

### Community 311 - "Docker debugging"
Cohesion: 0.20
Nodes (10): AWS CLI against Floci (read-only checks), Compose: status and logs, ctop (live resource use), dive (image layers), Docker debugging, Floci web console, lazydocker (terminal UI), Sandboxes and other worker containers: safe filters (+2 more)

### Community 312 - "Node.js execution (JavaScript and TypeScript, npm only)"
Cohesion: 0.20
Nodes (10): Acceptance, Command selection (deterministic, nothing invented), Deferred and known limits, Dependencies: `npm ci --ignore-scripts`, never in the sandbox, Image (Node 24), Node.js execution (JavaScript and TypeScript, npm only), Scope, Security (+2 more)

### Community 313 - "GitHub setup (personal access token)"
Cohesion: 0.20
Nodes (10): Classic tokens, Create the token, Diagnosing GitHub permission errors, GitHub setup (personal access token), Give it to the worker, How the platform uses the token, Limitations, Live authorisation (how a repository becomes allowed) (+2 more)

### Community 314 - "images"
Cohesion: 0.20
Nodes (9): defaultDockerImage, images, architecture, creationDate, description, dockerImage, guestRuntime, imageId (+1 more)

### Community 315 - "cjs/package.json"
Cohesion: 0.22
Nodes (9): dependencies, ms@2.1.3, ms, main, name, private, scripts, lint (+1 more)

### Community 316 - "test_opaque_entries.py"
Cohesion: 0.36
Nodes (5): _plan(), _run(), test_a_plan_test_path_under_an_opaque_entry_fails_before_any_agent_work(), test_a_plan_touching_an_opaque_path_fails_before_any_agent_work(), test_a_repository_with_opaque_entries_is_worked_on_and_reaches_final_approval()

### Community 317 - "test_java_command_policy.py"
Cohesion: 0.36
Nodes (7): check(), test_a_java_command_cannot_use_the_network(), test_everything_else_is_refused(), test_other_toolchains_do_not_allow_maven(), test_the_allowed_java_commands(), test_the_java_toolchain_does_not_allow_other_commands(), test_the_kind_must_match_the_rule()

### Community 318 - "test_plan_test_paths.py"
Cohesion: 0.42
Nodes (7): _plan(), _scope(), test_kan57_shape_passes_plan_scope_and_completion(), test_other_layouts(), test_plan_test_path(), test_unnamed_file_and_delete_still_rejected(), test_unusable_entries_allow_nothing()

### Community 319 - "Architecture"
Cohesion: 0.22
Nodes (9): Architecture, Attempt states, Components, Components, Flow, Issue attachments, Multi-repository issues and research, State and persistence (+1 more)

### Community 320 - "Jira webhook setup"
Cohesion: 0.22
Nodes (9): Jira webhook setup, Local POC demo on Floci, Reporting (optional), Repository declaration in the Summary, Request contract, Responses and duplicate behaviour, Review revisions (`/revise`), Task option: Add tests (optional) (+1 more)

### Community 321 - "_Text"
Cohesion: 0.22
Nodes (3): _Text, html_to_text(), test_html_is_reduced_to_text_without_scripts()

### Community 322 - "scripts/package.json"
Cohesion: 0.28
Nodes (8): bufferutil, esbuild, dependencies, bufferutil@4.0.8, esbuild@0.24.0, name, private, version

### Community 323 - "docker/__init__.py"
Cohesion: 0.28
Nodes (3): test_ordinary_paths_are_not_state_changing(), test_state_changing_paths_are_recognised_after_percent_decoding(), test_the_small_png_chunks_have_fixed_sizes_so_nothing_hides_in_them()

### Community 324 - "install"
Cohesion: 0.25
Nodes (4): KillOnFirstCall, main(), install(), live_resolver()

### Community 325 - "compilerOptions"
Cohesion: 0.22
Nodes (8): compilerOptions, module, noEmit, skipLibCheck, strict, target, types, include

### Community 326 - "_snap"
Cohesion: 0.28
Nodes (7): _snap(), test_monitor_prints_changes_and_stops_at_a_terminal_state(), no_sleep(), test_monitor_stops_at_the_timeout_and_on_a_refused_intake(), blocked(), planning(), failed()

### Community 327 - "Deploy ACCA"
Cohesion: 0.25
Nodes (8): 1. Test the whole stack locally on Floci, 2. What you need for AWS, 3. Apply, 4. Set the secrets, 5. Check, 6. Update and destroy, A real run on the local instance (optional; calls Jira, GitHub and a paid model), Deploy ACCA

### Community 328 - "How the project works (end to end)"
Cohesion: 0.25
Nodes (8): Components, How the project works (end to end), Local run from a fresh clone, Multi-repository issue, Optional: investigate a website the issue names, Safety in one place, Single-repository issue, Where to go next

### Community 329 - "execution/browser/__init__.py"
Cohesion: 0.32
Nodes (3): make(), test_a_hostile_value_stays_one_argument(), test_deny_additions_become_flag_value_pairs()

### Community 334 - "AGENTS.md"
Cohesion: 0.29
Nodes (5): Architecture (fixed), Browser targets, Code graph, Engineering, Security invariants

### Community 335 - "LLM API usage and cost tracking"
Cohesion: 0.29
Nodes (7): Bedrock (staging and production), Limitations, LLM API usage and cost tracking, Pricing, Provider and model, Reports, Verified run: KAN-7, 2026-11-25

### Community 338 - "AWS deployment readiness"
Cohesion: 0.33
Nodes (6): 1. What is proven locally, 2. Service-to-component map, 3. What a real deployment still needs (needs approval), 4. Floci gaps to remember, AWS deployment readiness, Cost (summary)

### Community 339 - "floci"
Cohesion: 0.33
Nodes (5): FLOCI_SERVICES_EC2_IMAGE_CATALOG_PATH, environment, volumes, services, floci

### Community 342 - "test_check_image_present_reads_the_result_protocol_label"
Cohesion: 0.40
Nodes (3): test_check_image_present_never_pulls(), fake_run(), test_check_image_present_reads_the_result_protocol_label()

### Community 343 - "ADR-012: LLM usage and cost ledger"
Cohesion: 0.40
Nodes (4): ADR-012: LLM usage and cost ledger, Consequences, Context, Decision

### Community 344 - "ADR-014: Floci as the local AWS emulator"
Cohesion: 0.40
Nodes (5): ADR-014: Floci as the local AWS emulator, Consequences, Context, Decision, Rejected alternatives

### Community 345 - "ADR-017: Jira Story attachments as multimodal agent input"
Cohesion: 0.40
Nodes (5): ADR-017: Jira Story attachments as multimodal agent input, Alternatives rejected, Consequences, Context, Decision

### Community 346 - "ADR-021: Owner-scoped credentials and Jira-field-authoritative repository selection"
Cohesion: 0.40
Nodes (5): ADR-021: Owner-scoped credentials and Jira-field-authoritative repository selection, Consequences, Context, Decision, GitHub App (future, out of scope)

### Community 347 - "ADR-023: The Jira Summary's keywords select repositories through a mapping table"
Cohesion: 0.40
Nodes (5): ADR-023: The Jira Summary's keywords select repositories through a mapping table, Consequences, Context, Decision, Relation to ADR-020

### Community 348 - "test_a_failed_refresh_never_shrinks_the_known_host_addresses"
Cohesion: 0.40
Nodes (3): test_a_failed_refresh_never_shrinks_the_known_host_addresses(), test_host_addresses_are_looked_up_once_per_refresh_and_kept(), fake()

### Community 351 - "reference_sources.yaml"
Cohesion: 0.50
Nodes (3): allowed_hosts, secondary_hosts, version

### Community 353 - "Architecture documentation"
Cohesion: 0.50
Nodes (4): Architecture documentation, Diagrams, Last verified, Regenerating the diagrams

### Community 354 - "ADR-018: Host-bound browser credentials, a single login POST, screenshots the model can see, browser evidence"
Cohesion: 0.50
Nodes (4): ADR-018: Host-bound browser credentials, a single login POST, screenshots the model can see, browser evidence, Consequences, Context, Decision

### Community 355 - "ADR-019: Live PAT repository resolution"
Cohesion: 0.50
Nodes (4): ADR-019: Live PAT repository resolution, Consequences, Context, Decision

### Community 356 - "ADR-022: Same-PR review revisions triggered by a Jira comment"
Cohesion: 0.50
Nodes (4): ADR-022: Same-PR review revisions triggered by a Jira comment, Consequences, Context, Decision

### Community 357 - "ADR-024: Platform-owned test result capture"
Cohesion: 0.50
Nodes (4): ADR-024: Platform-owned test result capture, Consequences, Context, Threat model and what stays open

### Community 359 - "ADR-013: Multi-repository Stories by parent/child fan-out"
Cohesion: 0.67
Nodes (3): ADR-013: Multi-repository Stories by parent/child fan-out, Decision, Rejected alternatives

### Community 360 - "ADR-020: Repository registry removed"
Cohesion: 0.67
Nodes (3): ADR-020: Repository registry removed, Consequences, Context

## Knowledge Gaps
- **17 isolated node(s):** `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_DEFAULT_REGION`, `AWS_REGION`, `AWS_CONFIG_FILE` (+12 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 4463 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **97 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Settings` connect `composition.py` to `test_llm_provider.py`, `test_coding_agent.py`, `AI Code Change Agent: Low-Level Design`, `test_slice4_config.py`, `test_portable_paths.py`, `RepositorySelectionError`, `hashlib`, `test_webhook_items.py`, `ManifestError`, `test_settings_docs.py`, `S3ArtifactStore`, `attachments.py`, `test_execution_image.py`, `run`, `ListBaseline`, `safety.py`, `ConfigurationError`, `StoryContext`, `ImplementationPlan`, `test_lambda_handler.py`, `pydantic`, `pipeline.py`, `dynamo.py`, `test_reference_hosts.py`, `deploy_webhook_lambda_floci.py`, `receive.py`, `test_resolver_tls.py`, `Coordinator`, `tests/conftest.py`, `lambda_handler.py`, `test_checkpointer_dynamo.py`, `test_settings.py`, `DestinationPolicy`, `json`, `CliStores`, `test_the_session_cost_summary_runs_before_the_worker_executor_shuts_down`, `operations.py`, `GitHub setup (personal access token)`, `test_browser_e2e_local.py`, `test_browser_release.py`, `test_execution_adapters.py`, `test_errors.py`, `install`, `test_run_issue.py`, `main.py`, `Any`, `test_model_fallback.py`, `test_pipeline_floci.py`, `GateStatus`, `test_operations.py`, `config.py`, `floci.py`, `search_docs`, `test_pipeline.py`, `execution_adapters`, `test_verify_cli.py`, `test_java_image.py`, `test_execution_release_candidate.py`, `test_acceptance_can_build_no_publisher_and_no_reporter`, `test_private_policy.py`, `test_maven_dependency_preparer.py`, `build_github_auth`, `test_publisher_revision.py`, `test_branch_format.py`, `test_node_image.py`, `env_contract.py`, `test_jira_webhook_simulator.py`, `require_execution_image`, `unit/test_composition.py`?**
  _High betweenness centrality (0.031) - this node is a cross-community bridge._
- **Are the 206 inferred relationships involving `Settings` (e.g. with `2.3 Configuration loading` and `Configuration (environment contract)`) actually correct?**
  _`Settings` has 206 INFERRED edges - model-reasoned connections that need verification._
- **What connects `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_DEFAULT_REGION` to the rest of the system?**
  _17 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `workspaces/models.py` be split into smaller, more focused modules?**
  _Cohesion score 0.017302118171683388 - nodes in this community are weakly interconnected._
- **Why does `DependencyPolicyError` connect `DependencyPolicyError` to `composition.py`, `typing`, `CodeChangeAttempt`, `hashlib`, `pytest`, `steps.py`, `test_resolver_tls_docker.py`, `inventory.py`, `test_node_lock.py`, `ResolverEgress`, `make_rig`, `test_dependency_preparer.py`, `test_resolver_tls.py`, `test_maven_dependency_toolchain.py`, `os`, `test_dependency_inventory.py`, `node_project.py`, `test_revision_slots.py`, `test_java_dependency_bundle_docker.py`, `MetadataVerifier`, `AttemptStatus`, `execution_adapters`, `test_maven_dependency_preparer.py`, `test_dependency_selection.py`, `test_node_dependency_toolchain.py`, `DependencyFailureCode`?**
  _High betweenness centrality (0.015) - this node is a cross-community bridge._
- **Are the 16 inferred relationships involving `Table` (e.g. with `DynamoChangeUnitOfWork` and `DynamoJiraReportStore`) actually correct?**
  _`Table` has 16 INFERRED edges - model-reasoned connections that need verification._
- **Should `CheckKind` be split into smaller, more focused modules?**
  _Cohesion score 0.025503907856849032 - nodes in this community are weakly interconnected._