# Graph Report - ai-code-change-agent

## Corpus Check
- 784 files · ~723,924 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 25 file(s) not represented in the graph (top: (none) 14, .tftpl 3, .example 2)

## Summary
- 16134 nodes · 54783 edges · 465 communities (357 shown, 108 thin omitted)
- Extraction: 84% EXTRACTED · 16% INFERRED · 0% AMBIGUOUS · INFERRED: 8907 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- runtime.py
- steps.py
- AttemptStatus
- CheckKind
- typing
- test_multirepo.py
- DependencyPolicyError
- DependencyRequest
- FileChange
- RepositorySelectionError
- test_coding_agent.py
- ArtifactKind
- revision.py
- CodeChangeService
- json
- attachments.py
- re
- ProcessResult
- CheckStatus
- Decision
- Table
- uuid
- MemoryChanges
- ListBaseline
- run
- test_pipeline_floci.py
- ArtifactScope
- DynamoSqsJobQueue
- subprocess
- BaselineError
- test_dependency_preparer.py
- test_session.py
- test_linux_sandbox_acceptance_script.py
- httpx
- test_lambda_handler.py
- base64
- BrowserSession
- browser/runner.py
- receive.py
- pytest
- ArtifactService
- dynamodb/__init__.py
- Outcome
- usage_store.py
- publisher.py
- test_dependency_inventory.py
- test_browser_e2e_local.py
- process.py
- test_baseline_reader.py
- GitHubTokenAuth
- Job
- test_source_coverage.py
- source_coverage.py
- DynamoMultiRepoStore
- test_credentials.py
- _Scanner
- test_login_adapter.py
- test_outcome_classification.py
- ReferenceRefusedError
- browser/test_evidence.py
- publish_rig
- argparse
- Settings
- make_rig
- DependencyFailureCode
- Approval
- test_intake_resolution.py
- ResolverEgress
- MetadataVerifier
- repair.py
- ArtifactMeta
- test_review_fixes.py
- keys.py
- stores.py
- test_lambda_package.py
- worker_app
- test_operations.py
- StoryContext
- jira/errors.py
- driver
- ManifestError
- test_tool_trace.py
- Worker
- SubprocessRunner
- test_browser_e2e_offline.py
- DockerWorkspaceRuntime
- test_slice5_security_fixes.py
- dynamodb/errors.py
- test_execution_adapters.py
- MemoryChangeStore
- templates.py
- test_java_image.py
- JiraIssue
- LocalFilesystemArtifactStore
- test_maven_dependency_preparer.py
- test_receive_webhook.py
- main.py
- FakeGitHub
- test_dead_jobs.py
- os
- frame_untrusted
- AwsClients
- SandboxLimits
- test_node_image.py
- delivered
- costs/report.py
- targets.py
- test_jira_webhook_simulator.py
- test_workflow_browser.py
- test_dependency_selection.py
- env_contract.py
- DestinationPolicy
- test_queue_stubbed.py
- test_run_issue.py
- test_result_capture.py
- test_result_capture_fix_wave2.py
- aws_lambda_function.webhook
- test_llm_provider.py
- test_revision_slots.py
- make_client
- test_delivery_and_report_retry.py
- test_workspace_limits.py
- ImplementationPlan
- GitHubRequestPolicy
- org.junit.jupiter.api.Test
- run_launcher
- FakeDriver
- test_transient_step_errors.py
- DockerSandbox
- usage.py
- graph.py
- DynamoChangeStore
- test_pytest_env.py
- aws_local_test.py
- PriceTable
- test_dependency_manifests.py
- test_proxy_ready_gate.py
- test_task_options_workflow.py
- revision_store.py
- recorded_prs
- fs.py
- Result
- jira/models.py
- test_portable_paths.py
- test_proxy.py
- test_execution_image.py
- test_makefile.py
- lambda_handler.py
- test_execution_release_candidate.py
- MavenDependencyToolchain
- DurableJiraReporter
- test_reference_search.py
- require_execution_image
- deploy_webhook_lambda_floci.py
- test_floci_deploy_scripts.py
- test_reference_hosts.py
- test_branch_format.py
- unit/test_composition.py
- redaction.py
- sandbox.py
- safety.py
- ConfigurationError
- Rig
- build_browser_tools
- aws/outputs.tf
- test_resolver_tls.py
- map_issue
- Any
- test_slice4_config.py
- test_maven_project.py
- WorkspaceMonitor
- json_response
- test_graphify_hook.py
- test_aws_clients.py
- .build
- test_publisher_revision.py
- CommentJira
- test_errors.py
- test_launcher_v2.py
- test_model_fallback.py
- test_checkpointer_dynamo.py
- test_node_dependency_toolchain.py
- CredentialError
- test_browser_release.py
- test_revision_webhook.py
- test_delivery_evidence.py
- CliStores
- test_env_scripts.py
- graphify-validation.yml
- test_checkpointer.py
- test_local_status.py
- test_release_enforcement.py
- FakeContext
- test_costs.py
- test_delivery_without_tests.py
- GateStatus
- jira_report_store.py
- .run_once
- to_rich_text
- test_workspace_reaper.py
- test_delivery_eligibility.py
- environment
- test_docker_workspace.py
- test_node_image_docker.py
- test_java_checks_docker.py
- test_resolver_tls_docker.py
- browser-image-release.yml
- node-image-release.yml
- test_report_attachment_section.py
- test_repair_cycles.py
- Architecture decisions (owner-approved 2026-11-25)
- JiraOutcomeReporter
- test_java_image_docker.py
- frame
- support/crash_worker.py
- test_stored_target.py
- test_java_coverage.py
- test_jira_architecture.py
- local_status.py
- test_validation_comment_lines.py
- DynamoDB data model, job model and checkpointer
- aws/variables.tf
- ._execute
- WorkflowRunner
- MemoryReportStore
- pipeline.py
- test_teardown_shield.py
- test_pipeline.py
- _env.sh
- test_story_and_reporting.py
- Multi-repository issues
- model.py
- ChangeStore
- destinations.py
- doctor.py
- test_private_policy.py
- test_workspace_limits_docker.py
- test_architecture.py
- test_execution_references.py
- ADR-021: Owner-scoped credentials and Jira-field-authoritative repository selection
- Local end-to-end run: one real Jira issue, one command
- test_workspace_reaper_dynamo.py
- test_composition_floci.py
- test_score.py
- test_doctor.py
- acceptance/report.py
- JobLease
- is_test_path
- test_webhook_ingress_policy.py
- Ctx
- test_node_workflow.py
- test_browser_image_release_workflow.py
- worker.tf
- test_sandbox_cleanup.py
- check_execution_image.py
- score.py
- publish
- publish
- test_workflow.py
- check_environment
- parse_task_options
- OwnerState
- ._serve
- Page
- logged_in_driver
- test_webhook_items.py
- Advanced: the default is fine
- with
- with
- with
- with
- floci
- test_agent_integration.py
- test_e2e_support.py
- test_settings_docs.py
- test_baseline_attribution.py
- AI Code Change Agent: High-Level Design
- ADR-010: Dynamic dependency provisioning by trusted infrastructure
- S2138: dynamic browser access (architecture)
- port
- linux-sandbox-acceptance.yml
- send
- execution/browser/__init__.py
- test_issue_targets.py
- pricing.py
- test_command_policy.py
- .execute
- steps
- esm/package.json
- issue_status
- ReportState
- FlakyQueue
- ._generate
- AI Code Change Agent: Low-Level Design
- test_tool_call_and_tool_result_round_trip_are_recorded_as_bedrock_floci
- egress_proxy.py
- Getting started: setup and run
- Code graph (Graphify)
- browser_app.py
- safe_prose
- test_jira_attachments.py
- test_workspace_limit_failure.py
- test_node_command_policy.py
- local/main.tf
- ts/package.json
- build_attachment_collector
- host_name_addresses
- pytest_env.py
- tests/conftest.py
- Tally
- ScriptedSteps
- test_table_schema.py
- 5. Queue and worker
- Docker debugging
- _SpaceArbiter
- execution-image-release.yml
- java-image-release.yml
- JobClaim
- AI Code Change Agent
- redact_sensitive
- PythonContainerToolchain
- history
- Browser
- test_the_session_cost_summary_runs_before_the_worker_executor_shuts_down
- Automated Jira-to-draft-PR pipeline
- Node.js execution (JavaScript and TypeScript, npm only)
- GitHub setup (personal access token)
- images
- scripts/__init__.py
- LlmCallRecord
- cjs/package.json
- test_a_deployment_that_configured_no_browser_image_starts_without_a_browser
- test_opaque_entries.py
- test_java_command_policy.py
- test_plan_test_paths.py
- Architecture
- Dynamic dependency provisioning
- Java execution (Maven only, JDK 21)
- Security model
- Jira webhook setup
- scripts/package.json
- compilerOptions
- FakeDependencies
- _snap
- Deploy ACCA
- How the project works (end to end)
- Python execution and documentation research
- _Port
- LLM API usage and cost tracking
- sitecustomize.py
- transient.py
- Handler
- _FakeApi
- AGENTS.md
- AWS deployment readiness
- floci
- _Signals
- .handle
- FakeSandboxes
- _java_rig
- _crash_naming_the_attempt
- test_check_image_present_reads_the_result_protocol_label
- ADR-012: LLM usage and cost ledger
- ADR-014: Floci as the local AWS emulator
- ADR-017: Jira Story attachments as multimodal agent input
- ADR-024: Platform-owned test result capture
- retry_delay_seconds
- build_cost_reporter
- StaticProfiles
- test_a_failed_refresh_never_shrinks_the_known_host_addresses
- Docker
- test_planning_provisions_requirements_behind_a_build_only_pyproject
- test_an_overtaken_last_attempt_resumes_the_recorded_attempt
- reference_sources.yaml
- Architecture documentation
- ADR-013-multi-repository-fan-out.md
- ADR-018: Host-bound browser credentials, a single login POST, screenshots the model can see, browser evidence
- Tracker
- test_acceptance_can_build_no_publisher_and_no_reporter
- test_snapshot_reads_the_parent_of_a_multi_repository_request
- provider_override.tf
- aws/.terraform.lock.hcl
- acca-prepare.sh
- webhook-ingress/.terraform.lock.hcl
- _strip_partial_header
- Calculator
- FakeReporter
- test_a_stale_parent_is_refused_before_any_model_run
- test_a_preparation_failure_before_the_agent_spends_no_slot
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

## Communities (465 total, 108 thin omitted)

### Community 0 - "runtime.py"
Cohesion: 0.01
Nodes (160): 7.8 Execution adapters, storable_text(), current_claim(), CommandBlockedError, ProtectedPathError, WorkspaceError, WorkspaceExistsError, WorkspaceNotFoundError (+152 more)

### Community 1 - "steps.py"
Cohesion: 0.02
Nodes (84): Future worker deployment (proposed, not implemented), 6.2 Steps (`orchestration/steps.py`), monitor(), MultiRepoBrief, StoryAttachmentNote, load_verified(), sha256_hex(), store_model() (+76 more)

### Community 2 - "AttemptStatus"
Cohesion: 0.02
Nodes (104): 5.1 Unit of work, AttemptListing, JobLeaseReader, RetryingService, AttemptGetter, AttemptStatusReader, Clock, ActiveAttemptError (+96 more)

### Community 3 - "CheckKind"
Cohesion: 0.02
Nodes (103): 7.1 Image, 7.2 Agent sandbox (one per phase), 7.4.2 Outcomes and aggregation, 7.4.3 Repair eligibility and routing, 7.4.5 Platform test result capture, 7.4.6 Source coverage, 7.4.7 Tests are opt-in, 7.4 Validation (+95 more)

### Community 4 - "typing"
Cohesion: 0.03
Nodes (25): StoryBrowserTarget, _utc_now(), BrowserProvider, _LeaseLost, _ShutdownCancelled, valid_github_token(), bind_log_context(), bound_log_context() (+17 more)

### Community 5 - "test_multirepo.py"
Cohesion: 0.04
Nodes (103): 11.5 Multi-repository parent and child, ChildStatus, ParentStatus, ReportClaim, CommentResult, declare(), artifact_service(), AttemptChanges (+95 more)

### Community 6 - "DependencyPolicyError"
Cohesion: 0.03
Nodes (83): DirEntry, failed_inventory(), LockfileRecord, ManifestRecord, PythonDeclaration, _scan(), scan_repository(), setup_cfg_declares_dependencies() (+75 more)

### Community 7 - "DependencyRequest"
Cohesion: 0.03
Nodes (31): encode_inputs(), MavenPreparer, project_digest(), DependencyBundle, DependencyPreparer, LockedPackage, MavenProjectFiles, NodeProjectFiles (+23 more)

### Community 8 - "FileChange"
Cohesion: 0.04
Nodes (104): Platform test result capture (ADR-024), ChangeOp, FileChange, TreeEntry, _names_changed_file(), changed_paths(), changeset(), expected_manifest() (+96 more)

### Community 9 - "RepositorySelectionError"
Cohesion: 0.03
Nodes (63): 3.3 Intake job (`code_change.intake`), 3.4 Repository resolution (live, PAT-authorised; no model), 3. Jira intake, Decision, check_repositories(), RepositoryAccess, named_reference(), plan_dependencies() (+55 more)

### Community 10 - "test_coding_agent.py"
Cohesion: 0.05
Nodes (79): AgentRunError, CodingAgent, CodingAgentConfig, transient_cause(), test_the_deep_agent_plans_and_implements_inside_the_real_sandbox(), png(), call(), ScriptedChatModel (+71 more)

### Community 11 - "ArtifactKind"
Cohesion: 0.03
Nodes (49): ArtifactError, ArtifactIntegrityError, ArtifactNotFoundError, ArtifactRedactionError, ArtifactTooLargeError, ArtifactKind, prepare_for_storage(), decode_meta() (+41 more)

### Community 12 - "revision.py"
Cohesion: 0.04
Nodes (27): 6.2 Refusal, retry and failure paths, 5.4 Retries and failure, 6.2.1 Review revision job (`code_change.revise`, ADR-022), JobRetryableError, CommentReader, PullRequestReader, RevisionConflictError, RevisionStore (+19 more)

### Community 13 - "CodeChangeService"
Cohesion: 0.04
Nodes (24): 2.2 Worker (`worker_app`, `composition.py:517-664`), 5.6 Job kinds, 8.5 Dead jobs: every DEAD path runs the job kind's hook, CodeChangeService, JobQueue, _blocked_report(), ChildContext, Coordinator (+16 more)

### Community 14 - "json"
Cohesion: 0.03
Nodes (58): docker(), main(), _part_size(), request_bytes(), _as_list(), _requirements(), _parse(), published_hashes() (+50 more)

### Community 15 - "attachments.py"
Cohesion: 0.04
Nodes (80): Budget, Candidate, check_content(), check_metadata(), context_budget_reason(), _dictionary_top_level(), estimated_tokens(), fits() (+72 more)

### Community 16 - "re"
Cohesion: 0.03
Nodes (71): test_compose_pins_the_console_to_loopback(), allowed(), run_prepare(), setting_names(), test_a_missing_java_manifest_does_not_break_the_plan_while_java_is_off(), test_artifacts_are_write_once(), test_every_environment_variable_the_stack_sets_is_a_setting(), test_java_is_optional_and_off_by_default() (+63 more)

### Community 17 - "ProcessResult"
Cohesion: 0.05
Nodes (77): ProcessResult, captured(), answer(), focus(), honest_response(), _launcher(), launcher_module(), payload() (+69 more)

### Community 18 - "CheckStatus"
Cohesion: 0.09
Nodes (84): CheckStatus, FakeRunner, _answer(), test_a_base_run_without_a_verdict_is_blocked_never_passed_or_failed(), test_a_base_tree_that_cannot_be_restored_is_blocked(), broken(), test_a_green_script_never_runs_on_the_base(), test_a_reset_that_leaves_the_tree_different_from_the_base_is_blocked_not_run() (+76 more)

### Community 19 - "Decision"
Cohesion: 0.07
Nodes (82): Decision, class_source_path(), ClassCounts, _count(), fresh_reports(), limit_exceeded(), _read_suite(), summarise() (+74 more)

### Community 20 - "Table"
Cohesion: 0.05
Nodes (73): JobStatus, _system_random(), Table, acli(), _job(), test_changes_approve_is_hash_bound_and_sends_the_resume_job(), test_costs_by_attempt_and_issue_from_the_dynamodb_ledger(), test_reports_and_the_dlq_are_observable_from_the_cli() (+65 more)

### Community 21 - "uuid"
Cohesion: 0.04
Nodes (51): MultiRepoBlockedError, declarations_of(), RepositoryMappingReader, resolve_summary(), _clean_ref(), declarations_for(), _match_name(), _parse() (+43 more)

### Community 22 - "MemoryChanges"
Cohesion: 0.06
Nodes (51): JobFailedError, IntakeHandler, test_an_attempt_transition_is_three_reads_and_one_transaction(), MemoryChanges, live_resolver(), UnregisteredRepositoryJira, test_a_table_writer_cannot_forge_replace_or_reuse_an_approval(), test_revocation_expiry_and_a_disallowed_actor_fail_closed() (+43 more)

### Community 23 - "ListBaseline"
Cohesion: 0.05
Nodes (69): WorkspaceStatus, dependency_args(), ContainerLimits, baseline(), created(), ListBaseline, make_runtime(), spec() (+61 more)

### Community 24 - "run"
Cohesion: 0.05
Nodes (79): FakePort, good_capture(), make(), make_open(), run(), test_a_click_that_leaves_the_story_site_blocks_reading_until_reopened(), test_a_failed_login_is_reported_and_attempts_are_limited(), test_a_failed_navigation_leaves_the_page_untrusted() (+71 more)

### Community 25 - "test_pipeline_floci.py"
Cohesion: 0.04
Nodes (55): docker(), Resources, KillOnFirstCall, main(), all_s3_objects(), assert_token_never_stored(), change_items(), child_implementation_script() (+47 more)

### Community 26 - "ArtifactScope"
Cohesion: 0.05
Nodes (46): ArtifactScope, ScopedArtifacts, AttachmentBundle, AttachmentCollector, AttachmentInput, AttachmentNote, _list(), _note() (+38 more)

### Community 27 - "DynamoSqsJobQueue"
Cohesion: 0.05
Nodes (25): encode_epoch_seconds(), encode_json(), encode_timestamp(), new_job(), NewJob, _code(), _Duplicate, DynamoSqsJobQueue (+17 more)

### Community 28 - "subprocess"
Cohesion: 0.04
Nodes (50): docker_ready(), gh_check(), _docker(), docker_ready(), pytest_collection_modifyitems(), _delete_bucket(), _delete_queues(), _delete_tables() (+42 more)

### Community 29 - "BaselineError"
Cohesion: 0.06
Nodes (33): 7.3 Workspace baseline (no git clone), BaselineReaders, opaque_reason(), OpaqueEntry, ProviderRepository, RepositoryBaselineReader, VerifiedBaseline, BaselineError (+25 more)

### Community 30 - "test_dependency_preparer.py"
Cohesion: 0.06
Nodes (57): WheelVerification, PublishedVerifier, StaticEgress, test_every_dependency_container_shares_the_limits_including_the_ca_reader(), test_resolver_and_installer_carry_cpu_nofile_and_fsize_limits(), test_the_dependency_containers_run_by_the_image_id_they_were_keyed_under(), test_the_installer_may_write_files_larger_than_the_wheel_download_cap(), value_after() (+49 more)

### Community 31 - "test_session.py"
Cohesion: 0.07
Nodes (64): BrowserLimits, BrowserSessionError, test_a_network_listing_failure_fails_the_session_closed(), test_deeply_nested_runner_output_is_an_invalid_response_not_a_crash(), test_every_docker_network_gateway_and_the_owner_cidrs_reach_the_proxy(), test_more_than_the_inspect_chunk_of_networks_is_covered_and_a_huge_count_fails(), test_session_ids_are_96_bits_and_tmpfs_is_nodev(), test_the_session_passes_only_this_jobs_targets_to_the_proxy_container() (+56 more)

### Community 32 - "test_linux_sandbox_acceptance_script.py"
Cohesion: 0.06
Nodes (61): _docker(), engine_facts(), fingerprint(), genuineness_reasons(), image_identity(), main(), _options(), Profile (+53 more)

### Community 33 - "httpx"
Cohesion: 0.06
Nodes (59): classify(), GitHubRateLimitedError, http_date_epoch(), requests_left(), retry_after_seconds(), pat_auth(), client(), handle() (+51 more)

### Community 34 - "test_lambda_handler.py"
Cohesion: 0.09
Nodes (67): reset(), http_api_event(), body_bytes(), headers(), payload(), InMemoryWebhookRepository, call(), error_code() (+59 more)

### Community 35 - "base64"
Cohesion: 0.04
Nodes (40): task_message(), count_tokens(), media_block(), media_tokens(), summarization_token_counter(), decode_inputs(), encode_inputs(), build_jira_reader() (+32 more)

### Community 36 - "BrowserSession"
Cohesion: 0.08
Nodes (54): BrowserCommandError, BrowserSession, _finish(), bodies(), login(), _requirements(), test_a_307_or_308_answer_to_the_login_post_never_repeats_the_password(), test_a_get_redirect_chain_to_a_state_changing_path_never_reaches_it() (+46 more)

### Community 37 - "browser/runner.py"
Cohesion: 0.05
Nodes (27): redact(), _changes_state(), _cookie_domain_matches(), _error(), _fixed_point(), _handle(), _host_of(), _key_names() (+19 more)

### Community 38 - "receive.py"
Cohesion: 0.05
Nodes (45): 3.1 Webhook verification (Lambda), adf_text(), _Comment, comment_content_sha256(), comment_event(), _CommentAuthor, CommentEvent, _CommentEvent (+37 more)

### Community 39 - "pytest"
Cohesion: 0.05
Nodes (53): runtime_image(), DirectoryBaseline, base(), test_a_fifo_in_a_tree_never_blocks_a_read_or_a_write(), test_create_never_overwrites_and_modify_needs_an_existing_file(), test_directory_baseline_refuses_symlinks_and_oversize_trees(), test_directory_baseline_streams_files_and_skips_git(), test_manifest_hashes_files_and_fails_closed_on_special_entries() (+45 more)

### Community 40 - "ArtifactService"
Cohesion: 0.07
Nodes (52): ArtifactService, encrypted_pdf(), pdf(), png_of_size(), artifacts(), att(), collector(), issue() (+44 more)

### Community 41 - "dynamodb/__init__.py"
Cohesion: 0.05
Nodes (23): 4.1 Tables, 4.2 Index usage, 4.4 Conditional writes, `row_version` and transactions, 4.5 Idempotency guards, 4.6 Transactional outbox, 4.8 TTL and retention, 4. Persistence, DocumentTooLargeError (+15 more)

### Community 42 - "Outcome"
Cohesion: 0.07
Nodes (48): 3.2 Dedupe and enqueue (one transaction), DeliveryIdReused, Outcome, PersistenceError, ReceivedDelivery, _comment_taken(), _CommentTaken, _delivery_exists() (+40 more)

### Community 43 - "usage_store.py"
Cohesion: 0.06
Nodes (40): AttemptPointers, decode_decimal(), decode_enum(), decode_int(), decode_json(), decode_uuid(), encode_decimal(), CorruptItemError (+32 more)

### Community 44 - "publisher.py"
Cohesion: 0.07
Nodes (27): 8. GitHub integration, DeliveryError, DeliveryReceipt, DeliveryRequest, DeliveryStep, PullRequestState, tree_hash(), blob_sha() (+19 more)

### Community 45 - "test_dependency_inventory.py"
Cohesion: 0.07
Nodes (63): inventory_summary(), RepositoryInventory, inventory_repository_tree(), _bytes(), _codes(), _config(), _dump(), _excluded() (+55 more)

### Community 46 - "test_browser_e2e_local.py"
Cohesion: 0.08
Nodes (42): tools(), evidence_context(), framed(), non_get(), _nothing_left_behind(), _requirements(), rig_with(), run_agent() (+34 more)

### Community 47 - "process.py"
Cohesion: 0.04
Nodes (23): _reap_browser_orphans(), target_sites(), DockerBrowserProvider, _docker(), Duplex, _labels(), _ProcessDuplex, reap_orphans() (+15 more)

### Community 48 - "test_baseline_reader.py"
Cohesion: 0.08
Nodes (60): blob_bytes(), commit(), git(), reader_rig(), ReaderRig, add_member(), run(), copy_all() (+52 more)

### Community 49 - "GitHubTokenAuth"
Cohesion: 0.04
Nodes (25): ProviderRepositoryState, RepositoryAccessError, _NoToken, GitHubTokenAuth, GitHubRequestBudgetError, _int_header(), job_grants(), response_message() (+17 more)

### Community 50 - "Job"
Cohesion: 0.07
Nodes (46): Job, _dead(), job(), MemoryQueue, _ok(), _retry(), _RetryAfter, _slow() (+38 more)

### Community 51 - "test_source_coverage.py"
Cohesion: 0.08
Nodes (54): runs_tests(), work_tree_edited(), answer(), on_run(), run(), run_cli(), outcome_for(), answer() (+46 more)

### Community 52 - "source_coverage.py"
Cohesion: 0.06
Nodes (40): _aliases(), _argument(), _checked(), _dotted(), _hides_failure(), _ignored(), _literal(), _may_not_pass() (+32 more)

### Community 53 - "DynamoMultiRepoStore"
Cohesion: 0.08
Nodes (33): snapshot(), ReportState, parent(), _child_values(), DynamoMultiRepoStore, _in(), _Refused, all_items() (+25 more)

### Community 54 - "test_credentials.py"
Cohesion: 0.10
Nodes (59): load_credentials(), code_of(), doc(), entry(), load_doc(), test_a_directory_instead_of_a_file_is_refused(), test_a_duplicate_host_inside_one_entry_is_refused(), test_a_fifo_is_not_a_regular_file() (+51 more)

### Community 55 - "_Scanner"
Cohesion: 0.06
Nodes (17): ExcludedPath, _Facts, InventoryReader, _join(), load_ini(), _load_json(), _load_toml(), _manifest_root() (+9 more)

### Community 56 - "test_login_adapter.py"
Cohesion: 0.09
Nodes (55): BrowserEvidenceContext, BrowserToolError, b64(), BrokenArtifacts, corrupted(), FakeSession, new_scope(), opened() (+47 more)

### Community 57 - "test_outcome_classification.py"
Cohesion: 0.08
Nodes (62): classify(), _artifacts(), classify_captured(), classify_run(), rec(), _records(), _result(), run_pytest() (+54 more)

### Community 58 - "ReferenceRefusedError"
Cohesion: 0.05
Nodes (36): ReferenceRefusedError, HttpReferenceFetcher, _Text, fetcher(), html_to_text(), ok(), test_a_configured_redirect_limit_is_honoured(), once() (+28 more)

### Community 59 - "browser/test_evidence.py"
Cohesion: 0.07
Nodes (54): BrowserEvidenceSink, _check_pixel_stream(), _check_png(), _chunk_length_ok(), EvidenceStoreError, _one_line(), safe_page_url(), safe_title() (+46 more)

### Community 60 - "publish_rig"
Cohesion: 0.08
Nodes (53): DeliveryTarget, Fault, publish_rig(), test_an_open_pull_request_at_another_commit_is_never_taken_over(), test_the_default_branch_is_never_written_even_if_it_looks_like_ours(), base_request(), NoNetwork, posts() (+45 more)

### Community 61 - "argparse"
Cohesion: 0.06
Nodes (29): _document(), run_github(), _text(), _verify(), build_github_auth(), _policy_parser(), GitHubAuthError, rate_limited() (+21 more)

### Community 62 - "Settings"
Cohesion: 0.05
Nodes (17): Branch names, Configuration (environment contract), Local only: not settings, Repository mapping and the GitHub token, Settings you set, _load_settings(), build_workspace_reaper(), workspace_reap_policy() (+9 more)

### Community 63 - "make_rig"
Cohesion: 0.09
Nodes (45): make_rig(), _container(), durable(), FakePreparer, kinds(), plan_with(), _quality_profile(), run() (+37 more)

### Community 64 - "DependencyFailureCode"
Cohesion: 0.09
Nodes (51): _bound(), _check_engines(), detect_node_project(), _json_object(), _lower(), _names(), _next(), node_range_allows() (+43 more)

### Community 65 - "Approval"
Cohesion: 0.05
Nodes (13): open_change_service(), retry_concurrent(), wrapper(), retry_delay(), actor_allowed(), _approval_payload(), ApprovalAuthority, format_timestamp() (+5 more)

### Community 66 - "test_intake_resolution.py"
Cohesion: 0.07
Nodes (42): ProfileReader, builtin_profile(), node_profile(), repo_state(), ScriptedAccess, mapping_item(), test_a_stale_builtin_profile_id_is_actionable(), test_the_builtin_profile_is_read_by_its_version_id() (+34 more)

### Community 67 - "ResolverEgress"
Cohesion: 0.06
Nodes (29): _names(), NodeDependencyToolchain, NodePreparer, build_dependency_preparer(), build_node_dependency_toolchain(), NodeLock, egress_hosts(), ResolverEgress (+21 more)

### Community 68 - "MetadataVerifier"
Cohesion: 0.06
Nodes (32): 7.5 Dependency provisioning and egress proxy, attested_files(), _https_fetch(), _is_tls_failure(), MetadataVerifier, trust_context(), fetcher(), json_page() (+24 more)

### Community 69 - "repair.py"
Cohesion: 0.06
Nodes (47): 1. Daily commands, 3. How to read a failed issue, 4. Issue attachments: skipped files and attachment failures, 5. Why the draft PR line can be empty in `run-issue`, 6. Workspace limits and the workspace reaper, 7. Agent loop: repair cycles, budgets and retries, 8. Review revisions (`/revise`, ADR-022), Commit identity (+39 more)

### Community 70 - "ArtifactMeta"
Cohesion: 0.07
Nodes (9): ArtifactMeta, ArtifactStore, _prefix(), S3Backdoor, TestS3StoreContract, ArtifactBackdoor, ArtifactStoreContract, FailingArtifacts (+1 more)

### Community 71 - "test_review_fixes.py"
Cohesion: 0.06
Nodes (41): _body_length(), parse_request(), split_authority(), SecretPort, artifacts(), big(), Captures, chunk() (+33 more)

### Community 72 - "keys.py"
Cohesion: 0.10
Nodes (47): 4.3 Entities and key patterns, encode_uuid(), _Refused, active_attempt_guard(), agent_thread(), approval(), approval_prefix(), approval_revocation() (+39 more)

### Community 73 - "stores.py"
Cohesion: 0.08
Nodes (26): repository_mappings(), _default_store(), _run(), run_mappings(), build_repository_mappings(), normalise_keyword(), RepositoryMapping, _text() (+18 more)

### Community 74 - "test_lambda_package.py"
Cohesion: 0.07
Nodes (37): application_files(), archive_contents(), build_package(), check_no_secret_names(), collect_site_files(), _install_dependencies(), main(), module_closure() (+29 more)

### Community 75 - "worker_app"
Cohesion: 0.06
Nodes (33): build_github_policy(), build_sandbox_manager(), build_workspace_runtime(), dependency_root(), execution_adapters(), execution_families(), parent_report_dead(), validation_engine() (+25 more)

### Community 76 - "test_operations.py"
Cohesion: 0.08
Nodes (29): FakeChanges, FakeQueue, FakeStores, local(), run(), _Sts, test_a_decision_wakes_the_workflow_through_the_dynamodb_job_queue(), test_a_reason_that_is_empty_multi_line_or_too_long_is_refused() (+21 more)

### Community 77 - "StoryContext"
Cohesion: 0.08
Nodes (44): Do the role and description reach the agent?, StoryContext, _attachments_text(), _browser_block(), implementation_system(), implementation_task(), _known(), _multi_repo_block() (+36 more)

### Community 78 - "jira/errors.py"
Cohesion: 0.07
Nodes (22): Flow, run(), JiraAuthenticationError, JiraIntegrationError, JiraInvalidIssueReferenceError, JiraIssueNotFoundError, JiraPermissionError, JiraRateLimitError (+14 more)

### Community 79 - "driver"
Cohesion: 0.06
Nodes (37): 14. Slice 2: the browser runtime (implemented and verified on real Docker), secret_variants(), granted(), post(), PostRoute, test_a_route_decision_that_raises_is_a_refusal_never_a_hang(), test_a_valid_login_reaches_the_driver_with_the_default_timeout(), test_credentials_are_scrubbed_from_every_output_the_page_can_influence() (+29 more)

### Community 80 - "ManifestError"
Cohesion: 0.07
Nodes (33): image_label(), _ImageManifest, _load(), load_node_release_manifest(), load_release_manifest(), ManifestError, _no_duplicates(), NodeReleaseManifest (+25 more)

### Community 81 - "test_tool_trace.py"
Cohesion: 0.05
Nodes (28): 6.1 LangGraph workflow graph, 6.5 Model providers, 6.7 Tracing, 6. Agent orchestration, Failure policy, Known live-provider limits (not verified live), Multimodal Jira attachments (design), Not in scope (+20 more)

### Community 82 - "Worker"
Cohesion: 0.06
Nodes (11): _cancelled_by(), _code(), _correlation_ids(), _lost(), Worker, test_a_dead_hook_cut_off_by_the_maintenance_budget_counts_as_a_failure(), test_a_job_claimed_after_stop_is_given_back_with_its_attempt(), test_the_dispatcher_relays_on_its_interval_and_sweeps_on_its_own() (+3 more)

### Community 83 - "SubprocessRunner"
Cohesion: 0.10
Nodes (40): SubprocessRunner, _docker_run(), inspect(), _java_sandbox(), mounts(), networks(), _node_sandbox(), test_a_browser_failure_leaves_nothing_of_either_runtime_behind() (+32 more)

### Community 84 - "test_browser_e2e_offline.py"
Cohesion: 0.08
Nodes (31): credentials_file(), anthropic_over_fake_http(), FakeSession, image_sha(), OfflineProvider, passwords(), RealPlanner, scope_of() (+23 more)

### Community 85 - "DockerWorkspaceRuntime"
Cohesion: 0.09
Nodes (8): OwnershipReader, ReapPolicy, DockerWorkspaceRuntime, kill(), _empty_directory(), _lexists(), _uuid_or_none(), _workspace_dirs()

### Community 86 - "test_slice5_security_fixes.py"
Cohesion: 0.07
Nodes (37): code_of(), decide(), driver_with_context(), entry(), FakeGuard, hop(), _LoginPage, nav() (+29 more)

### Community 87 - "dynamodb/errors.py"
Cohesion: 0.07
Nodes (14): Classified, classify(), _classify_cancellation(), _Kind, resolve_failure(), RetryPolicy, terminal_error(), transport_error() (+6 more)

### Community 88 - "test_execution_adapters.py"
Cohesion: 0.10
Nodes (36): Behaviour before this ADR (C2), CommandSpec, Indexing, Limits, _Strict, dependency_preparation(), python_profile(), test_dependencies_that_need_network_are_reported_not_enabled() (+28 more)

### Community 89 - "MemoryChangeStore"
Cohesion: 0.05
Nodes (14): ChangeUnitOfWork, MemoryChangeStore, MemoryChangeUow, _State, assigned(), LosingRaces, lost(), Sleeps (+6 more)

### Community 90 - "templates.py"
Cohesion: 0.07
Nodes (33): builtin_profile_document(), java_profile(), java_profile_document(), node_profile_document(), profile_version_id_for_language(), standard_profile(), _check(), baseline() (+25 more)

### Community 91 - "test_java_image.py"
Cohesion: 0.08
Nodes (39): load_java_release_manifest(), _dockerfile(), _inspect(), _manifests(), Probe, _prod(), _s(), _start() (+31 more)

### Community 92 - "JiraIssue"
Cohesion: 0.06
Nodes (24): 10. Local POC demo on Floci, JiraIssue, JiraRichText, acceptance_criteria(), Story, story_of(), FakeComments, add_tests_fields() (+16 more)

### Community 93 - "LocalFilesystemArtifactStore"
Cohesion: 0.08
Nodes (22): ArtifactStorageError, _refuse(), storage_root_diagnostic(), LocalFilesystemArtifactStore, _private_dir(), _read_file(), artifacts(), artifacts() (+14 more)

### Community 94 - "test_maven_dependency_preparer.py"
Cohesion: 0.10
Nodes (37): project_request(), project_request(), classify_maven_failure(), maven_settings_xml(), mounts(), FakeDocker, preparer(), test_a_cached_bundle_is_reused() (+29 more)

### Community 95 - "test_receive_webhook.py"
Cohesion: 0.10
Nodes (36): RejectionCode, VerificationResult, JiraCloudSignatureVerifier, sign(), make(), reject_code(), test_content_type_must_be_json(), test_delivery_id_missing_or_malformed_rejected() (+28 more)

### Community 96 - "main.py"
Cohesion: 0.07
Nodes (24): add_acceptance_parser(), run_acceptance(), add_github_parser(), build_parser(), main(), add_mappings_parser(), run(), _report() (+16 more)

### Community 97 - "FakeGitHub"
Cohesion: 0.09
Nodes (5): forward_head(), is_upgrade(), Request, MultiHub, FakeGitHub

### Community 98 - "test_dead_jobs.py"
Cohesion: 0.10
Nodes (29): intake_report_id(), attempt_in(), dead(), durable_intake(), FakeChild, FakeCoordinator, FakeStore, FlakyStore (+21 more)

### Community 99 - "os"
Cohesion: 0.06
Nodes (23): encode_frame(), _fail(), _final(), id_hash(), id_key(), ids_digest(), _inside(), main() (+15 more)

### Community 100 - "frame_untrusted"
Cohesion: 0.06
Nodes (26): Multi-repository, research and cost guards (2026-11-26), ADR-011: Harness-side reference fetching for the coding agent, Alternatives, Context, Decision, Security implications, Verification (2026-11-26), External integrations (+18 more)

### Community 101 - "AwsClients"
Cohesion: 0.07
Nodes (28): 8.2 Flows, AWS services (DynamoDB, SQS, S3), ADR-015: DynamoDB, SQS and S3 as the application's persistence, Bedrock through Floci: canary (2026-11-27, owner-approved), Consequences, Context, Decision, Rejected alternatives (+20 more)

### Community 102 - "SandboxLimits"
Cohesion: 0.07
Nodes (25): sandbox_run_argv(), SandboxLimits, SandboxManager, _docker(), docker_ready(), _exec(), maven_ready(), sandbox() (+17 more)

### Community 103 - "test_node_image.py"
Cohesion: 0.08
Nodes (34): _dockerfile(), _fresh_manifest_cache(), _inspect(), _manifests(), Probe, _prod(), _s(), _start() (+26 more)

### Community 104 - "delivered"
Cohesion: 0.10
Nodes (40): delivered(), paused_at_final(), test_a_blocked_revision_leaves_the_pull_request_untouched_and_spends_no_repair(), test_a_closed_or_merged_pull_request_is_refused(), test_a_comment_whose_author_differs_from_the_signed_event_is_refused(), test_a_crash_after_the_attempt_started_resumes_it_and_never_starts_another(), test_a_dead_job_after_the_attempt_started_ends_and_reports_it(), test_a_deleted_or_invisible_comment_is_refused() (+32 more)

### Community 105 - "costs/report.py"
Cohesion: 0.08
Nodes (23): CostQuery, CostRow, _line(), session_summary(), task_report(), Totals, totals(), CostReporter (+15 more)

### Community 106 - "targets.py"
Cohesion: 0.10
Nodes (41): BrowserTarget, _canonical_target_host(), extract_targets(), _label_before(), normalize_url(), NormalizedUrl, Outcome, _rank() (+33 more)

### Community 107 - "test_jira_webhook_simulator.py"
Cohesion: 0.09
Nodes (28): build_event(), check_story(), fetch_issue(), main(), printable(), RefusedError, require_loopback(), serialize() (+20 more)

### Community 108 - "test_workflow_browser.py"
Cohesion: 0.10
Nodes (33): browser_for_phase(), _target_hosts(), _events(), test_a_cleanup_failure_after_the_agent_finished_is_still_closed_and_finished(), test_a_finished_run_logs_started_with_sorted_hosts_then_closed(), test_a_session_that_cannot_start_logs_neither_started_nor_closed(), test_an_agent_failure_is_logged_as_not_finished_and_still_propagates(), test_nothing_is_logged_without_a_provider_or_targets() (+25 more)

### Community 109 - "test_dependency_selection.py"
Cohesion: 0.11
Nodes (42): discover(), _names(), _refused(), test_a_conflict_between_requirements_and_pyproject_groups_surfaces(), test_a_dependency_bearing_or_unparseable_setup_cfg_alone_blocks(), test_a_dev_only_requirements_file_keeps_the_pyproject_selection(), test_a_hostile_setup_cfg_line_is_parsed_in_linear_time(), test_a_huge_dotted_key_is_refused_quickly() (+34 more)

### Community 110 - "env_contract.py"
Cohesion: 0.09
Nodes (21): main(), DotenvFile, empty_is_unset_keys(), Entry, _env_name(), EnvFileError, forbidden_when_deployed(), _markers() (+13 more)

### Community 111 - "DestinationPolicy"
Cohesion: 0.08
Nodes (25): _browser_policy(), DestinationPolicy, decide(), _policy(), _ports(), Verdict, test_an_owner_denied_host_also_denies_its_subdomains_and_cidrs_are_honoured(), test_the_host_addresses_the_runtime_gives_the_container_are_collected() (+17 more)

### Community 112 - "test_queue_stubbed.py"
Cohesion: 0.14
Nodes (38): serialize_item(), claimed(), _client(), condition_failed(), FixedClock, job_item(), message(), receive() (+30 more)

### Community 113 - "test_run_issue.py"
Cohesion: 0.14
Nodes (33): attachment_preview(), preflight(), keyword_for(), test_run_issue_preflight_prints_the_live_fix_without_registering(), test_the_suggested_verify_command_parses_with_the_real_cli(), _adf(), _denied(), _Fleet (+25 more)

### Community 114 - "test_result_capture.py"
Cohesion: 0.11
Nodes (40): extract_frame(), _remove_frames(), node_hash(), _base(), _focus(), _node(), _raw(), _run_with() (+32 more)

### Community 115 - "test_result_capture_fix_wave2.py"
Cohesion: 0.12
Nodes (36): id_hashes(), _baseline(), _collect(), _extract(), _partial(), test_a_baseline_with_collection_errors_keeps_the_files_that_collected(), test_a_change_that_repairs_a_collection_error_passes(), test_a_changed_plugin_file_or_an_incomplete_plugin_list_forces_the_check() (+28 more)

### Community 116 - "aws_lambda_function.webhook"
Cohesion: 0.09
Nodes (43): aws_apigatewayv2_api.webhook, aws_apigatewayv2_integration.webhook, aws_apigatewayv2_route.jira, aws_apigatewayv2_stage.default, aws_cloudwatch_log_group.function, aws_iam_role_policy.webhook, aws_iam_role_policy.webhook_secret, aws_iam_role.webhook (+35 more)

### Community 117 - "test_llm_provider.py"
Cohesion: 0.10
Nodes (32): main(), require_worker_environment(), build_chat_model(), bedrock(), floci_bedrock(), s(), test_an_empty_bedrock_endpoint_means_real_bedrock(), test_anthropic_builds_the_claude_api_model_without_a_network_call() (+24 more)

### Community 118 - "test_revision_slots.py"
Cohesion: 0.11
Nodes (33): before_start(), _overlapped(), start_attempt(), _set(), test_a_change_before_the_agent_starts_runs_no_model_and_spends_no_slot(), test_a_crash_before_the_record_names_its_attempt_adopts_that_attempt(), test_a_dead_job_before_the_agent_releases_the_reservation_once(), test_a_duplicate_job_of_a_refused_revision_changes_nothing() (+25 more)

### Community 119 - "make_client"
Cohesion: 0.08
Nodes (30): jira_reader(), make_client(), _get(), test_backoff_is_capped(), test_connection_error_retried_then_unavailable(), test_logs_never_contain_secrets(), test_malformed_json(), test_non_json_content_type_rejected() (+22 more)

### Community 120 - "test_delivery_and_report_retry.py"
Cohesion: 0.09
Nodes (19): recovery_for(), RetryQueue, worker_for(), automatic_rig(), failing_validation(), FailingReporter, status(), test_a_dead_hook_whose_failure_report_cannot_be_saved_is_listed_again() (+11 more)

### Community 121 - "test_workspace_limits.py"
Cohesion: 0.08
Nodes (29): _open_fds(), _sandbox(), _swap_on_open(), test_a_crash_mid_write_leaves_no_partial_file(), test_a_directory_replaced_by_a_file_mid_scan_is_skipped(), test_a_directory_swapped_for_a_symlink_mid_scan_is_never_followed(), test_a_failed_delete_is_quarantined_and_never_reported_clean(), test_a_phase_that_finishes_cleanly_returns_its_result() (+21 more)

### Community 122 - "ImplementationPlan"
Cohesion: 0.08
Nodes (19): 4.7 Checkpoints and S3 offload, 6.4 The Deep Agent, 9.4 Configuration (approved), Compatibility test, AgentRunUsage, ImplementationPlan, ImplementationReport, PlannedChange (+11 more)

### Community 123 - "GitHubRequestPolicy"
Cohesion: 0.06
Nodes (14): DeliveryPublisher, DeliveryPublishers, build_delivery_publishers(), commit_identity(), GitHubRequestPolicy, RateLimit, CommitIdentity, publishers() (+6 more)

### Community 124 - "org.junit.jupiter.api.Test"
Cohesion: 0.06
Nodes (14): Calculator, CalculatorTest, Calculator, CalculatorTest, Calculator, CalculatorTest, Calculator, CalculatorTest (+6 more)

### Community 125 - "run_launcher"
Cohesion: 0.15
Nodes (37): LauncherRun, run_launcher(), frame_of(), test_a_collect_only_configuration_executes_nothing(), test_a_fabricated_summary_after_the_session_is_ignored(), test_a_hookwrapper_rewriting_reports_is_a_known_forgery(), test_a_large_output_cannot_push_the_frame_away(), test_a_test_error_is_recorded_as_error() (+29 more)

### Community 126 - "FakeDriver"
Cohesion: 0.14
Nodes (26): FakeDriver, one(), req(), run(), test_bad_arguments(), test_bad_ids_are_invalid_request_with_null_id(), test_close_ends_the_loop_and_later_requests_are_not_answered(), test_driver_errors_keep_their_code() (+18 more)

### Community 127 - "test_transient_step_errors.py"
Cohesion: 0.10
Nodes (29): agent_error(), anthropic_status(), at_implement_model(), at_implement_store(), at_plan_jira(), at_plan_model(), at_prepare(), at_validate_dynamodb() (+21 more)

### Community 128 - "DockerSandbox"
Cohesion: 0.06
Nodes (10): Revision slots (2026-12-08), Review revisions (ADR-022), _is_bad_request(), _is_request_too_large(), _log_attachments_sent(), request_size(), _without(), StoryAttachment (+2 more)

### Community 129 - "usage.py"
Cohesion: 0.08
Nodes (16): 6.6 Cost ledger and budget, Capture, Persistence and idempotency, Runaway-cost guards (any model), BudgetExceededError, BudgetGuard, extract_usage(), _int() (+8 more)

### Community 130 - "graph.py"
Cohesion: 0.12
Nodes (6): Nodes, _out(), WorkflowSteps, after(), after_validate(), WorkflowState

### Community 131 - "DynamoChangeStore"
Cohesion: 0.10
Nodes (13): _approval(), _attempt(), DynamoChangeStore, _listing(), _opt_int(), _opt_str(), _opt_uuid(), _plain() (+5 more)

### Community 132 - "test_pytest_env.py"
Cohesion: 0.13
Nodes (31): 7.4.1 Pytest plugins, pytest_env(), install(), addopts(), async_project(), container_env(), dist(), repo() (+23 more)

### Community 133 - "aws_local_test.py"
Cohesion: 0.10
Nodes (20): check(), check_instance(), check_resources(), check_sandbox(), check_webhook_to_worker(), post(), check_worker(), Instance (+12 more)

### Community 134 - "PriceTable"
Cohesion: 0.09
Nodes (15): bedrock_base_model(), CallCost, ModelPricing, PriceTable, TokenUsage, UsageTracker, build_price_table(), test_bedrock_usage_and_ids_are_understood() (+7 more)

### Community 135 - "test_dependency_manifests.py"
Cohesion: 0.12
Nodes (36): discover_repository_dependencies(), discover_dependencies_from_files(), _reqs(), test_a_constraint_incompatible_with_a_requirement_is_a_conflict(), test_an_unsafe_lock_wins_over_an_unobtainable_target(), test_discover_dependencies_from_files_and_merge(), test_in_memory_mapping_reader_dot_slash_normalization(), test_in_memory_mapping_reader_limits_utf8_and_missing_include() (+28 more)

### Community 136 - "test_proxy_ready_gate.py"
Cohesion: 0.11
Nodes (21): BrowserProxy, HostAddresses, main(), fake_dns(), make_proxy(), make(), failing(), started() (+13 more)

### Community 137 - "test_task_options_workflow.py"
Cohesion: 0.15
Nodes (29): _patch_baseline_files(), assert_reported_untested(), latest_report(), OptionsJira, ran_tests(), RefusingPreparer, rig_with(), run() (+21 more)

### Community 139 - "revision_store.py"
Cohesion: 0.11
Nodes (22): DynamoRevisionStore, _opt_str(), _refused(), _Refused, revision_from_item(), _slot_taken(), _SlotRefused, _SlotTaken (+14 more)

### Community 140 - "recorded_prs"
Cohesion: 0.10
Nodes (26): draft_pr_lines(), final_lines(), Plan, recorded_prs(), RecordedPr, run(), _run(), Snapshot (+18 more)

### Community 141 - "fs.py"
Cohesion: 0.09
Nodes (20): 7.7 Workspace limits, meta.json and the reaper, InvalidChangeError, UnsupportedEntryError, _chmod_dir_nofollow(), delete_file(), _disk_bytes(), exists_regular(), free_bytes() (+12 more)

### Community 142 - "Result"
Cohesion: 0.10
Nodes (6): BrowserDriver, _dispatch(), _parse_args(), RunnerError, test_a_header_value_is_reduced_to_a_plain_code(), test_the_proxy_refusal_headers_become_clear_errors()

### Community 143 - "jira/models.py"
Cohesion: 0.10
Nodes (20): JiraAttachment, JiraComment, JiraCommentList, JiraCustomField, JiraProject, JiraUser, _Model, JiraIssueReader (+12 more)

### Community 144 - "test_portable_paths.py"
Cohesion: 0.12
Nodes (30): find_repository_root(), ensure_private_root(), checkout(), make_checkout(), notes(), settings(), test_a_dangling_var_symlink_is_not_replaced(), test_a_fresh_clone_gets_a_private_var_and_a_usable_workspace_root() (+22 more)

### Community 145 - "test_proxy.py"
Cohesion: 0.13
Nodes (25): fetch(), get(), ok(), start_server(), test_a_connect_timeout_is_a_502_not_a_hang(), test_a_long_one_way_download_is_not_cut_by_the_quiet_client_side(), test_a_redirect_is_a_new_request_and_is_judged_on_its_own(), test_a_server_that_never_answers_is_cut_off_at_the_idle_timeout() (+17 more)

### Community 146 - "test_execution_image.py"
Cohesion: 0.10
Nodes (25): _dockerfile(), FakeDocker, LabelledDocker, launcher_protocol(), _run(), _settings(), test_an_image_built_before_the_result_protocol_is_outdated_and_rebuilt(), test_an_image_with_the_current_protocol_is_present_and_not_rebuilt() (+17 more)

### Community 147 - "test_makefile.py"
Cohesion: 0.13
Nodes (30): _cli(), _parsed(), _phony(), _recipe(), _repo_make(), _targets(), test_acceptance_cleans_up_on_any_exit(), test_approval_key_prints_a_new_key_and_writes_nothing() (+22 more)

### Community 148 - "lambda_handler.py"
Cohesion: 0.10
Nodes (20): 12.2 Cross-field rules (`core/config.py:343-453`), 1.1 Package tree, 1.2 Entry points, 1. Repository and module architecture, 2.1 Webhook Lambda (`ingress`), error_body(), result_body(), _event_parts() (+12 more)

### Community 149 - "test_execution_release_candidate.py"
Cohesion: 0.12
Nodes (26): _browser_runtime(), build_candidate(), CandidateError, _inspect(), main(), _run_chrome(), JavaReleaseManifest, browser_docker() (+18 more)

### Community 150 - "MavenDependencyToolchain"
Cohesion: 0.11
Nodes (22): decode_inputs(), MavenDependencyToolchain, _listing(), prepared(), Prepared, preparer(), recording(), SnoopingRunner (+14 more)

### Community 151 - "DurableJiraReporter"
Cohesion: 0.08
Nodes (3): DurableJiraReporter, JiraReportStore, _Missing

### Community 152 - "test_reference_search.py"
Cohesion: 0.12
Nodes (23): SearchHit, SearchResult, AnthropicDocumentSearch, FakeMessages, FakeSearcher, provider(), result_block(), test_a_billed_search_error_is_recorded_and_refused_to_the_agent() (+15 more)

### Community 153 - "require_execution_image"
Cohesion: 0.09
Nodes (22): require_execution_image(), _require_python_image_state(), _has_digest(), image_identity_state(), Docker, _settings(), test_a_different_image_id_is_a_mismatch(), test_a_digest_reference_must_be_among_the_local_image_repo_digests() (+14 more)

### Community 154 - "deploy_webhook_lambda_floci.py"
Cohesion: 0.12
Nodes (18): _code(), delete(), deploy(), _ensure_api(), _ensure_function(), _ensure_role(), find_api_ids(), floci_clients() (+10 more)

### Community 155 - "test_floci_deploy_scripts.py"
Cohesion: 0.11
Nodes (23): DeployError, lambda_environment(), load_settings(), require_loopback(), role_policy(), comment_payload(), main(), _down() (+15 more)

### Community 156 - "test_reference_hosts.py"
Cohesion: 0.12
Nodes (30): _hosts(), load_reference_sources(), ReferenceSources, hop(), _public(), site(), handler(), test_a_chain_of_listed_hosts_is_followed() (+22 more)

### Community 157 - "test_branch_format.py"
Cohesion: 0.11
Nodes (25): branch_name(), checked_branch_format(), _fill(), is_delivery_branch(), _valid_ref(), valid_default_branch(), name(), settings() (+17 more)

### Community 158 - "unit/test_composition.py"
Cohesion: 0.10
Nodes (19): describe(), floci_settings(), stub_tables(), test_a_failing_workspace_reaper_does_not_abort_worker_startup(), test_intake_builds_the_dynamodb_webhook_repository_and_no_sqs_or_s3_client(), test_startup_warns_when_automatic_mode_cannot_approve_final(), test_the_jira_reader_fetches_the_task_options_field_when_configured(), test_the_resume_handler_reports_through_the_cleanup_step_and_knows_the_coordinator() (+11 more)

### Community 159 - "redaction.py"
Cohesion: 0.09
Nodes (13): find_secrets(), SecretFinding, ReferenceDocument, add_parsers(), _reason(), host_allowed(), normalize_host(), url_refusal() (+5 more)

### Community 160 - "sandbox.py"
Cohesion: 0.10
Nodes (15): WorkspaceDiskSpaceLowError, WorkspaceFileCountError, WorkspaceLimitError, evaluate(), LimitBreach, measure(), WorkspaceQuota, noop() (+7 more)

### Community 161 - "safety.py"
Cohesion: 0.14
Nodes (24): GitInfo, credentials_are_dummy(), _git(), inspect_safety(), _load(), _place(), _primary(), read_git() (+16 more)

### Community 162 - "ConfigurationError"
Cohesion: 0.09
Nodes (21): 7.8.1 Sandbox acceptance and execution image identity, 19. Browser image release identity (implemented; the manifest `release/browser-image.json` is committed), _browser_image(), browser_in_use(), _browser_manifest(), _image(), _java_release_manifest(), _node_release_manifest() (+13 more)

### Community 163 - "Rig"
Cohesion: 0.14
Nodes (22): Rig, assert_blocked_without_delivery(), bad(), FailingAfterImplementation, implement(), kinds(), on_test(), run() (+14 more)

### Community 164 - "build_browser_tools"
Cohesion: 0.11
Nodes (28): 15. Slice 3: agent tools, Story targets and worker wiring (implemented), 7. Agent tools (smallest surface), allowed_origins(), build_browser_tools(), browser_click(), browser_console(), browser_fill(), browser_login() (+20 more)

### Community 165 - "aws/outputs.tf"
Cohesion: 0.10
Nodes (32): aws_cloudwatch_log_group.worker, aws_cloudwatch_metric_alarm.jobs_dlq, aws_dynamodb_table.this, aws_iam_role_policy.worker, aws_s3_bucket_lifecycle_configuration.this, aws_s3_bucket_public_access_block.this, aws_s3_bucket_server_side_encryption_configuration.this, aws_s3_bucket.this (+24 more)

### Community 166 - "test_resolver_tls.py"
Cohesion: 0.13
Nodes (25): classify_resolver_failure(), ca_file(), _env(), FakeDocker, _mounts(), _pem_certificate(), _preparer(), _req() (+17 more)

### Community 167 - "map_issue"
Cohesion: 0.11
Nodes (27): _full_jitter(), map_issue(), parse_timestamp(), adf(), issue_payload(), user(), test_client_refuses_non_api_paths(), test_custom_field_list_members() (+19 more)

### Community 168 - "Any"
Cohesion: 0.10
Nodes (20): main(), _Artifacts, healthy(), test_a_running_worker_is_reused(), test_an_unreadable_stored_state_still_prints_the_run_result(), test_confirmed_run_sends_once_starts_the_worker_and_writes_the_report(), test_dry_run_sends_nothing_and_starts_no_worker(), test_environment_failure_stops_before_jira() (+12 more)

### Community 169 - "test_slice4_config.py"
Cohesion: 0.16
Nodes (25): build_browser_provider(), clean_environment(), settings(), test_a_credentials_file_with_wrong_permissions_stops_start_up(), test_a_credentials_path_with_dotdot_is_refused(), test_a_disabled_browser_builds_nothing_and_never_reads_the_file(), test_a_group_readable_directory_stops_start_up(), test_a_missing_credentials_file_stops_start_up() (+17 more)

### Community 170 - "test_maven_project.py"
Cohesion: 0.15
Nodes (26): _check_well_formed(), detect_maven_project(), MavenProject, _pom_paths(), _refuse(), _too_large(), refused(), repo() (+18 more)

### Community 171 - "WorkspaceMonitor"
Cohesion: 0.08
Nodes (8): _in_monitor_thread(), body(), settle(), WorkspaceMonitor, test_a_failing_kill_still_stops_the_phase(), broken(), test_an_unexpected_error_in_a_scan_fails_closed(), test_the_monitor_uses_an_injected_clock_and_measurement()

### Community 172 - "json_response"
Cohesion: 0.17
Nodes (29): comment_payload(), comments_page(), json_response(), _reader(), test_bad_comment_page_shape(), test_comment_total_cap_marks_truncation(), handler(), test_comments_paginate_with_configured_page_size() (+21 more)

### Community 173 - "test_graphify_hook.py"
Cohesion: 0.20
Nodes (22): repo(), Repo, runs(), test_added_renamed_and_deleted_files_are_reflected(), test_check_fails_when_graphify_fails(), test_check_passes_when_fresh_and_fails_when_stale(), test_commit_all_flag_includes_the_refreshed_graph(), test_commit_without_source_changes_does_not_rebuild() (+14 more)

### Community 174 - "test_aws_clients.py"
Cohesion: 0.08
Nodes (13): 6.3 Approvals, _actor(), _approver(), ApproverIdentityError, caller_arn(), CallerIdentityError, test_floci_sts_get_caller_identity(), capture() (+5 more)

### Community 175 - ".build"
Cohesion: 0.08
Nodes (13): _single_agent_profile(), AgentPhase, test_agent_is_built_without_a_checkpointer_and_the_signature_has_none(), test_one_agent_without_subagents_and_sdk_files_kept_out_of_the_sandbox(), test_summarisation_counter_is_tuned_like_the_library_default(), test_the_built_agent_has_one_summarisation_using_our_counter(), build(), captured() (+5 more)

### Community 176 - "test_publisher_revision.py"
Cohesion: 0.13
Nodes (20): DeliveryOutcome, PublishRig, test_a_branch_of_any_format_is_delivered_retried_and_revised(), commits(), test_first_delivery_and_revision_commit_as_the_configured_identity(), test_two_repositories_are_committed_as_the_same_identity(), who(), delivered() (+12 more)

### Community 177 - "CommentJira"
Cohesion: 0.15
Nodes (24): marker(), report_text(), CommentJira, Rig, test_a_200_posts_once_with_the_marker_and_settles_posted(), test_a_429_waits_retry_after_then_posts_after_checking_for_the_marker(), test_a_comment_by_someone_else_carrying_the_marker_does_not_suppress_the_report(), test_a_failed_lookup_never_posts_blindly() (+16 more)

### Community 178 - "test_errors.py"
Cohesion: 0.14
Nodes (24): _default_sleep(), assert_clean(), _Broken, cancelled(), failed(), sleeps(), Sleeps, stubbed() (+16 more)

### Community 179 - "test_launcher_v2.py"
Cohesion: 0.11
Nodes (22): raw_frame(), test_a_failing_pytest_subtest_fails_its_test(), test_a_failing_unittest_subtest_fails_its_test(), test_a_node_id_over_500_characters_is_hashed(), test_a_path_mode_that_is_not_a_boolean_is_refused(), test_a_test_that_closes_the_frame_descriptor_leaves_no_frame_and_keeps_its_exit(), test_every_collected_file_has_collected_and_passed_counts(), test_more_than_1000_focus_tests_are_listed_as_hashes() (+14 more)

### Community 180 - "test_model_fallback.py"
Cohesion: 0.14
Nodes (19): tool(), build_fallback_model(), answer(), down(), note(), plan_answer(), provider(), respond() (+11 more)

### Community 181 - "test_checkpointer_dynamo.py"
Cohesion: 0.12
Nodes (11): _blob_graph(), BlobState, _config(), env(), Env, _payload(), test_checkpoints_expire_after_the_configured_retention(), test_floci_enforces_the_dynamodb_item_size_limit() (+3 more)

### Community 182 - "test_node_dependency_toolchain.py"
Cohesion: 0.12
Nodes (19): canonical_json(), compact_inventory(), head(), InventoryNotice, RepositoryDependenciesDoc, _storable_inventory(), test_a_stored_inventory_is_bounded(), test_an_inventory_the_secret_scanner_refuses_is_withheld() (+11 more)

### Community 183 - "CredentialError"
Cohesion: 0.11
Nodes (12): Credential, CredentialError, CredentialStore, _parse(), _ports(), _text(), _origin(), SessionPort (+4 more)

### Community 184 - "test_browser_release.py"
Cohesion: 0.19
Nodes (23): load_browser_release_manifest(), _fresh_cache(), _image_of(), _manifest(), Probe, _settings(), _start(), test_a_local_image_that_is_not_the_approved_artifact_is_refused() (+15 more)

### Community 185 - "test_revision_webhook.py"
Cohesion: 0.16
Nodes (22): adf(), comment_payload(), policy(), send(), story_known(), test_a_comment_event_without_its_issue_or_comment_is_refused(), test_a_comment_in_another_project_is_out_of_scope(), test_a_comment_on_a_story_without_a_request_is_ignored() (+14 more)

### Community 186 - "test_delivery_evidence.py"
Cohesion: 0.16
Nodes (24): honest(), automatic(), awaiting_final(), kinds(), _legacy(), on_test(), _other_attempt(), _other_changeset() (+16 more)

### Community 187 - "CliStores"
Cohesion: 0.11
Nodes (14): 2.3 Configuration loading, 2. Composition, resolve_declared(), _changes(), _costs(), _jobs(), _line_buffered_output(), _reports() (+6 more)

### Community 188 - "test_env_scripts.py"
Cohesion: 0.23
Nodes (25): assert_no_values(), files(), run(), test_a_file_that_is_not_utf8_is_reported_by_path_only(), test_an_advanced_setting_is_known_and_survives_a_sync(), test_an_empty_required_key_counts_as_missing(), test_an_unclosed_quote_never_turns_value_lines_into_key_names(), test_apply_backs_up_and_rewrites_with_the_example_comments() (+17 more)

### Community 189 - "graphify-validation.yml"
Cohesion: 0.08
Nodes (30): concurrency, cancel-in-progress, group, if, runs-on, steps, timeout-minutes, jobs (+22 more)

### Community 190 - "test_checkpointer.py"
Cohesion: 0.09
Nodes (12): checkpoint_serde(), checkpoint_ttl_seconds(), dynamodb_checkpointer(), use_checkpoint_serde(), _build(), RecordingSaver, test_a_checkpoint_with_an_implementation_plan_round_trips_without_a_warning(), test_the_built_saver_uses_the_allow_listed_serializer_everywhere() (+4 more)

### Community 191 - "test_local_status.py"
Cohesion: 0.16
Nodes (20): main(), _client(), _default_queue_name(), _missing(), _outbox_client(), _queue_stub(), _queue_with(), _Stub (+12 more)

### Community 192 - "test_release_enforcement.py"
Cohesion: 0.19
Nodes (19): ReleaseManifest, _fresh_manifest_cache(), _manifest(), _no_manifest(), Probe, _prod(), _start(), test_a_local_image_that_is_not_the_approved_artifact_is_refused() (+11 more)

### Community 193 - "FakeContext"
Cohesion: 0.08
Nodes (4): FakeBrowser, FakeContext, _Loc, __aenter__()

### Community 194 - "test_costs.py"
Cohesion: 0.16
Nodes (19): anthropic_message(), _error_response(), handler(), MemoryQuery, MemoryStore, result(), _scenario(), test_a_failed_call_without_streamed_usage_is_unknown_and_adds_nothing_known() (+11 more)

### Community 195 - "test_delivery_without_tests.py"
Cohesion: 0.19
Nodes (25): check(), compiled(), compiler(), manifest_of(), refusals(), test_a_body_over_the_size_limit_is_still_rejected(), test_a_changed_test_file_fails_before_anything_runs(), test_a_compile_that_cannot_run_is_blocked_not_passed() (+17 more)

### Community 196 - "GateStatus"
Cohesion: 0.17
Nodes (21): decide(), GateStatus, _filled(), _gate(), _replace(), test_a_blocked_mandatory_gate_is_blocked(), test_a_complete_local_pass_is_approved(), test_a_duplicate_gate_is_incomplete() (+13 more)

### Community 197 - "jira_report_store.py"
Cohesion: 0.12
Nodes (7): ReportClaim, ReportRecord, Clock, SystemClock, DynamoJiraReportStore, _record(), _ts()

### Community 198 - ".run_once"
Cohesion: 0.08
Nodes (13): BeatScriptQueue, HangingBeatQueue, test_a_handler_that_finishes_after_a_heartbeat_timeout_is_not_completed(), test_a_hung_heartbeat_does_not_delay_a_job_that_finishes_in_time(), quick(), test_a_hung_heartbeat_times_out_before_the_lease_runs_out_and_records_nothing(), slow(), test_each_job_runs_inside_its_own_job_context() (+5 more)

### Community 199 - "to_rich_text"
Cohesion: 0.17
Nodes (24): _attr(), _blocks(), _children(), _inline(), _list(), _render(), _State, to_rich_text() (+16 more)

### Community 200 - "test_workspace_reaper.py"
Cohesion: 0.23
Nodes (22): Clock, home(), Ownership, runtime(), test_a_directory_vanishing_mid_scan_never_stops_the_pass(), test_a_failed_claimed_deletion_is_quarantined_with_its_attempt_and_releasable(), test_a_new_run_of_the_attempt_kills_and_confirms_before_deleting(), test_a_running_container_without_meta_is_kept() (+14 more)

### Community 201 - "test_delivery_eligibility.py"
Cohesion: 0.21
Nodes (24): _evidence(), passed(), baseline(), refusals(), _runner(), test_a_blocked_source_coverage_check_is_refused_whatever_the_decision(), test_a_legacy_report_is_refused_first_as_missing_evidence(), test_a_legacy_report_without_evidence_is_never_deliverable() (+16 more)

### Community 202 - "environment"
Cohesion: 0.07
Nodes (29): name, FLOCI_DEFAULT_REGION, FLOCI_SERVICES_DOCKER_NETWORK, FLOCI_SERVICES_UI_BIND_ADDRESS, FLOCI_SERVICES_UI_IMAGE, FLOCI_STORAGE_MODE, FLOCI_STORAGE_PERSISTENT_PATH, FLOCI_STORAGE_SERVICES_DYNAMODB_ITEM_LAYOUT (+21 more)

### Community 203 - "test_docker_workspace.py"
Cohesion: 0.19
Nodes (20): _docker(), docker_ready(), leftovers(), make(), probe(), rt(), sample(), test_attempts_cannot_see_each_others_workspaces() (+12 more)

### Community 204 - "test_node_image_docker.py"
Cohesion: 0.10
Nodes (13): NodeContainerToolchain, check_image_present(), _docker(), docker_ready(), _exec(), sandbox(), test_a_python_image_is_never_taken_for_the_node_image(), test_node_options_are_empty_in_the_sandbox() (+5 more)

### Community 205 - "test_java_checks_docker.py"
Cohesion: 0.26
Nodes (23): _aica(), aica_before(), _check(), _codes(), _command(), _modify(), _refusals(), _story() (+15 more)

### Community 206 - "test_resolver_tls_docker.py"
Cohesion: 0.13
Nodes (15): EgressViaTestNetwork, Index, Pki, _preparer(), RecordingRunner, _request(), _requirements(), _run() (+7 more)

### Community 207 - "browser-image-release.yml"
Cohesion: 0.07
Nodes (28): concurrency, cancel-in-progress, group, defaults, run, BUILDX_NO_DEFAULT_ATTESTATIONS, REFERENCE, jobs (+20 more)

### Community 208 - "node-image-release.yml"
Cohesion: 0.07
Nodes (28): concurrency, cancel-in-progress, group, defaults, run, BUILDX_NO_DEFAULT_ATTESTATIONS, REFERENCE, jobs (+20 more)

### Community 209 - "test_report_attachment_section.py"
Cohesion: 0.13
Nodes (14): attachment_report_section(), _shown_type(), branch_exists_line(), branch_rejected_line(), pull_request_exists_line(), safe_line(), _Attachments, _report() (+6 more)

### Community 210 - "test_repair_cycles.py"
Cohesion: 0.19
Nodes (20): assert_not_delivered(), automatic(), bad(), kinds(), run(), test_a_change_that_passes_first_time_spends_no_repair_cycle(), test_a_failed_run_still_records_its_usage(), implement() (+12 more)

### Community 211 - "Architecture decisions (owner-approved 2026-11-25)"
Cohesion: 0.07
Nodes (17): Amendments (2026-11-25, owner-approved), Architecture decisions (owner-approved 2026-11-25), Execution adapters (2026-12-09), Execution sandbox acceptance (2026-12-09), Java adapter (2026-12-15), Local AWS emulator (2026-11-27), Node.js adapter (2026-12-12), Persistence on DynamoDB, SQS and S3 (2026-11-27) (+9 more)

### Community 212 - "JiraOutcomeReporter"
Cohesion: 0.10
Nodes (9): 9. Durable Jira reporting, build_jira_reporter(), _adf(), _adf_text(), _classify(), JiraOutcomeReporter, _retry_after(), jira_reporter() (+1 more)

### Community 213 - "test_java_image_docker.py"
Cohesion: 0.11
Nodes (12): JavaContainerToolchain, _docker(), docker_ready(), _exec(), sandbox(), test_a_python_image_is_never_taken_for_the_java_image(), test_the_container_environment_is_the_toolchain_environment(), test_the_effective_controls_are_recorded_for_the_linux_acceptance_run() (+4 more)

### Community 214 - "frame"
Cohesion: 0.22
Nodes (23): verify_run(), frame(), _baseline(), _extract(), test_1001_created_tests_and_a_600_character_id_pass(), test_a_baseline_frame_keeps_per_file_counts_ids_and_deselection(), test_a_config_change_that_deselects_more_is_blocked(), test_a_config_change_that_drops_an_unchanged_test_file_is_blocked() (+15 more)

### Community 215 - "support/crash_worker.py"
Cohesion: 0.15
Nodes (16): entries(), recover(), root(), run_worker(), test_a_crash_after_publication_is_reused_after_verification(), test_a_crash_before_publication_leaves_nothing_usable(), test_a_crashed_partial_bundle_never_verifies_as_a_cache_entry(), test_two_worker_processes_prepare_the_same_set_concurrently() (+8 more)

### Community 216 - "test_stored_target.py"
Cohesion: 0.15
Nodes (16): EditedStoryJira, RefusingPublisher, run(), test_a_branch_pushed_by_an_earlier_delivery_run_is_still_named(), test_a_failure_after_the_branch_was_pushed_names_the_branch(), test_a_failure_before_any_branch_still_says_no_branch_exists(), test_a_grant_revoked_before_publishing_reaches_no_publisher(), test_a_grant_revoked_before_the_baseline_stops_without_a_workspace() (+8 more)

### Community 217 - "test_java_coverage.py"
Cohesion: 0.21
Nodes (22): change(), _coverage(), evidence(), judge(), test_a_deleted_java_source_is_exempt_like_a_deletion_is_for_the_compile_to_judge(), test_a_modified_source_named_by_a_passed_test_is_deliverable(), test_a_name_inside_another_word_is_not_a_mention(), test_a_name_only_in_a_comment_is_not_a_mention() (+14 more)

### Community 218 - "test_jira_architecture.py"
Cohesion: 0.11
Nodes (16): _imports(), test_application_depends_only_inward(), test_domain_has_no_http_or_web_imports(), test_httpx_is_a_runtime_dependency(), test_no_http_route_exposes_jira_rest(), test_no_http_write_calls_in_jira_integration(), test_the_reporter_only_adds_a_comment(), imports() (+8 more)

### Community 219 - "local_status.py"
Cohesion: 0.14
Nodes (13): Deployment, ngrok_command(), app_table_name(), _depths(), floci(), idle(), infra(), job_queue_name() (+5 more)

### Community 220 - "test_validation_comment_lines.py"
Cohesion: 0.11
Nodes (17): 7.4.4 Jira wording, blocked_notice(), evidence_summary(), validation_detail(), cmd(), report(), test_a_detail_that_looks_like_a_secret_is_shown_not_withheld(), test_every_blocking_code_has_a_short_hint() (+9 more)

### Community 221 - "DynamoDB data model, job model and checkpointer"
Cohesion: 0.08
Nodes (26): 10.1 DynamoDB (`docs/services/dynamodb.md` at 2.5.0), 10.2 SQS and S3 (used by the job model and artifact store), 10.3 Bedrock Runtime (`docs/services/bedrock-runtime.md` at 2.5.0), 10.4 Gaps to design and test around, 10. Floci 2.5.0 verification, 11. LLM modes, 12. Where data lives, 13. Cost (+18 more)

### Community 222 - "aws/variables.tf"
Cohesion: 0.16
Nodes (25): aws_instance.worker, data.aws_ssm_parameter.ubuntu, local.worker_environment, module.webhook, var.ami_id, var.app_env, var.associate_public_ip_address, var.aws_region (+17 more)

### Community 223 - "._execute"
Cohesion: 0.10
Nodes (7): WorkspaceRuntimeError, finish(), kill(), _image_missing(), _mkdir_or_disk(), workspace_root_label(), box()

### Community 224 - "WorkflowRunner"
Cohesion: 0.17
Nodes (13): build_graph(), checked_thread_id(), _config(), WorkflowRunner, test_the_runner_starts_on_one_saver_and_resumes_on_another(), test_the_runner_builds_short_thread_ids(), test_thread_ids_must_stay_under_200_characters(), test_agent_usage_and_repair_evidence_persist_across_a_resume() (+5 more)

### Community 226 - "pipeline.py"
Cohesion: 0.18
Nodes (14): AcceptanceError, CommandResult, document_hashes(), _cases(), CommandRunner, _commands(), _configured(), _ensure_work() (+6 more)

### Community 227 - "test_teardown_shield.py"
Cohesion: 0.15
Nodes (12): drain_teardowns(), tear_down(), _teardown_done(), Runtime, Sandboxes, test_a_second_cancellation_cannot_interrupt_the_teardown(), test_a_teardown_cut_off_by_cancellation_can_be_awaited_before_the_loop_closes(), test_both_steps_run_in_order() (+4 more)

### Community 228 - "test_pipeline.py"
Cohesion: 0.21
Nodes (16): checkbox_state(), h2_status(), test_a_marked_checkbox_is_still_not_granted_by_the_pipeline(), test_a_passing_report_does_not_authorize_anthropic_github_aws_or_h2(), FakeRunner, git_info(), settings(), test_a_changed_owner_document_blocks_the_run() (+8 more)

### Community 229 - "_env.sh"
Cohesion: 0.15
Nodes (20): ensure_queue(), queue_attribute(), 10-sqs.sh script, 20-s3.sh script, create_table(), ensure_table(), gsi_layout(), 60-dynamodb.sh script (+12 more)

### Community 230 - "test_story_and_reporting.py"
Cohesion: 0.16
Nodes (15): CommentStatus, ReportOutcome, reporter(), test_a_permanent_comment_failure_is_reported_as_permanent(), test_a_retryable_comment_failure_is_reported_as_failed_not_raised(), test_comment_post_failures_are_classified(), test_comment_post_returns_the_created_comment_id(), test_comment_post_timeout_is_retryable_and_never_retried_inside() (+7 more)

### Community 231 - "Multi-repository issues"
Cohesion: 0.09
Nodes (23): Choosing repositories: Summary keywords, Create a multi-repository issue, Cross-repository contracts, Declaration format, Description annotations (optional), Design, Example 1: one repository, Example 2: two independent repositories (+15 more)

### Community 232 - "model.py"
Cohesion: 0.13
Nodes (8): AcceptanceCommandError, guard_argv(), SubprocessRunner, test_a_timeout_is_exit_124(), test_apply_push_and_vendor_hosts_are_refused(), test_catalog_commands_are_allowed_and_do_not_apply(), test_child_processes_see_no_vendor_credentials(), test_terraform_gate_initialises_each_root_without_a_backend_before_validate()

### Community 234 - "destinations.py"
Cohesion: 0.17
Nodes (9): _host(), canonical_host(), _embedded_ipv4(), endpoint_denials(), is_private(), parse_ip(), parse_legacy_ipv4(), valid_host_name() (+1 more)

### Community 235 - "doctor.py"
Cohesion: 0.18
Nodes (11): arch_label(), ca_status(), check_docker(), check_uv(), classify_error(), default_run(), find_python(), find_tool() (+3 more)

### Community 236 - "test_private_policy.py"
Cohesion: 0.17
Nodes (17): judged(), parse_policy(), policy_for(), test_a_named_host_cannot_move_to_other_private_addresses_during_the_session(), test_a_private_address_the_issue_does_not_name_is_refused(), test_a_target_of_the_issue_may_resolve_to_any_private_form(), test_a_target_that_also_resolves_publicly_may_not_reach_private_addresses(), test_an_http_target_may_upgrade_to_https_but_not_the_reverse() (+9 more)

### Community 237 - "test_workspace_limits_docker.py"
Cohesion: 0.22
Nodes (13): assert_hardened(), Box, box(), _docker(), docker_ready(), inspect(), make(), sandbox() (+5 more)

### Community 238 - "test_architecture.py"
Cohesion: 0.17
Nodes (14): files(), imports(), test_github_adapters_use_rest_only_and_keep_the_token_out_of_urls_and_processes(), test_github_writes_never_merge_force_or_touch_other_verbs(), test_no_redis_and_no_static_allowlist(), test_nothing_imports_a_sql_driver_orm_or_migration_tool(), test_only_the_anthropic_and_bedrock_providers_exist(), test_sdk_imports_are_confined() (+6 more)

### Community 239 - "test_execution_references.py"
Cohesion: 0.20
Nodes (18): check(), run(), test_a_deleted_module_still_loaded_by_name_is_blocked(), test_a_hidden_assertion_or_an_aliased_block_is_not_evidence(), test_a_launch_inside_a_test_that_cannot_pass_is_not_evidence(), test_a_literal_dynamic_reference_links_the_module(), test_a_load_whose_failure_is_expected_or_swallowed_is_not_evidence(), test_a_test_helper_that_runs_the_command_counts() (+10 more)

### Community 240 - "ADR-021: Owner-scoped credentials and Jira-field-authoritative repository selection"
Cohesion: 0.08
Nodes (21): ADR-019: Live PAT repository resolution, Consequences, Context, Decision, ADR-020: Repository registry removed, Consequences, Context, ADR-021: Owner-scoped credentials and Jira-field-authoritative repository selection (+13 more)

### Community 241 - "Local end-to-end run: one real Jira issue, one command"
Cohesion: 0.10
Nodes (21): Approval signing key, Approvals, reports and failed jobs, Command reference, Dry run, then the real run, Duplicates, `.env` settings for a real run, Issue Summary, Jira issues, runs and results (+13 more)

### Community 242 - "test_workspace_reaper_dynamo.py"
Cohesion: 0.24
Nodes (9): ServiceAttemptStatus, StoreOwnershipReader, now(), test_a_completed_job_removes_and_an_unreadable_state_skips(), test_a_lease_held_by_another_worker_is_kept(), test_an_active_lease_keeps_and_an_expired_one_removes(), test_an_expired_lease_within_the_grace_is_kept(), World (+1 more)

### Community 243 - "test_composition_floci.py"
Cohesion: 0.17
Nodes (10): _count(), handler(), _items(), _settings(), test_a_filled_copy_of_env_example_starts_a_worker(), test_a_signed_webhook_is_one_dynamodb_transaction(), test_the_worker_app_enters_and_exits_cleanly_against_floci(), test_the_worker_refuses_to_start_on_a_missing_checkpoint_table() (+2 more)

### Community 244 - "test_score.py"
Cohesion: 0.24
Nodes (15): _file_of(), parse_junit(), score_suite(), _status(), test_a_failure_and_an_error_are_recorded(), test_a_nonzero_exit_without_a_coverage_explanation_fails_the_suite(), test_a_parse_error_fails_every_junit_gate(), test_a_skip_fails_the_gate() (+7 more)

### Community 245 - "test_doctor.py"
Cohesion: 0.18
Nodes (13): fake_run(), test_ca_status_reports_names_and_never_contents(), test_classify_error(), test_docker_states(), test_main_explain_and_script_runs_with_plain_python(), test_make_doctor_target_exists_and_python_version_pinned(), test_make_guard_reports_missing_uv_instead_of_make_error(), test_python_found_via_uv_then_path_and_wrong_version_rejected() (+5 more)

### Community 246 - "acceptance/report.py"
Cohesion: 0.19
Nodes (13): owner_authorization(), AcceptanceReport, _actual(), build_report(), _focus(), _gate(), _handoff(), _matrix() (+5 more)

### Community 247 - "JobLease"
Cohesion: 0.13
Nodes (5): JobLease, Attempts, Leases, test_the_store_reader_compares_lease_expiry_itself(), reader()

### Community 248 - "is_test_path"
Cohesion: 0.17
Nodes (12): paths(), is_java_test_path(), changeset_violations(), is_test_path(), plan_violations(), TaskOptionViolation, test_java_non_test_paths(), test_java_test_paths() (+4 more)

### Community 249 - "test_webhook_ingress_policy.py"
Cohesion: 0.16
Nodes (12): _actions(), _policy(), _statement(), test_dynamodb_grants_exactly_the_intake_actions_on_the_table_only(), test_dynamodb_is_limited_to_the_intake_partitions(), test_logs_are_limited_to_the_function_log_group(), test_no_other_service_is_granted(), test_policy_has_only_the_dynamodb_and_logs_statements() (+4 more)

### Community 250 - "Ctx"
Cohesion: 0.13
Nodes (6): FakePullRequests, RecordingReporter, Ctx, _failing_release(), _refused_start(), test_a_refusal_after_the_claim_releases_the_slot()

### Community 251 - "test_node_workflow.py"
Cohesion: 0.21
Nodes (12): _node_rig(), _plan(), _sandbox_commands(), test_a_check_already_red_before_the_change_ends_blocked_without_a_repair(), test_a_check_green_before_the_change_is_failed_and_repaired(), test_a_lockfile_over_one_mib_blocks_with_a_clear_code_not_a_missing_lockfile(), test_a_typescript_change_runs_the_typecheck_with_the_bundle_mounted_read_only(), test_a_typescript_change_without_packages_to_run_it_is_never_delivered() (+4 more)

### Community 252 - "test_browser_image_release_workflow.py"
Cohesion: 0.15
Nodes (14): _steps(), test_checkout_does_not_keep_the_token(), test_every_third_party_action_is_pinned_to_a_full_commit_sha(), test_exactly_one_published_digest_is_required(), test_it_deploys_nothing_approves_nothing_and_writes_to_no_repository(), test_it_runs_the_existing_harness_unchanged_and_requires_linux(), test_the_evidence_is_kept_even_when_a_step_fails(), test_the_image_is_built_once_and_only_in_the_publish_job() (+6 more)

### Community 253 - "worker.tf"
Cohesion: 0.16
Nodes (18): aws_iam_instance_profile.worker, aws_iam_role_policy_attachment.worker_ssm, aws_iam_role.worker, aws_s3_object.source, aws_security_group.worker, aws_vpc_security_group_egress_rule.worker, data.aws_iam_policy_document.assume_ec2, data.aws_partition.current (+10 more)

### Community 254 - "test_sandbox_cleanup.py"
Cohesion: 0.19
Nodes (7): _PlantsEntry, _Raises, test_an_agent_created_link_or_special_file_fails_the_attempt_closed(), test_the_sandbox_and_workspace_are_cleaned_when_the_agent_raises(), test_the_sandbox_and_workspace_are_cleaned_when_the_phase_is_cancelled(), _to_implementation(), _workspaces()

### Community 255 - "check_execution_image.py"
Cohesion: 0.21
Nodes (9): build_argv(), ca_file(), _dotenv_value(), expected_protocol(), image_protocol(), inspect_image(), main(), resolve_image() (+1 more)

### Community 256 - "score.py"
Cohesion: 0.24
Nodes (13): _junit(), _terraform(), GateResult, GateSpec, _block(), blocked(), Case, _junit_gate() (+5 more)

### Community 257 - "publish"
Cohesion: 0.12
Nodes (18): BUILDX_NO_DEFAULT_ATTESTATIONS, REFERENCE, jobs, publish, verify, reference, contents, packages (+10 more)

### Community 258 - "publish"
Cohesion: 0.12
Nodes (18): BUILDX_NO_DEFAULT_ATTESTATIONS, REFERENCE, jobs, publish, verify, reference, contents, packages (+10 more)

### Community 259 - "test_workflow.py"
Cohesion: 0.24
Nodes (11): approve(), status(), test_a_profile_without_the_python_toolchain_blocks_the_attempt(), test_a_rejected_plan_ends_the_workflow(), test_a_thread_index_failure_never_fails_the_phase(), test_a_validation_failure_is_repaired_once_with_feedback(), test_an_operator_rejection_at_the_final_gate_names_that_gate(), test_an_operator_rejection_reason_is_shown_in_jira() (+3 more)

### Community 260 - "check_environment"
Cohesion: 0.23
Nodes (10): check_environment(), _failed(), _healthy_client(), test_environment_all_green(), test_environment_needs_a_commit_identity_to_open_pull_requests(), test_environment_needs_no_commit_identity_without_github_credentials(), test_environment_needs_the_approval_signing_key_with_github_configured(), test_environment_reports_missing_env_docker_and_busy_queue() (+2 more)

### Community 261 - "parse_task_options"
Cohesion: 0.25
Nodes (11): parse_task_options(), TaskOptionError, checkboxes(), issue_with(), test_a_value_that_is_not_an_option_list_is_refused(), test_an_unknown_label_is_a_typed_refusal(), test_free_text_in_the_description_is_never_an_option(), test_missing_null_or_empty_is_no_option_so_no_tests() (+3 more)

### Community 262 - "OwnerState"
Cohesion: 0.18
Nodes (11): decide(), Evidence, LeaseState, OwnerState, quarantine_removable(), ReapDecision, ev(), st() (+3 more)

### Community 263 - "._serve"
Cohesion: 0.18
Nodes (5): _close(), close_response_head(), _Flow, log(), _pipe()

### Community 264 - "Page"
Cohesion: 0.26
Nodes (14): collect_pages(), Page, _fetcher(), fetch(), test_collects_all_pages(), test_empty_first_page(), fetch(), test_exact_boundary_is_not_truncated() (+6 more)

### Community 265 - "logged_in_driver"
Cohesion: 0.15
Nodes (7): Cdp, Context, logged_in_driver(), _new_page(), _noop(), test_a_failed_storage_clear_is_a_failed_login_and_replaces_the_context(), test_a_successful_login_clears_storage_of_every_other_origin_before_the_lock_lifts()

### Community 266 - "test_webhook_items.py"
Cohesion: 0.21
Nodes (10): accepted(), FixedClock, issue_taken(), _no_sleep(), stubbed(), test_a_missing_guard_after_a_cancellation_is_a_persistence_error(), test_duplicate_issue_uses_the_guard_image_without_a_read(), test_duplicate_issue_without_an_old_image_reads_the_guard() (+2 more)

### Community 267 - "Advanced: the default is fine"
Cohesion: 0.12
Nodes (14): Advanced: the default is fine, Agent loop semantics, Budgets and limits, Common (all processes), GitHub, Jira REST, Lambda webhook intake, Model provider and Deep Agent (+6 more)

### Community 268 - "with"
Cohesion: 0.15
Nodes (17): GITHUB_TOKEN, IMAGE_PIN_SOURCE, steps, env, id, if, name, run (+9 more)

### Community 269 - "with"
Cohesion: 0.15
Nodes (17): GITHUB_TOKEN, IMAGE_PIN_SOURCE, steps, env, id, if, name, run (+9 more)

### Community 270 - "with"
Cohesion: 0.15
Nodes (17): GITHUB_TOKEN, IMAGE_PIN_SOURCE, steps, env, id, if, name, run (+9 more)

### Community 271 - "with"
Cohesion: 0.15
Nodes (17): GITHUB_TOKEN, IMAGE_PIN_SOURCE, steps, env, id, if, name, run (+9 more)

### Community 272 - "floci"
Cohesion: 0.12
Nodes (16): name, name, FLOCI_SERVICES_DOCKER_NETWORK, FLOCI_SERVICES_UI_ENABLED, container_name, environment, networks, ports (+8 more)

### Community 273 - "test_agent_integration.py"
Cohesion: 0.16
Nodes (9): story(), test_a_multi_repository_run_is_told_what_the_other_repositories_are_for(), test_a_single_repository_run_is_told_what_its_repository_is_for(), test_nothing_is_added_without_a_mapping(), _Session, settings(), test_a_disabled_browser_builds_nothing_and_there_is_no_website_allowlist(), test_owner_additions_reach_the_policy_and_the_provider() (+1 more)

### Community 274 - "test_e2e_support.py"
Cohesion: 0.18
Nodes (7): e2e_ready(), skip_reason(), _docker(), ready(), test_a_live_sandbox_is_a_skip_with_a_reason(), test_everything_ready_means_no_skip(), test_missing_prerequisites_are_skips_with_a_reason()

### Community 275 - "test_settings_docs.py"
Cohesion: 0.22
Nodes (13): configuration_rows(), documented_names(), env_name(), example_blocks(), secret_names(), setting_names(), test_env_example_assigns_a_short_list_of_settings_once_each(), test_env_example_offers_the_optional_settings_commented_out() (+5 more)

### Community 276 - "test_baseline_attribution.py"
Cohesion: 0.26
Nodes (9): attribute(), Fakes, result(), test_a_base_exit_code_that_means_nothing_to_check_is_not_a_red_base(), test_a_base_run_without_a_verdict_is_unavailable(), test_a_restore_or_run_error_is_unavailable(), test_an_unconfirmed_base_tree_is_unavailable_and_nothing_runs(), test_green_on_the_base_returns_none_so_the_failure_stays_the_changes() (+1 more)

### Community 277 - "AI Code Change Agent: High-Level Design"
Cohesion: 0.12
Nodes (16): 10. Known limitations, 11. Deferred decisions (not implemented), 12. Last verified, 1. Purpose, 2. Scope, 3. System overview, 4. System context, 5. Container and runtime architecture (+8 more)

### Community 278 - "ADR-010: Dynamic dependency provisioning by trusted infrastructure"
Cohesion: 0.12
Nodes (16): ADR-010: Dynamic dependency provisioning by trusted infrastructure, Alternatives, Amendment: manifest discovery (2026-12-04), Context, Decision, Hardening and verified behaviour (2026-11-26), Implemented form, Interim change already made (within current C2) (+8 more)

### Community 279 - "S2138: dynamic browser access (architecture)"
Cohesion: 0.12
Nodes (16): 10. Downloads and uploads, 11. Events, 12. Limitations (stated up front), 13. Official documentation checked (and what it changed), 16. Security close-out (read-only browsing and denied host addresses), 18. AWS deployment notes (browser), 1. Goal and non-goals, 20. Combined Python + browser boundary review (policy changes) (+8 more)

### Community 280 - "port"
Cohesion: 0.18
Nodes (6): 17. Slice 4: credentials, screenshots the model can see, browser evidence (implemented), LoginAttempts, port(), test_failed_logins_are_counted_per_attempt_not_per_phase_run(), test_success_and_refusals_before_typing_do_not_count_timeouts_do(), test_the_ledger_is_bounded()

### Community 281 - "linux-sandbox-acceptance.yml"
Cohesion: 0.12
Nodes (15): runs-on, timeout-minutes, concurrency, cancel-in-progress, group, defaults, run, jobs (+7 more)

### Community 282 - "send"
Cohesion: 0.15
Nodes (8): describe_response(), send(), start_worker(), StopRun, _post(), refused(), test_send_fails_on_anything_but_accepted(), test_send_signs_the_exact_body_and_accepts_200_or_202()

### Community 283 - "execution/browser/__init__.py"
Cohesion: 0.16
Nodes (6): test_ordinary_paths_are_not_state_changing(), test_state_changing_paths_are_recognised_after_percent_decoding(), test_the_small_png_chunks_have_fixed_sizes_so_nothing_hides_in_them(), make(), test_a_hostile_value_stays_one_argument(), test_deny_additions_become_flag_value_pairs()

### Community 284 - "test_issue_targets.py"
Cohesion: 0.20
Nodes (9): with_browser_targets(), story(), test_a_documentation_link_in_the_environment_field_is_not_a_target(), test_a_url_in_the_environment_field_is_a_target(), test_an_ordinary_international_name_is_still_accepted(), test_every_issue_type_keeps_its_environment_field(), test_targets_of_both_fields_are_merged_and_deduplicated(), test_the_session_is_opened_for_exactly_the_issues_targets() (+1 more)

### Community 285 - "pricing.py"
Cohesion: 0.18
Nodes (8): _from_doc(), Rates, _rates(), _key(), _no_sleep(), stubbed(), test_keys_still_unprocessed_after_the_retries_fail(), test_unprocessed_keys_are_sent_again()

### Community 286 - "test_command_policy.py"
Cohesion: 0.26
Nodes (13): check(), test_allowed_commands(), test_bad_cwd(), test_cross_family_executables_are_rejected(), test_cwd_ok(), test_denied_commands(), test_empty_argv(), test_environment_is_allow_listed() (+5 more)

### Community 288 - "steps"
Cohesion: 0.13
Nodes (15): steps, IMAGE_PIN_SOURCE, REQUIRE_DOCKER, env, if, name, run, uses (+7 more)

### Community 289 - "esm/package.json"
Cohesion: 0.15
Nodes (11): yocto-queue, ms, q, dependencies, ms@2.1.3, yocto-queue@1.1.1, ms, name (+3 more)

### Community 290 - "issue_status"
Cohesion: 0.16
Nodes (6): issue_status(), _status_stores(), _StatusTable, test_issue_status_reads_job_attempt_and_report_from_dynamodb(), test_issue_status_shows_the_parent_and_every_child(), test_issue_status_without_a_report_or_request()

### Community 291 - "ReportState"
Cohesion: 0.24
Nodes (9): ReportState, rig(), test_a_permanent_failure_is_recorded_once(), test_a_report_is_stored_before_the_post_and_settles_out_of_the_retry_index(), test_a_stale_claim_is_recovered_once_and_concurrent_claims_get_one_winner(), test_cancel_settles_only_a_pending_report(), test_requeue_refuses_a_cancelled_report(), test_requeue_sends_only_a_permanent_failure_back_to_the_retry_index() (+1 more)

### Community 292 - "FlakyQueue"
Cohesion: 0.14
Nodes (3): FlakyQueue, claim(), claim()

### Community 293 - "._generate"
Cohesion: 0.15
Nodes (3): _bedrock_error(), _generate(), _generate()

### Community 294 - "AI Code Change Agent: Low-Level Design"
Cohesion: 0.14
Nodes (14): 10. Artifact storage, 11.1 Request lifecycle, 11.2 Job lifecycle (`JobStatus`), 11.3 Attempt lifecycle (`AttemptStatus`), 11.4 Durable Jira report lifecycle (`ReportState`), 11. State machines, 12.1 Fields, 12. Configuration reference (+6 more)

### Community 295 - "test_tool_call_and_tool_result_round_trip_are_recorded_as_bedrock_floci"
Cohesion: 0.19
Nodes (7): Bedrock through Floci (local only): provider `bedrock-floci`, Proxy, read_file(), settings(), test_a_stream_is_translated_into_bedrock_events(), test_the_proxy_url_is_loopback_so_nothing_leaves_the_machine(), test_tool_call_and_tool_result_round_trip_are_recorded_as_bedrock_floci()

### Community 296 - "egress_proxy.py"
Cohesion: 0.24
Nodes (7): default_gateways(), decide(), global_addresses(), handle(), log(), main(), pipe()

### Community 297 - "Getting started: setup and run"
Cohesion: 0.15
Nodes (13): 1. Prerequisites, 2. Install and configure, 3. Local AWS (Floci), images and the webhook Lambda, 4. Jira webhook, 5. Choose repositories (no registration), 6. Run the worker, 7. Create an issue, 8. Operate (+5 more)

### Community 298 - "Code graph (Graphify)"
Cohesion: 0.15
Nodes (12): Changing the Graphify version, CI validation (opt-in), Code graph (Graphify), Commands, Limits, Merge conflicts, Normal use, Required check (administrators) (+4 more)

### Community 300 - "safe_prose"
Cohesion: 0.26
Nodes (9): safe_prose(), test_a_dot_inside_a_name_is_not_a_sentence_end(), test_a_long_text_ends_after_its_last_whole_sentence(), test_a_text_that_fits_is_unchanged_apart_from_its_whitespace(), test_one_unbroken_token_is_cut_where_it_must_be(), test_other_sentence_ends_count(), test_secret_looking_text_is_shown_as_written_the_comment_is_not_scanned(), test_the_limit_is_never_exceeded() (+1 more)

### Community 301 - "test_jira_attachments.py"
Cohesion: 0.26
Nodes (6): _att(), _raw(), test_attachment_metadata_is_kept_and_urls_are_dropped(), test_download_errors_map_to_jira_errors(), test_malformed_attachment_entries_are_dropped_with_a_warning(), test_story_without_attachments_maps_to_an_empty_tuple()

### Community 302 - "test_workspace_limit_failure.py"
Cohesion: 0.21
Nodes (7): small(), test_a_breach_during_implementation_cancels_the_agent_and_fails_the_attempt(), test_a_breach_reported_as_the_plan_finishes_never_yields_a_plan(), plan_then_breach(), test_a_validation_command_over_the_entry_cap_fails_without_a_repair(), flood(), test_limit_codes_are_permanent()

### Community 303 - "test_node_command_policy.py"
Cohesion: 0.31
Nodes (10): check(), test_a_script_command_cannot_use_the_network(), test_brackets_stay_refused_where_a_rule_has_no_use_for_them(), test_everything_else_is_refused(), test_framework_route_paths_are_allowed_for_the_syntax_check(), test_route_path_characters_do_not_open_the_policy(), test_the_allowed_node_commands(), test_the_kind_must_match_the_rule() (+2 more)

### Community 304 - "local/main.tf"
Cohesion: 0.27
Nodes (9): aws_dynamodb_table.local, aws_s3_bucket.artifacts, aws_sqs_queue.jobs, aws_sqs_queue.jobs_dlq, Terraform module: infra/terraform/local, local.dynamodb_tables, local.prefix, provider.aws (+1 more)

### Community 305 - "ts/package.json"
Cohesion: 0.20
Nodes (11): @types/node, typescript, devDependencies, @types/node@22.9.0, typescript@5.6.3, name, private, scripts (+3 more)

### Community 306 - "build_attachment_collector"
Cohesion: 0.23
Nodes (7): model_supports_attachments(), build_attachment_collector(), _settings(), test_an_unknown_allowed_type_is_a_configuration_error(), test_disabled_or_without_jira_rest_there_is_no_collector(), test_limits_come_from_settings_and_never_exceed_the_artifact_limit(), test_inference_profile_ids_are_multimodal()

### Community 307 - "host_name_addresses"
Cohesion: 0.18
Nodes (5): host_name_addresses(), HostLookupError, test_a_host_name_that_does_not_exist_is_skipped(), test_an_unanswered_host_name_lookup_is_a_failure_not_an_empty_answer(), lookup()

### Community 308 - "pytest_env.py"
Cohesion: 0.20
Nodes (4): _bundled_plugins(), _pytest11(), _release(), _repository_mentions()

### Community 309 - "tests/conftest.py"
Cohesion: 0.24
Nodes (6): _isolated_cwd(), _no_real_github_or_jira(), guarded(), guarded_async(), _refuse_vendors(), settings()

### Community 312 - "test_table_schema.py"
Cohesion: 0.24
Nodes (7): _index_keys(), projections(), schema(), test_both_tables_are_on_demand_standard_class(), test_no_index_projects_all_attributes(), test_terraform_and_bootstrap_enable_the_same_ttl_attributes(), test_terraform_decodes_the_same_schema_files()

### Community 313 - "5. Queue and worker"
Cohesion: 0.18
Nodes (7): 5.1 Queue and message format, 5.2 Relay, 5.3 Claim, lease and heartbeat, 5.5 DLQ, 5.7 Dead hooks and maintenance, 5.8 Graceful shutdown, 5. Queue and worker

### Community 314 - "Docker debugging"
Cohesion: 0.18
Nodes (10): AWS CLI against Floci (read-only checks), Compose: status and logs, ctop (live resource use), dive (image layers), Docker debugging, Floci web console, lazydocker (terminal UI), Sandboxes and other worker containers: safe filters (+2 more)

### Community 316 - "execution-image-release.yml"
Cohesion: 0.18
Nodes (10): concurrency, cancel-in-progress, group, defaults, run, name, on, workflow_dispatch (+2 more)

### Community 317 - "java-image-release.yml"
Cohesion: 0.18
Nodes (10): concurrency, cancel-in-progress, group, defaults, run, name, on, workflow_dispatch (+2 more)

### Community 318 - "JobClaim"
Cohesion: 0.22
Nodes (3): claimed(), JobClaim, one()

### Community 319 - "AI Code Change Agent"
Cohesion: 0.18
Nodes (11): AI Code Change Agent, Documentation, End-to-end flow, Features, Not built yet, Opt-in and opt-out, Pending testing, Quick start (+3 more)

### Community 320 - "redact_sensitive"
Cohesion: 0.24
Nodes (6): redact_sensitive(), _scrub(), test_a_token_in_any_logged_value_is_masked(), test_every_sensitive_key_family_is_redacted(), test_github_token_and_authorization_log_fields_are_redacted(), test_redacts_sensitive_keys()

### Community 321 - "PythonContainerToolchain"
Cohesion: 0.24
Nodes (4): container_env(), launcher_argv(), PythonContainerToolchain, runs_pytest()

### Community 322 - "history"
Cohesion: 0.20
Nodes (7): anthropic_blocks(), history(), real_tool_content(), screenshot_tool(), test_a_plain_base64_string_result_is_text_not_an_image(), test_anthropic_adapter_sends_the_screenshot_as_a_base64_image_block(), test_bedrock_adapter_sends_the_screenshot_as_a_png_image_in_the_tool_result()

### Community 323 - "Browser"
Cohesion: 0.18
Nodes (3): Browser, test_a_closed_guard_session_marks_the_runner_crashed(), test_the_guard_is_enabled_for_every_request_before_any_page_opens()

### Community 324 - "test_the_session_cost_summary_runs_before_the_worker_executor_shuts_down"
Cohesion: 0.18
Nodes (3): _ExecutorCostQuery, test_the_session_cost_summary_runs_before_the_worker_executor_shuts_down(), worker_app()

### Community 325 - "Automated Jira-to-draft-PR pipeline"
Cohesion: 0.20
Nodes (10): Automated Jira-to-draft-PR pipeline, Automatic policy gates, Configuration (production-like), Failure, retry and idempotency, Flow, Jira reporting, LLM cost, Onboarding a repository (no registration, no redeploy) (+2 more)

### Community 326 - "Node.js execution (JavaScript and TypeScript, npm only)"
Cohesion: 0.20
Nodes (10): Acceptance, Command selection (deterministic, nothing invented), Deferred and known limits, Dependencies: `npm ci --ignore-scripts`, never in the sandbox, Image (Node 24), Node.js execution (JavaScript and TypeScript, npm only), Scope, Security (+2 more)

### Community 327 - "GitHub setup (personal access token)"
Cohesion: 0.20
Nodes (10): Classic tokens, Create the token, Diagnosing GitHub permission errors, GitHub setup (personal access token), Give it to the worker, How the platform uses the token, Limitations, Live authorisation (how a repository becomes allowed) (+2 more)

### Community 328 - "images"
Cohesion: 0.20
Nodes (9): defaultDockerImage, images, architecture, creationDate, description, dockerImage, guestRuntime, imageId (+1 more)

### Community 330 - "LlmCallRecord"
Cohesion: 0.24
Nodes (3): LlmCallRecord, MemoryStore, AcceptingStore

### Community 331 - "cjs/package.json"
Cohesion: 0.22
Nodes (9): dependencies, ms@2.1.3, ms, main, name, private, scripts, lint (+1 more)

### Community 332 - "test_a_deployment_that_configured_no_browser_image_starts_without_a_browser"
Cohesion: 0.22
Nodes (4): settings(), test_a_deployment_that_configured_no_browser_image_starts_without_a_browser(), test_an_issue_without_a_website_never_needs_the_browser_image(), test_the_browser_is_on_by_default()

### Community 333 - "test_opaque_entries.py"
Cohesion: 0.36
Nodes (5): _plan(), _run(), test_a_plan_test_path_under_an_opaque_entry_fails_before_any_agent_work(), test_a_plan_touching_an_opaque_path_fails_before_any_agent_work(), test_a_repository_with_opaque_entries_is_worked_on_and_reaches_final_approval()

### Community 334 - "test_java_command_policy.py"
Cohesion: 0.36
Nodes (7): check(), test_a_java_command_cannot_use_the_network(), test_everything_else_is_refused(), test_other_toolchains_do_not_allow_maven(), test_the_allowed_java_commands(), test_the_java_toolchain_does_not_allow_other_commands(), test_the_kind_must_match_the_rule()

### Community 335 - "test_plan_test_paths.py"
Cohesion: 0.42
Nodes (7): _plan(), _scope(), test_kan57_shape_passes_plan_scope_and_completion(), test_other_layouts(), test_plan_test_path(), test_unnamed_file_and_delete_still_rejected(), test_unusable_entries_allow_nothing()

### Community 336 - "Architecture"
Cohesion: 0.22
Nodes (9): Architecture, Attempt states, Components, Components, Flow, Issue attachments, Multi-repository issues and research, State and persistence (+1 more)

### Community 337 - "Dynamic dependency provisioning"
Cohesion: 0.22
Nodes (9): Container lifecycle, Dynamic dependency provisioning, Failure codes, Flow, Opaque manifests, Packages that cannot be obtained, Supply chain, When it runs (+1 more)

### Community 338 - "Java execution (Maven only, JDK 21)"
Cohesion: 0.22
Nodes (9): Command selection (deterministic, nothing invented), Deferred and known limits, Dependencies: an offline repository bundle, no lockfile, Image (JDK 21, Maven 3.9.16), Java execution (Maven only, JDK 21), Release and acceptance, Scope, Security (+1 more)

### Community 339 - "Security model"
Cohesion: 0.22
Nodes (9): AWS access (IAM), Browser destinations (S2138, in progress), Browser tools in the agent (S2138 slice 3, security close-out), Delivery without tests (the default), Java execution, Multi-repository, research and cost guards, Node.js execution, Repository selection and authorisation (+1 more)

### Community 340 - "Jira webhook setup"
Cohesion: 0.22
Nodes (9): Jira webhook setup, Local POC demo on Floci, Reporting (optional), Repository declaration in the Summary, Request contract, Responses and duplicate behaviour, Review revisions (`/revise`), Task option: Add tests (optional) (+1 more)

### Community 341 - "scripts/package.json"
Cohesion: 0.28
Nodes (8): bufferutil, esbuild, dependencies, bufferutil@4.0.8, esbuild@0.24.0, name, private, version

### Community 342 - "compilerOptions"
Cohesion: 0.22
Nodes (8): compilerOptions, module, noEmit, skipLibCheck, strict, target, types, include

### Community 344 - "_snap"
Cohesion: 0.28
Nodes (7): _snap(), test_monitor_prints_changes_and_stops_at_a_terminal_state(), no_sleep(), test_monitor_stops_at_the_timeout_and_on_a_refused_intake(), blocked(), planning(), failed()

### Community 345 - "Deploy ACCA"
Cohesion: 0.25
Nodes (8): 1. Test the whole stack locally on Floci, 2. What you need for AWS, 3. Apply, 4. Set the secrets, 5. Check, 6. Update and destroy, A real run on the local instance (optional; calls Jira, GitHub and a paid model), Deploy ACCA

### Community 346 - "How the project works (end to end)"
Cohesion: 0.25
Nodes (8): Components, How the project works (end to end), Local run from a fresh clone, Multi-repository issue, Optional: investigate a website the issue names, Safety in one place, Single-repository issue, Where to go next

### Community 347 - "Python execution and documentation research"
Cohesion: 0.25
Nodes (8): A repository that is already red (baseline attribution), Allowed commands, Dependency preparation (ADR-010), Execution image, Pytest plugins and validation outcomes, Python execution and documentation research, Sandbox, TODO: other languages

### Community 349 - "LLM API usage and cost tracking"
Cohesion: 0.29
Nodes (7): Bedrock (staging and production), Limitations, LLM API usage and cost tracking, Pricing, Provider and model, Reports, Verified run: KAN-7, 2026-11-25

### Community 350 - "sitecustomize.py"
Cohesion: 0.33
Nodes (3): _exact(), wrapper(), _has_exact_case()

### Community 354 - "AGENTS.md"
Cohesion: 0.33
Nodes (5): Architecture (fixed), Browser targets, Code graph, Engineering, Security invariants

### Community 355 - "AWS deployment readiness"
Cohesion: 0.33
Nodes (6): 1. What is proven locally, 2. Service-to-component map, 3. What a real deployment still needs (needs approval), 4. Floci gaps to remember, AWS deployment readiness, Cost (summary)

### Community 356 - "floci"
Cohesion: 0.33
Nodes (5): FLOCI_SERVICES_EC2_IMAGE_CATALOG_PATH, environment, volumes, services, floci

### Community 360 - "_java_rig"
Cohesion: 0.47
Nodes (3): _java_rig(), test_a_maven_project_discovers_and_prepares_its_bundle_without_any_task_option(), test_an_unsupported_java_project_is_blocked_before_any_agent_work()

### Community 361 - "_crash_naming_the_attempt"
Cohesion: 0.33
Nodes (4): start(), _crash_naming_the_attempt(), crash(), test_adopting_an_attempt_the_record_names_never_moves_it_back()

### Community 362 - "test_check_image_present_reads_the_result_protocol_label"
Cohesion: 0.40
Nodes (3): test_check_image_present_never_pulls(), fake_run(), test_check_image_present_reads_the_result_protocol_label()

### Community 363 - "ADR-012: LLM usage and cost ledger"
Cohesion: 0.40
Nodes (4): ADR-012: LLM usage and cost ledger, Consequences, Context, Decision

### Community 364 - "ADR-014: Floci as the local AWS emulator"
Cohesion: 0.40
Nodes (5): ADR-014: Floci as the local AWS emulator, Consequences, Context, Decision, Rejected alternatives

### Community 365 - "ADR-017: Jira Story attachments as multimodal agent input"
Cohesion: 0.40
Nodes (5): ADR-017: Jira Story attachments as multimodal agent input, Alternatives rejected, Consequences, Context, Decision

### Community 366 - "ADR-024: Platform-owned test result capture"
Cohesion: 0.40
Nodes (4): ADR-024: Platform-owned test result capture, Consequences, Context, Threat model and what stays open

### Community 367 - "retry_delay_seconds"
Cohesion: 0.40
Nodes (3): backoff_seconds(), retry_delay_seconds(), test_backoff_is_exponential_and_capped()

### Community 370 - "test_a_failed_refresh_never_shrinks_the_known_host_addresses"
Cohesion: 0.40
Nodes (3): test_a_failed_refresh_never_shrinks_the_known_host_addresses(), test_host_addresses_are_looked_up_once_per_refresh_and_kept(), fake()

### Community 372 - "test_planning_provisions_requirements_behind_a_build_only_pyproject"
Cohesion: 0.50
Nodes (3): _event(), test_competing_lockfiles_block_planning_and_log_a_safe_detail(), test_planning_provisions_requirements_behind_a_build_only_pyproject()

### Community 374 - "reference_sources.yaml"
Cohesion: 0.50
Nodes (3): allowed_hosts, secondary_hosts, version

### Community 376 - "Architecture documentation"
Cohesion: 0.50
Nodes (4): Architecture documentation, Diagrams, Last verified, Regenerating the diagrams

### Community 377 - "ADR-013-multi-repository-fan-out.md"
Cohesion: 0.50
Nodes (3): ADR-013: Multi-repository Stories by parent/child fan-out, Decision, Rejected alternatives

### Community 378 - "ADR-018: Host-bound browser credentials, a single login POST, screenshots the model can see, browser evidence"
Cohesion: 0.50
Nodes (4): ADR-018: Host-bound browser credentials, a single login POST, screenshots the model can see, browser evidence, Consequences, Context, Decision

## Knowledge Gaps
- **17 isolated node(s):** `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_DEFAULT_REGION`, `AWS_REGION`, `AWS_CONFIG_FILE` (+12 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 4463 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **108 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Settings` connect `Settings` to `typing`, `DependencyRequest`, `RepositorySelectionError`, `test_coding_agent.py`, `ArtifactKind`, `CodeChangeService`, `json`, `attachments.py`, `re`, `ListBaseline`, `run`, `test_pipeline_floci.py`, `ArtifactScope`, `test_lambda_handler.py`, `base64`, `receive.py`, `pytest`, `argparse`, `Approval`, `ResolverEgress`, `stores.py`, `worker_app`, `test_operations.py`, `test_browser_e2e_offline.py`, `test_execution_adapters.py`, `test_java_image.py`, `test_maven_dependency_preparer.py`, `main.py`, `frame_untrusted`, `AwsClients`, `test_node_image.py`, `test_jira_webhook_simulator.py`, `env_contract.py`, `DestinationPolicy`, `test_run_issue.py`, `test_llm_provider.py`, `GitHubRequestPolicy`, `PriceTable`, `test_portable_paths.py`, `test_execution_image.py`, `lambda_handler.py`, `require_execution_image`, `deploy_webhook_lambda_floci.py`, `test_floci_deploy_scripts.py`, `test_reference_hosts.py`, `test_branch_format.py`, `unit/test_composition.py`, `safety.py`, `ConfigurationError`, `test_resolver_tls.py`, `Any`, `test_slice4_config.py`, `test_aws_clients.py`, `test_errors.py`, `test_model_fallback.py`, `test_checkpointer_dynamo.py`, `test_browser_release.py`, `CliStores`, `test_checkpointer.py`, `test_release_enforcement.py`, `GateStatus`, `JiraOutcomeReporter`, `pipeline.py`, `test_pipeline.py`, `destinations.py`, `test_private_policy.py`, `test_composition_floci.py`, `test_webhook_ingress_policy.py`, `check_environment`, `test_webhook_items.py`, `Advanced: the default is fine`, `test_agent_integration.py`, `test_settings_docs.py`, `pricing.py`, `test_tool_call_and_tool_result_round_trip_are_recorded_as_bedrock_floci`, `build_attachment_collector`, `tests/conftest.py`, `test_the_session_cost_summary_runs_before_the_worker_executor_shuts_down`, `GitHub setup (personal access token)`, `test_a_deployment_that_configured_no_browser_image_starts_without_a_browser`, `build_cost_reporter`, `test_acceptance_can_build_no_publisher_and_no_reporter`?**
  _High betweenness centrality (0.031) - this node is a cross-community bridge._
- **Are the 206 inferred relationships involving `Settings` (e.g. with `2.3 Configuration loading` and `Configuration (environment contract)`) actually correct?**
  _`Settings` has 206 INFERRED edges - model-reasoned connections that need verification._
- **What connects `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_DEFAULT_REGION` to the rest of the system?**
  _17 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `runtime.py` be split into smaller, more focused modules?**
  _Cohesion score 0.01360920131080126 - nodes in this community are weakly interconnected._
- **Why does `DependencyPolicyError` connect `DependencyPolicyError` to `steps.py`, `typing`, `test_a_preparation_failure_before_the_agent_spends_no_slot`, `DependencyRequest`, `test_dependency_manifests.py`, `test_task_options_workflow.py`, `MavenDependencyToolchain`, `test_dependency_preparer.py`, `base64`, `test_resolver_tls.py`, `test_maven_project.py`, `test_dependency_inventory.py`, `process.py`, `test_node_dependency_toolchain.py`, `_Scanner`, `make_rig`, `DependencyFailureCode`, `ResolverEgress`, `MetadataVerifier`, `worker_app`, `test_resolver_tls_docker.py`, `test_maven_dependency_preparer.py`, `os`, `test_dependency_selection.py`?**
  _High betweenness centrality (0.015) - this node is a cross-community bridge._
- **Are the 16 inferred relationships involving `Table` (e.g. with `DynamoChangeUnitOfWork` and `DynamoJiraReportStore`) actually correct?**
  _`Table` has 16 INFERRED edges - model-reasoned connections that need verification._
- **Should `steps.py` be split into smaller, more focused modules?**
  _Cohesion score 0.019651880965749578 - nodes in this community are weakly interconnected._