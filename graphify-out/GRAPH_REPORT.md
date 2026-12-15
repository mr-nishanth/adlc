# Graph Report - ai-code-change-agent

## Corpus Check
- 787 files · ~726,085 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 25 file(s) not represented in the graph (top: (none) 14, .tftpl 3, .example 2)

## Summary
- 16170 nodes · 54899 edges · 434 communities (339 shown, 95 thin omitted)
- Extraction: 84% EXTRACTED · 16% INFERRED · 0% AMBIGUOUS · INFERRED: 8921 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- workspaces/models.py
- orchestration/intake.py
- CodeChangeService
- test_multirepo.py
- CodeChangeAttempt
- CheckKind
- hashlib
- FileChange
- DependencyPolicyError
- test_slice5_security_fixes.py
- test_coding_agent.py
- test_workspace_limits.py
- test_run_issue.py
- dependencies/policy.py
- change_store.py
- Decision
- DockerWorkspaceRuntime
- run
- attachments.py
- test_outcome_classification.py
- test_session.py
- Coordinator
- steps.py
- typing
- dynamo.py
- CheckStatus
- BrowserSession
- Outcome
- runtime.py
- StepResult
- BaselineError
- deploy_webhook_lambda_floci.py
- JobFailedError
- pathlib
- Table
- test_browser_e2e_local.py
- test_dependency_preparer.py
- RepositoryProfile
- publisher.py
- publish_rig
- test_linux_sandbox_acceptance_script.py
- Rejection
- keys.py
- json
- make_rig
- receive.py
- test_login_adapter.py
- composition.py
- ConfigurationError
- GitHubTokenAuth
- ProcessResult
- Rig
- test_intake_and_composition.py
- ReferenceRefusedError
- LocalFilesystemArtifactStore
- MemoryChanges
- run_launcher
- ArtifactKind
- test_execution_adapters.py
- DockerSandbox
- ArtifactScope
- source_coverage.py
- browser/test_evidence.py
- node_project.py
- main.py
- test_credentials.py
- test_operations.py
- test_dependency_inventory.py
- test_baseline_reader.py
- AttemptStatus
- test_intake_resolution.py
- run_issue.py
- usage_store.py
- operations.py
- node.py
- StoryContext
- MetadataVerifier
- stores.py
- release_manifest.py
- sandbox.py
- browser_tools.py
- test_browser_e2e_offline.py
- DynamoSqsJobQueue
- Settings
- test_lambda_package.py
- ChangeConflictError
- test_reference_hosts.py
- test_java_dependency_bundle_docker.py
- test_lambda_handler.py
- DynamoUnitOfWork
- DynamoMultiRepoStore
- test_change_store_dynamo.py
- test_source_coverage.py
- AwsClients
- Worker
- httpx
- uuid
- browser/adapter.py
- SubprocessRunner
- delivered
- pytest
- jira/errors.py
- test_pipeline_floci.py
- test_review_fixes.py
- table.py
- test_maven_dependency_preparer.py
- workflow.py
- test_reference_search.py
- ImplementationPlan
- usage.py
- fake_github.py
- ValidationReport
- test_story_and_reporting.py
- DependencyFailureCode
- workspaces/errors.py
- ArtifactService
- test_node_image.py
- test_pytest_env.py
- test_llm_provider.py
- make_client
- argparse
- test_result_capture.py
- test_dependency_selection.py
- JiraIssue
- test_queue_stubbed.py
- ARCHITECTURE-DECISIONS.md
- collections_abc
- browser/runner.py
- MemoryChangeStore
- test_java_coverage.py
- aws_lambda_function.webhook
- costs/report.py
- test_revision_slots.py
- test_slice4_config.py
- targets.py
- FakeGitHub
- test_result_capture_fix_wave2.py
- test_browser_release.py
- test_jira_webhook_simulator.py
- mapper.py
- org.junit.jupiter.api.Test
- subprocess
- FakeDriver
- test_proxy.py
- test_worker.py
- lambda_handler.py
- DurableJiraReporter
- os
- test_collector.py
- PriceTable
- require_execution_image
- config.py
- aws_local_test.py
- test_makefile.py
- safety.py
- unit/test_composition.py
- test_costs.py
- Architecture decisions (owner-approved 2026-11-25)
- InMemoryWebhookRepository
- test_execution_release_candidate.py
- test_stored_target.py
- test_portable_paths.py
- test_proxy_ready_gate.py
- json_response
- validate
- score.py
- CommentJira
- test_execution_image.py
- test_java_checks_docker.py
- asyncio
- aws/outputs.tf
- DestinationPolicy
- DynamoRevisionStore
- browser_proxy.py
- test_resolver_tls.py
- test_settings.py
- pipeline.py
- shutil
- test_blocked_validation.py
- test_graphify_hook.py
- Any
- test_checkpointer.py
- PlaywrightDriver
- acca_pytest_launcher.py
- test_pipeline.py
- test_checkpointer_dynamo.py
- test_jira_attachments.py
- world.py
- test_env_scripts.py
- graphify-validation.yml
- test_local_status.py
- test_release_enforcement.py
- test_workflow_browser.py
- test_delivery_without_tests.py
- StoryAttachment
- test_agent_integration.py
- test_delivery_evidence.py
- test_repair_cycles.py
- test_delivery_eligibility.py
- environment
- test_artifact_service.py
- .run_once
- test_dependency_bundle_docker.py
- jira.py
- test_login_runner.py
- test_node_image_docker.py
- test_resolver_tls_docker.py
- test_revision_webhook.py
- browser-image-release.yml
- node-image-release.yml
- GateStatus
- test_webhook_items.py
- frame
- Duplex
- test_jira_architecture.py
- ReportState
- body_bytes
- s3.py
- local_status.py
- test_boundaries.py
- aws/variables.tf
- ResolverEgress
- test_teardown_shield.py
- _env.sh
- browser.py
- Job
- GitHubRequestPolicy
- test_node_checks_docker.py
- AI Code Change Agent: Low-Level Design
- task_options_rules.py
- Multi-repository issues
- test_private_policy.py
- issues.py
- test_node_command_policy.py
- doctor.py
- to_rich_text
- test_webhook_ingress_policy.py
- test_result_capture_runtime.py
- test_verify_cli.py
- MemoryQueue
- test_architecture.py
- test_node_image_release_workflow.py
- test_execution_references.py
- support/revisions.py
- DynamoDB data model, job model and checkpointer
- Local end-to-end run: one real Jira issue, one command
- ApprovalGate
- ._check_login_targets
- test_bedrock_proxy.py
- browser_app.py
- task_options.py
- test_execution_image_release_workflow.py
- test_linux_sandbox_workflow.py
- worker.tf
- test_sandbox_cleanup.py
- check_execution_image.py
- acceptance/report.py
- publish
- publish
- test_validation_comment_lines.py
- python_toolchain.py
- test_java_image_docker.py
- ADR-010: Dynamic dependency provisioning by trusted infrastructure
- with
- with
- with
- with
- floci
- test_settings_docs.py
- AI Code Change Agent: High-Level Design
- Operations runbook: local commands and troubleshooting
- S2138: dynamic browser access (architecture)
- linux-sandbox-acceptance.yml
- test_issue_targets.py
- test_command_policy.py
- capacity.py
- steps
- esm/package.json
- Result
- main
- branch.py
- test_a_multi_repository_story_in_manual_mode_completes_its_parent_once
- test_crash_recovery.py
- test_java_prefetch_script_docker.py
- test_report_attachment_section.py
- test_usage_items.py
- ._generate
- .login
- Ctx
- Advanced: the default is fine
- Getting started: setup and run
- Code graph (Graphify)
- generated_output.py
- redact_sensitive
- HangingBeatQueue
- local/main.tf
- ts/package.json
- egress_proxy.py
- host_name_addresses
- adf.py
- tests/conftest.py
- test_table_schema.py
- .execute
- execution-image-release.yml
- java-image-release.yml
- AI Code Change Agent
- acceptance/test_runner.py
- test_task_options_snapshot.py
- Automated Jira-to-draft-PR pipeline
- Docker debugging
- GitHub setup (personal access token)
- images
- scripts/__init__.py
- DeliveryPublishers
- cjs/package.json
- test_opaque_entries.py
- test_plan_test_paths.py
- Architecture
- Java execution (Maven only, JDK 21)
- Node.js execution (JavaScript and TypeScript, npm only)
- Jira webhook setup
- scripts/package.json
- docker/__init__.py
- compilerOptions
- Deploy ACCA
- How the project works (end to end)
- Python execution and documentation research
- JavaContainerToolchain
- _Port
- LLM API usage and cost tracking
- transient.py
- test_shutdown_cancels_a_long_job_after_the_grace_and_gives_its_lease_back
- AWS deployment readiness
- floci
- .handle
- _crash_naming_the_attempt
- ADR-012: LLM usage and cost ledger
- ADR-014: Floci as the local AWS emulator
- ADR-017: Jira Story attachments as multimodal agent input
- ADR-021: Owner-scoped credentials and Jira-field-authoritative repository selection
- ADR-023: The Jira Summary's keywords select repositories through a mapping table
- retry_delay_seconds
- protocol.py
- MultiHub
- test_destination_ranges.py
- test_an_overtaken_last_attempt_resumes_the_recorded_attempt
- reference_sources.yaml
- Architecture documentation
- ADR-019: Live PAT repository resolution
- ADR-022: Same-PR review revisions triggered by a Jira comment
- ADR-024: Platform-owned test result capture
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
9. `CodeChangeAttempt` - 155 edges
10. `CodeChangeSteps` - 153 edges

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

## Communities (434 total, 95 thin omitted)

### Community 0 - "workspaces/models.py"
Cohesion: 0.02
Nodes (140): 7.4.5 Platform test result capture, Decision, storable_text(), CommandBlockedError, ApprovedCommand, ChangeLimits, CleanupResult, CommandResult (+132 more)

### Community 1 - "orchestration/intake.py"
Cohesion: 0.02
Nodes (81): 3.3 Intake job (`code_change.intake`), 3.4 Repository resolution (live, PAT-authorised; no model), 3. Jira intake, Decision, check_repositories(), resolve_declared(), RepositoryAccess, _blocked_report() (+73 more)

### Community 2 - "CodeChangeService"
Cohesion: 0.03
Nodes (60): AttemptListing, ChangeStore, ChangeUnitOfWork, CodeChangeService, retry_concurrent(), wrapper(), retry_delay(), RetryingService (+52 more)

### Community 3 - "test_multirepo.py"
Cohesion: 0.04
Nodes (108): 11.5 Multi-repository parent and child, ChildStatus, ParentStatus, ReportState, CommentResult, test_children_resumed_after_their_gates_finish_the_parent_once(), declare(), artifact_service() (+100 more)

### Community 4 - "CodeChangeAttempt"
Cohesion: 0.03
Nodes (39): 6.2 Steps (`orchestration/steps.py`), load_verified(), sha256_hex(), store_model(), DeliveryManifest, opaque_conflict(), BaselineEntry, DeliveryTarget (+31 more)

### Community 5 - "CheckKind"
Cohesion: 0.03
Nodes (84): 7.4.1 Pytest plugins, 7.4.2 Outcomes and aggregation, 7.4.3 Repair eligibility and routing, 7.4.6 Source coverage, 7.4 Validation, 2. Failure: `validation_failed` with `plan_scope: outside the approved plan: <test file>`, TaskOptions, TreeEntry (+76 more)

### Community 6 - "hashlib"
Cohesion: 0.04
Nodes (25): project_digest(), DependencyBundle, LockedPackage, _reap_dependency_orphans(), DependencyRequest, corporate_ca_certificates(), DockerDependencyPreparer, _freeze() (+17 more)

### Community 7 - "FileChange"
Cohesion: 0.04
Nodes (96): Platform test result capture (ADR-024), ChangeOp, FileChange, changeset(), _changed(), ChangesetDocument, needs_tree(), _docker() (+88 more)

### Community 8 - "DependencyPolicyError"
Cohesion: 0.03
Nodes (66): 7.8 Execution adapters, DependencyPreparer, inventory_summary(), PythonDependencyToolchain, DependencyToolchain, DirEntry, setup_cfg_declares_dependencies(), _agreeing() (+58 more)

### Community 9 - "test_slice5_security_fixes.py"
Cohesion: 0.03
Nodes (67): 14. Slice 2: the browser runtime (implemented and verified on real Docker), secret_variants(), driver(), _PlaywrightError, Route, test_a_page_cannot_flood_the_model_with_a_giant_title_or_url(), test_a_popup_is_closed_but_the_main_page_is_not(), test_console_and_page_errors_are_bounded_and_cleared_by_reading() (+59 more)

### Community 10 - "test_coding_agent.py"
Cohesion: 0.06
Nodes (72): main(), AgentRunError, CodingAgent, CodingAgentConfig, transient_cause(), test_the_deep_agent_plans_and_implements_inside_the_real_sandbox(), png(), call() (+64 more)

### Community 11 - "test_workspace_limits.py"
Cohesion: 0.03
Nodes (56): 7.7 Workspace limits, meta.json and the reaper, WorkspaceDiskSpaceLowError, WorkspaceFileCountError, WorkspaceLimitError, evaluate(), _in_monitor_thread(), body(), settle() (+48 more)

### Community 12 - "test_run_issue.py"
Cohesion: 0.05
Nodes (73): attachment_preview(), check_environment(), issue_status(), main(), preflight(), test_run_issue_preflight_prints_the_live_fix_without_registering(), _adf(), _Artifacts (+65 more)

### Community 13 - "dependencies/policy.py"
Cohesion: 0.04
Nodes (40): compact_inventory(), ExcludedPath, _Facts, failed_inventory(), InventoryNotice, InventoryReader, _join(), load_ini() (+32 more)

### Community 14 - "change_store.py"
Cohesion: 0.05
Nodes (46): ReportRecord, _approval(), _attempt(), _encode_target(), _listing(), _opt_int(), _opt_str(), _opt_uuid() (+38 more)

### Community 15 - "Decision"
Cohesion: 0.06
Nodes (86): Dependencies: `npm ci --ignore-scripts`, never in the sandbox, Decision, class_source_path(), ClassCounts, _count(), fresh_reports(), _invalid(), limit_exceeded() (+78 more)

### Community 16 - "DockerWorkspaceRuntime"
Cohesion: 0.05
Nodes (34): current_claim(), WorkspaceRuntimeError, WorkspaceHandle, OwnershipReader, ReapPolicy, DockerWorkspaceRuntime, finish(), kill() (+26 more)

### Community 17 - "run"
Cohesion: 0.05
Nodes (83): FakePort, good_capture(), make(), make_open(), run(), test_a_click_that_leaves_the_story_site_blocks_reading_until_reopened(), test_a_failed_login_is_reported_and_attempts_are_limited(), test_a_failed_navigation_leaves_the_page_untrusted() (+75 more)

### Community 18 - "attachments.py"
Cohesion: 0.04
Nodes (55): media_tokens(), AttachmentBundle, AttachmentCollector, AttachmentInput, AttachmentNote, _list(), model_supports_attachments(), _note() (+47 more)

### Community 19 - "test_outcome_classification.py"
Cohesion: 0.04
Nodes (88): is_test_harness_control(), classify(), _code(), _explain(), _explained(), _first_party_names(), _names_changed_file(), _plugin_missing() (+80 more)

### Community 20 - "test_session.py"
Cohesion: 0.05
Nodes (70): BrowserSessionError, test_a_network_listing_failure_fails_the_session_closed(), test_deeply_nested_runner_output_is_an_invalid_response_not_a_crash(), test_every_docker_network_gateway_and_the_owner_cidrs_reach_the_proxy(), test_more_than_the_inspect_chunk_of_networks_is_covered_and_a_huge_count_fails(), test_session_ids_are_96_bits_and_tmpfs_is_nodev(), test_the_session_passes_only_this_jobs_targets_to_the_proxy_container(), Browser (+62 more)

### Community 21 - "Coordinator"
Cohesion: 0.04
Nodes (18): 5.6 Job kinds, 8.5 Dead jobs: every DEAD path runs the job kind's hook, ChildContext, Coordinator, parent_report_id(), ReportRetryableError, Child, ContractDoc (+10 more)

### Community 22 - "steps.py"
Cohesion: 0.03
Nodes (59): 7.4.4 Jira wording, canonical_json(), attachment_report_section(), _shown_type(), commit_message(), build_pull_request(), _option_labels(), pull_request_title() (+51 more)

### Community 23 - "typing"
Cohesion: 0.03
Nodes (40): _part_size(), request_bytes(), request_size(), task_message(), StoryAttachmentNote, count_tokens(), media_block(), summarization_token_counter() (+32 more)

### Community 24 - "dynamo.py"
Cohesion: 0.03
Nodes (47): e2e_ready(), _empty_bucket(), pytest_collection_modifyitems(), resources(), skip_reason(), pytest_collection_modifyitems(), _count(), handler() (+39 more)

### Community 25 - "CheckStatus"
Cohesion: 0.09
Nodes (80): CheckStatus, FakeRunner, _answer(), test_a_base_run_without_a_verdict_is_blocked_never_passed_or_failed(), test_a_base_tree_that_cannot_be_restored_is_blocked(), broken(), test_a_green_script_never_runs_on_the_base(), test_a_reset_that_leaves_the_tree_different_from_the_base_is_blocked_not_run() (+72 more)

### Community 26 - "BrowserSession"
Cohesion: 0.06
Nodes (62): BrowserCommandError, BrowserLimits, BrowserSession, _docker(), _finish(), _labels(), reap_orphans(), dead() (+54 more)

### Community 27 - "Outcome"
Cohesion: 0.06
Nodes (56): 3.2 Dedupe and enqueue (one transaction), revision_id_for(), DeliveryIdReused, Outcome, PersistenceError, ReceivedDelivery, issue_guard(), _comment_taken() (+48 more)

### Community 28 - "runtime.py"
Cohesion: 0.05
Nodes (50): claimed(), JobClaim, JobLease, JobLeaseReader, AttemptGetter, AttemptStatusReader, Clock, decide() (+42 more)

### Community 29 - "StepResult"
Cohesion: 0.05
Nodes (31): build_graph(), Nodes, _out(), checked_thread_id(), GateState, StepResult, WorkflowSteps, after() (+23 more)

### Community 30 - "BaselineError"
Cohesion: 0.05
Nodes (33): BaselineReaders, opaque_reason(), OpaqueEntry, ProviderRepository, RepositoryBaselineReader, VerifiedBaseline, BaselineError, BaselineFile (+25 more)

### Community 31 - "deploy_webhook_lambda_floci.py"
Cohesion: 0.05
Nodes (48): _code(), delete(), deploy(), DeployError, Deployment, _ensure_api(), _ensure_function(), _ensure_role() (+40 more)

### Community 32 - "JobFailedError"
Cohesion: 0.05
Nodes (20): 6.2 Refusal, retry and failure paths, 5.4 Retries and failure, 6.2.1 Review revision job (`code_change.revise`, ADR-022), JobFailedError, JobRetryableError, CommentReader, PullRequestReader, RevisionConflictError (+12 more)

### Community 33 - "pathlib"
Cohesion: 0.06
Nodes (60): WorkspaceStatus, ContainerLimits, baseline(), test_a_bundled_plugin_runs_async_tests_in_validation_and_the_sandbox(), created(), ListBaseline, make_runtime(), spec() (+52 more)

### Community 34 - "Table"
Cohesion: 0.06
Nodes (54): JobStatus, _system_random(), Table, acli(), cli(), cli_env(), _env(), _job() (+46 more)

### Community 35 - "test_browser_e2e_local.py"
Cohesion: 0.07
Nodes (49): tools(), evidence_context(), framed(), non_get(), _nothing_left_behind(), _requirements(), rig_with(), run_agent() (+41 more)

### Community 36 - "test_dependency_preparer.py"
Cohesion: 0.06
Nodes (57): WheelVerification, PublishedVerifier, StaticEgress, test_every_dependency_container_shares_the_limits_including_the_ca_reader(), test_resolver_and_installer_carry_cpu_nofile_and_fsize_limits(), test_the_dependency_containers_run_by_the_image_id_they_were_keyed_under(), test_the_installer_may_write_files_larger_than_the_wheel_download_cap(), value_after() (+49 more)

### Community 37 - "RepositoryProfile"
Cohesion: 0.04
Nodes (52): 7.5 Dependency provisioning and egress proxy, WorkflowPreconditionError, ProfileReader, CommandSpec, Indexing, Limits, RepositoryProfile, _Strict (+44 more)

### Community 38 - "publisher.py"
Cohesion: 0.06
Nodes (32): 8. GitHub integration, DeliveryError, DeliveryReceipt, DeliveryRequest, DeliveryStep, PullRequestState, tree_hash(), blob_sha() (+24 more)

### Community 39 - "publish_rig"
Cohesion: 0.06
Nodes (69): Fault, publish_rig(), name(), settings(), someone_elses_branch(), test_a_bad_format_stops_the_start_with_the_reason(), test_a_branch_taken_between_the_read_and_the_create_is_left_alone(), test_a_branch_that_is_not_this_issues_is_never_written() (+61 more)

### Community 40 - "test_linux_sandbox_acceptance_script.py"
Cohesion: 0.06
Nodes (61): _docker(), engine_facts(), fingerprint(), genuineness_reasons(), image_identity(), main(), _options(), Profile (+53 more)

### Community 41 - "Rejection"
Cohesion: 0.05
Nodes (58): Rejection, gif(), jpeg(), objstm_pdf(), webp(), zip_bomb_pdf(), _attachment(), _blocks() (+50 more)

### Community 42 - "keys.py"
Cohesion: 0.06
Nodes (47): 4.3 Entities and key patterns, DynamoChangeStore, encode_uuid(), active_attempt_guard(), agent_thread(), approval(), approval_prefix(), approval_revocation() (+39 more)

### Community 43 - "json"
Cohesion: 0.04
Nodes (60): _as_list(), _requirements(), _has_digest(), _parse(), approval_delete_statements(), allowed(), run_prepare(), setting_names() (+52 more)

### Community 44 - "make_rig"
Cohesion: 0.06
Nodes (56): python_profile(), FakeReporter, make_rig(), _container(), durable(), FakePreparer, kinds(), plan_with() (+48 more)

### Community 45 - "receive.py"
Cohesion: 0.05
Nodes (46): 3.1 Webhook verification (Lambda), adf_text(), _Comment, comment_content_sha256(), comment_event(), _CommentAuthor, CommentEvent, _CommentEvent (+38 more)

### Community 46 - "test_login_adapter.py"
Cohesion: 0.07
Nodes (66): BrowserEvidenceContext, BrowserToolError, b64(), BrokenArtifacts, corrupted(), FakeSession, new_scope(), opened() (+58 more)

### Community 47 - "composition.py"
Cohesion: 0.05
Nodes (46): 2.2 Worker (`worker_app`, `composition.py:517-664`), build_delivery_publishers(), build_dependency_preparer(), build_github_auth(), build_github_policy(), build_jira_reader(), build_jira_reporter(), build_live_repository_resolver() (+38 more)

### Community 48 - "ConfigurationError"
Cohesion: 0.05
Nodes (52): 7.8.1 Sandbox acceptance and execution image identity, _image(), _java_release_manifest(), _node_release_manifest(), _release_manifest(), _require_family_image(), _require_image_identity(), _require_java_image() (+44 more)

### Community 49 - "GitHubTokenAuth"
Cohesion: 0.05
Nodes (32): _document(), _load_settings(), run_github(), _text(), _verify(), valid_github_token(), GitHubAuthError, GitHubTokenAuth (+24 more)

### Community 50 - "ProcessResult"
Cohesion: 0.05
Nodes (54): _drain(), _feed(), ProcessResult, captured(), answer(), honest_response(), _launcher(), launcher_module() (+46 more)

### Community 51 - "Rig"
Cohesion: 0.06
Nodes (45): TransientStepError, recovery_for(), RetryQueue, worker_for(), Rig, automatic_rig(), failing_validation(), FailingReporter (+37 more)

### Community 52 - "test_intake_and_composition.py"
Cohesion: 0.07
Nodes (42): 6.1 LangGraph workflow graph, IntakeHandler, CheckpointExpiredError, RepositoryJira, FakeMappings, FakeJira, NoRepositoryJira, test_a_newer_profile_replaces_a_stale_one_only_when_no_attempt_is_active() (+34 more)

### Community 53 - "ReferenceRefusedError"
Cohesion: 0.05
Nodes (40): ReferenceDocument, ReferenceRefusedError, address_is_public(), HttpReferenceFetcher, _resolve(), _Text, fetcher(), html_to_text() (+32 more)

### Community 54 - "LocalFilesystemArtifactStore"
Cohesion: 0.06
Nodes (33): ArtifactError, ArtifactIntegrityError, ArtifactNotFoundError, ArtifactStorageError, ArtifactTooLargeError, decode_meta(), encode_meta(), ensure_private_root() (+25 more)

### Community 55 - "MemoryChanges"
Cohesion: 0.06
Nodes (36): AttemptRecovery, _uuid(), intake_report_id(), MemoryChanges, MemoryReportStore, UnregisteredRepositoryJira, attempt_in(), dead() (+28 more)

### Community 56 - "run_launcher"
Cohesion: 0.08
Nodes (59): LauncherRun, run_launcher(), frame_of(), test_a_collect_only_configuration_executes_nothing(), test_a_fabricated_summary_after_the_session_is_ignored(), test_a_hookwrapper_rewriting_reports_is_a_known_forgery(), test_a_large_output_cannot_push_the_frame_away(), test_a_test_error_is_recorded_as_error() (+51 more)

### Community 57 - "ArtifactKind"
Cohesion: 0.05
Nodes (28): ArtifactKind, S3ArtifactStore, aws(), backdoor(), bucket(), _keys(), store(), test_a_missing_bucket_maps_to_a_fixed_storage_error() (+20 more)

### Community 58 - "test_execution_adapters.py"
Cohesion: 0.06
Nodes (40): ChecksBlocked, blocking_reason(), bound_tests(), check(), Counting, engine_run(), FakeChecks, FakeDependencies (+32 more)

### Community 59 - "DockerSandbox"
Cohesion: 0.04
Nodes (33): 6.4 The Deep Agent, 6.5 Model providers, 6.7 Tracing, 6. Agent orchestration, Failure policy, Flow, Known live-provider limits (not verified live), Multimodal Jira attachments (design) (+25 more)

### Community 60 - "ArtifactScope"
Cohesion: 0.07
Nodes (11): ArtifactMeta, ArtifactScope, ArtifactStore, ScopedArtifacts, _prefix(), S3Backdoor, ArtifactBackdoor, ArtifactStoreContract (+3 more)

### Community 61 - "source_coverage.py"
Cohesion: 0.06
Nodes (40): _aliases(), _argument(), _checked(), _dotted(), _hides_failure(), _ignored(), _literal(), _may_not_pass() (+32 more)

### Community 62 - "browser/test_evidence.py"
Cohesion: 0.07
Nodes (52): _check_pixel_stream(), _check_png(), _chunk_length_ok(), EvidenceStoreError, _one_line(), safe_page_url(), safe_title(), ScreenshotInvalidError (+44 more)

### Community 63 - "node_project.py"
Cohesion: 0.07
Nodes (53): _bound(), _check_engines(), detect_node_project(), has_check_script(), _json_object(), _lower(), _names(), _next() (+45 more)

### Community 64 - "main.py"
Cohesion: 0.07
Nodes (38): repository_mappings(), add_acceptance_parser(), add_github_parser(), build_parser(), add_mappings_parser(), _default_store(), _run(), run_mappings() (+30 more)

### Community 65 - "test_credentials.py"
Cohesion: 0.10
Nodes (59): load_credentials(), code_of(), doc(), entry(), load_doc(), test_a_directory_instead_of_a_file_is_refused(), test_a_duplicate_host_inside_one_entry_is_refused(), test_a_fifo_is_not_a_regular_file() (+51 more)

### Community 66 - "test_operations.py"
Cohesion: 0.06
Nodes (33): _ExecutorCostQuery, FakeChanges, FakeQueue, FakeStores, local(), run(), _Sts, test_a_decision_wakes_the_workflow_through_the_dynamodb_job_queue() (+25 more)

### Community 67 - "test_dependency_inventory.py"
Cohesion: 0.08
Nodes (61): inventory_repository_tree(), _bytes(), _codes(), _config(), _dump(), _excluded(), inventory_dependency_files(), _lock() (+53 more)

### Community 68 - "test_baseline_reader.py"
Cohesion: 0.08
Nodes (59): blob_bytes(), git(), reader_rig(), ReaderRig, add_member(), run(), copy_all(), run() (+51 more)

### Community 69 - "AttemptStatus"
Cohesion: 0.09
Nodes (44): AttemptStatus, _patch_baseline_files(), _java_rig(), test_a_maven_project_discovers_and_prepares_its_bundle_without_any_task_option(), test_an_unsupported_java_project_is_blocked_before_any_agent_work(), _node_rig(), _plan(), _sandbox_commands() (+36 more)

### Community 70 - "test_intake_resolution.py"
Cohesion: 0.07
Nodes (37): annotations(), live_resolver(), mappings_of(), repo_state(), ScriptedAccess, selected(), mapping_item(), live_coordinator() (+29 more)

### Community 71 - "run_issue.py"
Cohesion: 0.06
Nodes (41): build_event(), check_story(), serialize(), docker_ready(), draft_pr_lines(), final_lines(), monitor(), Plan (+33 more)

### Community 72 - "usage_store.py"
Cohesion: 0.06
Nodes (32): AttemptPointers, DynamoChangeUnitOfWork, decode_decimal(), encode_decimal(), _AlreadyRecorded, _AttemptInfo, _bool(), _cost_text() (+24 more)

### Community 73 - "operations.py"
Cohesion: 0.05
Nodes (27): 2.3 Configuration loading, 2. Composition, 6.3 Approvals, Bedrock through Floci (local only): provider `bedrock-floci`, _actor(), add_parsers(), _approver(), ApproverIdentityError (+19 more)

### Community 74 - "node.py"
Cohesion: 0.07
Nodes (33): decode_inputs(), encode_inputs(), _names(), NodeDependencyToolchain, NodePreparer, NodeProjectFiles, CategorizedDependencies, NodeLock (+25 more)

### Community 75 - "StoryContext"
Cohesion: 0.07
Nodes (45): 7.4.7 Tests are opt-in, Do the role and description reach the agent?, MultiRepoBrief, StoryContext, _attachments_text(), _browser_block(), implementation_system(), implementation_task() (+37 more)

### Community 76 - "MetadataVerifier"
Cohesion: 0.06
Nodes (32): attested_files(), _https_fetch(), _is_tls_failure(), MetadataVerifier, published_hashes(), fetcher(), json_page(), test_project_status_is_the_index_answer() (+24 more)

### Community 77 - "stores.py"
Cohesion: 0.06
Nodes (24): ProviderRepositoryState, RepositoryAccessError, _NoToken, GitHubRequestBudgetError, http_date_epoch(), job_grants(), response_message(), _body() (+16 more)

### Community 78 - "release_manifest.py"
Cohesion: 0.06
Nodes (37): docker_client_env(), image_label(), _ImageManifest, JavaReleaseManifest, _load(), load_java_release_manifest(), load_node_release_manifest(), load_release_manifest() (+29 more)

### Community 79 - "sandbox.py"
Cohesion: 0.05
Nodes (22): Execution adapters (2026-12-09), sandbox_run_argv(), SandboxLimits, SandboxManager, ContainerToolchain, sandbox(), box(), _docker() (+14 more)

### Community 80 - "browser_tools.py"
Cohesion: 0.07
Nodes (42): 15. Slice 3: agent tools, Story targets and worker wiring (implemented), 7. Agent tools (smallest surface), allowed_origins(), build_browser_tools(), browser_click(), browser_console(), render(), lines() (+34 more)

### Community 81 - "test_browser_e2e_offline.py"
Cohesion: 0.08
Nodes (37): credentials_file(), anthropic_over_fake_http(), image_sha(), passwords(), RealPlanner, scope_of(), status(), store() (+29 more)

### Community 82 - "DynamoSqsJobQueue"
Cohesion: 0.09
Nodes (13): _code(), _Duplicate, DynamoSqsJobQueue, _ids(), _job_id(), _owned_by(), _seconds_until(), _Stale (+5 more)

### Community 83 - "Settings"
Cohesion: 0.05
Nodes (13): Branch names, Configuration (environment contract), Local only: not settings, Repository mapping and the GitHub token, Settings you set, open_change_service(), _create_checkout_storage_parent(), _local_endpoint() (+5 more)

### Community 84 - "test_lambda_package.py"
Cohesion: 0.07
Nodes (37): application_files(), archive_contents(), build_package(), check_no_secret_names(), collect_site_files(), _install_dependencies(), main(), module_closure() (+29 more)

### Community 85 - "ChangeConflictError"
Cohesion: 0.08
Nodes (46): 5.1 Unit of work, ChangeConflictError, ConcurrentModificationError, _attempt_refused(), failure(), count_calls(), item(), test_100_items_commit_and_the_101st_is_refused_before_any_call() (+38 more)

### Community 86 - "test_reference_hosts.py"
Cohesion: 0.07
Nodes (38): find_secrets(), SecretFinding, host_allowed(), _hosts(), load_reference_sources(), normalize_host(), ReferenceSources, url_refusal() (+30 more)

### Community 87 - "test_java_dependency_bundle_docker.py"
Cohesion: 0.07
Nodes (30): decode_inputs(), encode_inputs(), MavenDependencyToolchain, MavenPreparer, MavenProjectFiles, _listing(), _ok(), prepared() (+22 more)

### Community 88 - "test_lambda_handler.py"
Cohesion: 0.12
Nodes (46): http_api_event(), headers(), call(), error_code(), _Exploding, _malformed(), _NoEncode, test_a_re_serialised_body_fails_the_signature() (+38 more)

### Community 89 - "DynamoUnitOfWork"
Cohesion: 0.06
Nodes (17): 4.1 Tables, 4.2 Index usage, 4.4 Conditional writes, `row_version` and transactions, 4.5 Idempotency guards, 4.6 Transactional outbox, 4.8 TTL and retention, 4. Persistence, _and() (+9 more)

### Community 90 - "DynamoMultiRepoStore"
Cohesion: 0.11
Nodes (27): parent(), _child_values(), DynamoMultiRepoStore, _in(), _Refused, all_items(), child(), count_calls() (+19 more)

### Community 91 - "test_change_store_dynamo.py"
Cohesion: 0.09
Nodes (35): ServiceAttemptStatus, attempt_at_plan_approval(), calls(), collection(), seed_request(), service(), StepClock, test_a_base_commit_change_is_refused() (+27 more)

### Community 92 - "test_source_coverage.py"
Cohesion: 0.12
Nodes (42): coverage(), delete(), mod(), new(), passing(), run(), plan(), test_a_changed_module_imported_by_a_passing_test_passes() (+34 more)

### Community 93 - "AwsClients"
Cohesion: 0.07
Nodes (29): 15. Known code findings, 8.2 Flows, AWS services (DynamoDB, SQS, S3), ADR-015: DynamoDB, SQS and S3 as the application's persistence, Bedrock through Floci: canary (2026-11-27, owner-approved), Consequences, Context, Decision (+21 more)

### Community 94 - "Worker"
Cohesion: 0.07
Nodes (7): 8.1 State machine, JobQueue, _cancelled_by(), _code(), _lost(), Worker, test_the_dispatcher_relays_on_its_interval_and_sweeps_on_its_own()

### Community 95 - "httpx"
Cohesion: 0.10
Nodes (37): classify(), GitHubRateLimitedError, _int_header(), requests_left(), body(), Clock, http_date(), limited() (+29 more)

### Community 96 - "uuid"
Cohesion: 0.07
Nodes (28): MultiRepoBlockedError, declarations_for(), safe_detail(), later_policy(), _no_sleep(), Hub, repo(), keyword_for() (+20 more)

### Community 97 - "browser/adapter.py"
Cohesion: 0.07
Nodes (15): Credential, CredentialError, CredentialStore, BrowserEvidenceSink, DockerBrowserProvider, LoginAttempts, _origin(), SessionPort (+7 more)

### Community 98 - "SubprocessRunner"
Cohesion: 0.11
Nodes (39): SubprocessRunner, _docker_run(), inspect(), _java_sandbox(), mounts(), networks(), _node_sandbox(), test_a_browser_failure_leaves_nothing_of_either_runtime_behind() (+31 more)

### Community 99 - "delivered"
Cohesion: 0.09
Nodes (41): delivered(), paused_at_final(), test_a_blocked_revision_leaves_the_pull_request_untouched_and_spends_no_repair(), test_a_closed_or_merged_pull_request_is_refused(), test_a_comment_whose_author_differs_from_the_signed_event_is_refused(), test_a_crash_after_the_attempt_started_resumes_it_and_never_starts_another(), test_a_dead_job_after_the_attempt_started_ends_and_reports_it(), test_a_deleted_or_invisible_comment_is_refused() (+33 more)

### Community 100 - "pytest"
Cohesion: 0.10
Nodes (43): discover_repository_dependencies(), discover_dependencies_from_files(), Colour, test_decimals_are_plain_strings(), test_json_documents_over_300_kb_are_refused_with_a_domain_error(), test_json_is_compact_and_keeps_key_order_and_unicode(), test_malformed_timestamps_are_corrupt(), test_naive_timestamps_are_refused() (+35 more)

### Community 101 - "jira/errors.py"
Cohesion: 0.08
Nodes (17): run(), JiraAuthenticationError, JiraIntegrationError, JiraInvalidIssueReferenceError, JiraIssueNotFoundError, JiraPermissionError, JiraRateLimitError, JiraResponseError (+9 more)

### Community 102 - "test_pipeline_floci.py"
Cohesion: 0.08
Nodes (28): docker(), all_s3_objects(), assert_token_never_stored(), change_items(), child_implementation_script(), depth(), _fresh_cli_settings(), refused_at_intake() (+20 more)

### Community 103 - "test_review_fixes.py"
Cohesion: 0.08
Nodes (37): _body_length(), parse_request(), artifacts(), big(), Captures, chunk(), crafted_png(), evidence_records() (+29 more)

### Community 104 - "table.py"
Cohesion: 0.07
Nodes (14): Classified, classify(), _classify_cancellation(), resolve_failure(), RetryPolicy, terminal_error(), transport_error(), deserialize_item() (+6 more)

### Community 105 - "test_maven_dependency_preparer.py"
Cohesion: 0.10
Nodes (37): project_request(), project_request(), classify_maven_failure(), maven_settings_xml(), mounts(), FakeDocker, preparer(), test_a_cached_bundle_is_reused() (+29 more)

### Community 106 - "workflow.py"
Cohesion: 0.07
Nodes (23): tool(), AgentPhase, build_fallback_model(), FakeSandbox, FakeSandboxes, StaticProfiles, answer(), down() (+15 more)

### Community 107 - "test_reference_search.py"
Cohesion: 0.08
Nodes (28): Multi-repository, research and cost guards (2026-11-26), Documentation research (harness side), build_search_tool(), ReferenceSearcher, SearchHit, SearchResult, build_reference_tools(), AnthropicDocumentSearch (+20 more)

### Community 108 - "ImplementationPlan"
Cohesion: 0.06
Nodes (24): 4.7 Checkpoints and S3 offload, 9.1 Options, 9.2 DynamoDBSaver facts (source at tag 1.3.0), 9.3 Verified on Floci (2026-11-27, scratch venv, no project files changed), 9.4 Configuration (approved), 9. LangGraph checkpointer, Compatibility test, AgentRunUsage (+16 more)

### Community 109 - "usage.py"
Cohesion: 0.08
Nodes (20): 6.6 Cost ledger and budget, Capture, Persistence and idempotency, Runaway-cost guards (any model), BudgetExceededError, BudgetGuard, extract_usage(), _int() (+12 more)

### Community 110 - "fake_github.py"
Cohesion: 0.09
Nodes (27): DeliveryOutcome, pat_auth(), commit(), PublishRig, test_a_branch_of_any_format_is_delivered_retried_and_revised(), commits(), settings(), test_an_invalid_identity_email_is_refused_without_echoing_it() (+19 more)

### Community 111 - "ValidationReport"
Cohesion: 0.08
Nodes (31): _check_detail(), error_head(), _failed_commands(), failing_tests(), failure_fingerprint(), is_actionable(), _names(), no_progress() (+23 more)

### Community 112 - "test_story_and_reporting.py"
Cohesion: 0.07
Nodes (23): 9. Durable Jira reporting, _adf(), _adf_text(), _classify(), CommentStatus, JiraOutcomeReporter, ReportOutcome, _retry_after() (+15 more)

### Community 113 - "DependencyFailureCode"
Cohesion: 0.10
Nodes (41): Container lifecycle, Dynamic dependency provisioning, Failure codes, Flow, Opaque manifests, Packages that cannot be obtained, Supply chain, When it runs (+33 more)

### Community 114 - "workspaces/errors.py"
Cohesion: 0.07
Nodes (23): InvalidChangeError, ProtectedPathError, UnsafePathError, UnsupportedEntryError, WorkspaceError, WorkspaceExistsError, WorkspaceNotFoundError, _chmod_dir_nofollow() (+15 more)

### Community 115 - "ArtifactService"
Cohesion: 0.14
Nodes (34): ArtifactService, png_of_size(), artifacts(), att(), collector(), issue(), limits(), manifest() (+26 more)

### Community 116 - "test_node_image.py"
Cohesion: 0.08
Nodes (34): _dockerfile(), _fresh_manifest_cache(), _inspect(), _manifests(), Probe, _prod(), _s(), _start() (+26 more)

### Community 117 - "test_pytest_env.py"
Cohesion: 0.10
Nodes (30): _bundled_plugins(), _pytest11(), pytest_env(), _release(), _repository_mentions(), install(), addopts(), async_project() (+22 more)

### Community 118 - "test_llm_provider.py"
Cohesion: 0.09
Nodes (33): require_worker_environment(), _build(), build_chat_model(), _floci_bedrock(), bedrock(), floci_bedrock(), s(), test_an_empty_bedrock_endpoint_means_real_bedrock() (+25 more)

### Community 119 - "make_client"
Cohesion: 0.09
Nodes (30): make_client(), _get(), test_backoff_is_capped(), test_connection_error_retried_then_unavailable(), test_logs_never_contain_secrets(), test_malformed_json(), test_non_json_content_type_rejected(), test_non_object_json_rejected() (+22 more)

### Community 120 - "argparse"
Cohesion: 0.09
Nodes (21): main(), DotenvFile, empty_is_unset_keys(), Entry, _env_name(), EnvFileError, forbidden_when_deployed(), _markers() (+13 more)

### Community 121 - "test_result_capture.py"
Cohesion: 0.10
Nodes (41): extract_frame(), output(), _remove_frames(), _strip_partial_header(), node_hash(), _base(), _focus(), _node() (+33 more)

### Community 122 - "test_dependency_selection.py"
Cohesion: 0.11
Nodes (42): discover(), _names(), _refused(), test_a_conflict_between_requirements_and_pyproject_groups_surfaces(), test_a_dependency_bearing_or_unparseable_setup_cfg_alone_blocks(), test_a_dev_only_requirements_file_keeps_the_pyproject_selection(), test_a_hostile_setup_cfg_line_is_parsed_in_linear_time(), test_a_huge_dotted_key_is_refused_quickly() (+34 more)

### Community 123 - "JiraIssue"
Cohesion: 0.09
Nodes (17): JiraAttachment, JiraComment, JiraCommentList, JiraCustomField, JiraIssue, JiraProject, JiraRichText, JiraUser (+9 more)

### Community 124 - "test_queue_stubbed.py"
Cohesion: 0.14
Nodes (38): serialize_item(), claimed(), _client(), condition_failed(), FixedClock, job_item(), message(), receive() (+30 more)

### Community 125 - "ARCHITECTURE-DECISIONS.md"
Cohesion: 0.20
Nodes (3): ADR-013: Multi-repository Stories by parent/child fan-out, Decision, Rejected alternatives

### Community 126 - "collections_abc"
Cohesion: 0.08
Nodes (17): _LeaseLost, _ShutdownCancelled, bound_log_context(), get_logger(), body(), _no_sleep(), no_wait_policy(), resolve() (+9 more)

### Community 127 - "browser/runner.py"
Cohesion: 0.07
Nodes (19): _changes_state(), _error(), _fixed_point(), _handle(), _key_names(), _line(), log(), main() (+11 more)

### Community 128 - "MemoryChangeStore"
Cohesion: 0.06
Nodes (13): MemoryChangeStore, MemoryChangeUow, _State, assigned(), LosingRaces, lost(), Sleeps, test_a_lost_race_reruns_start_attempt_in_a_new_unit_of_work() (+5 more)

### Community 129 - "test_java_coverage.py"
Cohesion: 0.11
Nodes (32): classify(), evaluate(), JavaEvidence, _listed(), mentions(), needs_test_sources(), _paths(), _record() (+24 more)

### Community 130 - "aws_lambda_function.webhook"
Cohesion: 0.09
Nodes (43): aws_apigatewayv2_api.webhook, aws_apigatewayv2_integration.webhook, aws_apigatewayv2_route.jira, aws_apigatewayv2_stage.default, aws_cloudwatch_log_group.function, aws_iam_role_policy.webhook, aws_iam_role_policy.webhook_secret, aws_iam_role.webhook (+35 more)

### Community 131 - "costs/report.py"
Cohesion: 0.08
Nodes (20): CostQuery, CostRow, _line(), session_summary(), task_report(), Totals, totals(), CostReporter (+12 more)

### Community 132 - "test_revision_slots.py"
Cohesion: 0.11
Nodes (33): before_start(), _overlapped(), _set(), test_a_change_before_the_agent_starts_runs_no_model_and_spends_no_slot(), test_a_crash_before_the_record_names_its_attempt_adopts_that_attempt(), test_a_dead_job_before_the_agent_releases_the_reservation_once(), test_a_duplicate_job_of_a_refused_revision_changes_nothing(), test_a_failed_attempt_whose_report_was_lost_is_reported_on_resume() (+25 more)

### Community 133 - "test_slice4_config.py"
Cohesion: 0.10
Nodes (29): build_browser_provider(), settings(), test_a_deployment_that_configured_no_browser_image_starts_without_a_browser(), test_an_issue_without_a_website_never_needs_the_browser_image(), test_the_browser_is_on_by_default(), clean_environment(), settings(), test_a_credentials_file_with_wrong_permissions_stops_start_up() (+21 more)

### Community 134 - "targets.py"
Cohesion: 0.11
Nodes (38): BrowserTarget, extract_targets(), _label_before(), Outcome, _rank(), _redacted(), RejectedUrl, Rejection (+30 more)

### Community 135 - "FakeGitHub"
Cohesion: 0.11
Nodes (4): Request, FakeGitHub, _connect(), _timeout()

### Community 136 - "test_result_capture_fix_wave2.py"
Cohesion: 0.12
Nodes (35): id_hashes(), _baseline(), _collect(), _extract(), _partial(), test_a_baseline_with_collection_errors_keeps_the_files_that_collected(), test_a_change_that_repairs_a_collection_error_passes(), test_a_changed_plugin_file_or_an_incomplete_plugin_list_forces_the_check() (+27 more)

### Community 137 - "test_browser_release.py"
Cohesion: 0.12
Nodes (31): 19. Browser image release identity (implemented; the manifest `release/browser-image.json` is committed), _browser_image(), browser_in_use(), _browser_manifest(), _release_enforced(), require_browser_image(), _require_browser_reference(), BrowserReleaseManifest (+23 more)

### Community 138 - "test_jira_webhook_simulator.py"
Cohesion: 0.10
Nodes (26): describe_response(), fetch_issue(), main(), printable(), RefusedError, require_loopback(), signature(), _issue() (+18 more)

### Community 139 - "mapper.py"
Cohesion: 0.10
Nodes (34): _full_jitter(), _custom_field(), _internal_note(), _is_option(), map_attachments(), map_comment(), map_issue(), map_project() (+26 more)

### Community 140 - "org.junit.jupiter.api.Test"
Cohesion: 0.06
Nodes (14): Calculator, CalculatorTest, Calculator, CalculatorTest, Calculator, CalculatorTest, Calculator, CalculatorTest (+6 more)

### Community 141 - "subprocess"
Cohesion: 0.07
Nodes (25): docker(), main(), _docker(), docker_ready(), runtime_image(), _requirements(), _index_reachable(), _ok() (+17 more)

### Community 142 - "FakeDriver"
Cohesion: 0.14
Nodes (26): FakeDriver, one(), req(), run(), test_bad_arguments(), test_bad_ids_are_invalid_request_with_null_id(), test_close_ends_the_loop_and_later_requests_are_not_answered(), test_driver_errors_keep_their_code() (+18 more)

### Community 143 - "test_proxy.py"
Cohesion: 0.12
Nodes (27): fetch(), get(), make_proxy(), ok(), start_server(), test_a_connect_timeout_is_a_502_not_a_hang(), test_a_long_one_way_download_is_not_cut_by_the_quiet_client_side(), test_a_name_that_resolves_to_infrastructure_is_refused() (+19 more)

### Community 144 - "test_worker.py"
Cohesion: 0.09
Nodes (28): _dead(), job(), _ok(), _retry(), _RetryAfter, _slow(), test_a_claimed_job_is_logged_with_its_attempt_and_never_its_payload(), test_a_jira_rate_limit_carries_its_retry_after_into_the_queue() (+20 more)

### Community 145 - "lambda_handler.py"
Cohesion: 0.09
Nodes (18): 12.2 Cross-field rules (`core/config.py:343-453`), 2.1 Webhook Lambda (`ingress`), configure_logging(), error_body(), result_body(), _event_parts(), _headers(), _method() (+10 more)

### Community 146 - "DurableJiraReporter"
Cohesion: 0.07
Nodes (5): 5.7 Dead hooks and maintenance, DurableJiraReporter, JiraReportStore, _Missing, ReportClaim

### Community 147 - "os"
Cohesion: 0.07
Nodes (20): _exact(), wrapper(), _has_exact_case(), _docker(), docker_ready(), DirectoryBaseline, base(), test_a_fifo_in_a_tree_never_blocks_a_read_or_a_write() (+12 more)

### Community 148 - "test_collector.py"
Cohesion: 0.13
Nodes (24): artifacts(), _att(), _Broken, _collector(), _issue(), _Reader, scope(), test_a_blob_that_cannot_be_fetched_again_is_reported_not_retried_forever() (+16 more)

### Community 149 - "PriceTable"
Cohesion: 0.09
Nodes (16): bedrock_base_model(), CallCost, _from_doc(), ModelPricing, PriceTable, Rates, _rates(), TokenUsage (+8 more)

### Community 150 - "require_execution_image"
Cohesion: 0.08
Nodes (25): require_execution_image(), _require_python_image_state(), image_identity_state(), Docker, _settings(), test_a_different_image_id_is_a_mismatch(), test_a_digest_reference_must_be_among_the_local_image_repo_digests(), test_a_matching_image_id_is_verified_by_inspecting_the_id_itself() (+17 more)

### Community 151 - "config.py"
Cohesion: 0.09
Nodes (16): _host(), _parse(), _ports(), _text(), canonical_host(), endpoint_denials(), is_private(), parse_ip() (+8 more)

### Community 152 - "aws_local_test.py"
Cohesion: 0.11
Nodes (18): check(), check_instance(), check_resources(), check_sandbox(), check_webhook_to_worker(), post(), check_worker(), Instance (+10 more)

### Community 153 - "test_makefile.py"
Cohesion: 0.13
Nodes (30): _cli(), _parsed(), _phony(), _recipe(), _repo_make(), _targets(), test_acceptance_cleans_up_on_any_exit(), test_approval_key_prints_a_new_key_and_writes_nothing() (+22 more)

### Community 154 - "safety.py"
Cohesion: 0.12
Nodes (25): AcceptanceError, GitInfo, credentials_are_dummy(), _git(), inspect_safety(), _load(), _place(), _primary() (+17 more)

### Community 155 - "unit/test_composition.py"
Cohesion: 0.09
Nodes (19): describe(), floci_settings(), stub_tables(), test_a_failing_workspace_reaper_does_not_abort_worker_startup(), test_intake_builds_the_dynamodb_webhook_repository_and_no_sqs_or_s3_client(), test_startup_warns_when_automatic_mode_cannot_approve_final(), test_the_jira_reader_fetches_the_task_options_field_when_configured(), test_the_resume_handler_reports_through_the_cleanup_step_and_knows_the_coordinator() (+11 more)

### Community 156 - "test_costs.py"
Cohesion: 0.12
Nodes (22): AcceptingStore, anthropic_message(), _error_response(), handler(), MemoryQuery, MemoryStore, result(), _scenario() (+14 more)

### Community 157 - "Architecture decisions (owner-approved 2026-11-25)"
Cohesion: 0.05
Nodes (37): Architecture (fixed), Browser targets, Code graph, Engineering, Security invariants, Amendments (2026-11-25, owner-approved), Architecture decisions (owner-approved 2026-11-25), Execution sandbox acceptance (2026-12-09) (+29 more)

### Community 158 - "InMemoryWebhookRepository"
Cohesion: 0.09
Nodes (30): 1.1 Package tree, 1.2 Entry points, 1. Repository and module architecture, ADR-016: Native Lambda webhook ingress behind an API Gateway HTTP API, Consequences, Context, Decision, Rejected alternatives (+22 more)

### Community 159 - "test_execution_release_candidate.py"
Cohesion: 0.12
Nodes (25): _browser_runtime(), build_candidate(), CandidateError, _inspect(), main(), _run_chrome(), browser_docker(), docker() (+17 more)

### Community 160 - "test_stored_target.py"
Cohesion: 0.10
Nodes (20): StoredArtifact, ArtifactIntegrityError, WorkflowError, test_a_permanently_unreadable_failure_detail_falls_back_to_a_minimal_report(), corrupt(), RefusingPublisher, run(), test_a_branch_pushed_by_an_earlier_delivery_run_is_still_named() (+12 more)

### Community 161 - "test_portable_paths.py"
Cohesion: 0.12
Nodes (29): find_repository_root(), checkout(), make_checkout(), notes(), settings(), test_a_dangling_var_symlink_is_not_replaced(), test_a_fresh_clone_gets_a_private_var_and_a_usable_workspace_root(), test_a_relative_root_reaching_the_check_is_still_refused() (+21 more)

### Community 162 - "test_proxy_ready_gate.py"
Cohesion: 0.13
Nodes (19): BrowserProxy, HostAddresses, main(), fake_dns(), make(), failing(), started(), test_a_failing_lookup_keeps_the_proxy_refusing() (+11 more)

### Community 163 - "json_response"
Cohesion: 0.15
Nodes (30): comment_payload(), comments_page(), json_response(), user(), _reader(), test_bad_comment_page_shape(), test_comment_total_cap_marks_truncation(), handler() (+22 more)

### Community 164 - "validate"
Cohesion: 0.16
Nodes (28): validate(), _hiding(), test_a_change_that_repairs_a_baseline_collection_error_passes(), answer(), test_a_hook_added_to_a_helper_module_is_compared_with_the_baseline(), test_a_module_named_in_pytest_plugins_is_compared_with_the_baseline(), test_a_plain_source_change_still_needs_no_baseline(), _cmd() (+20 more)

### Community 165 - "score.py"
Cohesion: 0.13
Nodes (24): _junit(), _terraform(), GateSpec, blocked(), Case, _file_of(), _junit_gate(), parse_junit() (+16 more)

### Community 166 - "CommentJira"
Cohesion: 0.13
Nodes (24): marker(), report_text(), CommentJira, Rig, test_a_200_posts_once_with_the_marker_and_settles_posted(), test_a_429_waits_retry_after_then_posts_after_checking_for_the_marker(), test_a_comment_by_someone_else_carrying_the_marker_does_not_suppress_the_report(), test_a_failed_lookup_never_posts_blindly() (+16 more)

### Community 167 - "test_execution_image.py"
Cohesion: 0.11
Nodes (24): _dockerfile(), FakeDocker, LabelledDocker, launcher_protocol(), _run(), test_an_image_built_before_the_result_protocol_is_outdated_and_rebuilt(), test_an_image_with_the_current_protocol_is_present_and_not_rebuilt(), test_build_context_is_only_dockerfile_and_requirements() (+16 more)

### Community 168 - "test_java_checks_docker.py"
Cohesion: 0.19
Nodes (28): _aica(), aica_before(), _check(), _codes(), _command(), _docker(), docker_ready(), _exec() (+20 more)

### Community 169 - "asyncio"
Cohesion: 0.11
Nodes (15): StdinProcessRunner, assert_hardened(), Box, box(), _docker(), docker_ready(), inspect(), make() (+7 more)

### Community 170 - "aws/outputs.tf"
Cohesion: 0.10
Nodes (32): aws_cloudwatch_log_group.worker, aws_cloudwatch_metric_alarm.jobs_dlq, aws_dynamodb_table.this, aws_iam_role_policy.worker, aws_s3_bucket_lifecycle_configuration.this, aws_s3_bucket_public_access_block.this, aws_s3_bucket_server_side_encryption_configuration.this, aws_s3_bucket.this (+24 more)

### Community 171 - "DestinationPolicy"
Cohesion: 0.10
Nodes (19): _browser_policy(), DestinationPolicy, _embedded_ipv4(), _policy(), test_an_owner_denied_host_also_denies_its_subdomains_and_cidrs_are_honoured(), test_the_host_addresses_the_runtime_gives_the_container_are_collected(), test_acca_endpoints_add_their_names_ports_and_addresses(), test_application_ports_are_allowed() (+11 more)

### Community 172 - "DynamoRevisionStore"
Cohesion: 0.11
Nodes (19): DynamoRevisionStore, _refused(), _Refused, _slot_taken(), _SlotRefused, _SlotTaken, items(), record() (+11 more)

### Community 173 - "browser_proxy.py"
Cohesion: 0.09
Nodes (13): _close(), close_response_head(), default_gateways(), _Flow, forward_head(), is_upgrade(), log(), _pipe() (+5 more)

### Community 174 - "test_resolver_tls.py"
Cohesion: 0.13
Nodes (25): classify_resolver_failure(), ca_file(), _env(), FakeDocker, _mounts(), _pem_certificate(), _preparer(), _req() (+17 more)

### Community 175 - "test_settings.py"
Cohesion: 0.13
Nodes (28): s(), test_a_deployed_worker_or_cli_loads_without_the_webhook_keys(), test_a_shells_aws_variables_never_configure_the_application(), test_aws_defaults_name_the_local_resources(), test_aws_resource_names_are_validated(), test_configured_github_outside_development_and_test_requires_a_manual_final_gate(), test_cost_settings_are_read_from_the_environment(), test_cost_settings_default_to_the_documented_values() (+20 more)

### Community 176 - "pipeline.py"
Cohesion: 0.13
Nodes (19): AcceptanceCommandError, CommandResult, _block(), _cases(), CommandRunner, _commands(), _configured(), _ensure_work() (+11 more)

### Community 177 - "shutil"
Cohesion: 0.13
Nodes (20): gh_check(), _empty_directory(), _delete_bucket(), _delete_queues(), _delete_tables(), _describe(), _queue_attributes(), _run() (+12 more)

### Community 178 - "test_blocked_validation.py"
Cohesion: 0.14
Nodes (20): assert_blocked_without_delivery(), bad(), FailingAfterImplementation, implement(), kinds(), on_test(), rig_with(), run() (+12 more)

### Community 179 - "test_graphify_hook.py"
Cohesion: 0.20
Nodes (22): repo(), Repo, runs(), test_added_renamed_and_deleted_files_are_reflected(), test_check_fails_when_graphify_fails(), test_check_passes_when_fresh_and_fails_when_stale(), test_commit_all_flag_includes_the_refreshed_graph(), test_commit_without_source_changes_does_not_rebuild() (+14 more)

### Community 180 - "Any"
Cohesion: 0.11
Nodes (14): Future worker deployment (proposed, not implemented), GeneratedOutput, Reporter, Runtime, SandboxStarter, test_a_symlinked_target_still_fails_closed(), test_a_target_the_baseline_tracks_is_walked(), test_a_target_without_a_pom_beside_it_and_other_families_are_walked() (+6 more)

### Community 181 - "test_checkpointer.py"
Cohesion: 0.09
Nodes (14): checkpoint_serde(), checkpoint_ttl_seconds(), dynamodb_checkpointer(), use_checkpoint_serde(), _build(), _plan(), RecordingSaver, test_a_checkpoint_with_an_implementation_plan_round_trips_without_a_warning() (+6 more)

### Community 182 - "PlaywrightDriver"
Cohesion: 0.12
Nodes (4): PlaywrightDriver, RunnerError, test_a_header_value_is_reduced_to_a_plain_code(), test_the_proxy_refusal_headers_become_clear_errors()

### Community 183 - "acca_pytest_launcher.py"
Cohesion: 0.09
Nodes (13): encode_frame(), _fail(), _final(), id_hash(), id_key(), ids_digest(), _inside(), main() (+5 more)

### Community 184 - "test_pipeline.py"
Cohesion: 0.15
Nodes (18): checkbox_state(), document_hashes(), h2_status(), owner_authorization(), test_a_marked_checkbox_is_still_not_granted_by_the_pipeline(), test_a_passing_report_does_not_authorize_anthropic_github_aws_or_h2(), FakeRunner, git_info() (+10 more)

### Community 185 - "test_checkpointer_dynamo.py"
Cohesion: 0.12
Nodes (11): _blob_graph(), BlobState, _config(), env(), Env, _payload(), test_checkpoints_expire_after_the_configured_retention(), test_floci_enforces_the_dynamodb_item_size_limit() (+3 more)

### Community 186 - "test_jira_attachments.py"
Cohesion: 0.10
Nodes (15): BasicAuthenticator, _att(), _raw(), _reader(), test_attachment_metadata_is_kept_and_urls_are_dropped(), test_download_errors_map_to_jira_errors(), test_download_refuses_a_non_numeric_id_before_any_request(), test_download_timeouts_are_retried_then_raised_as_retryable() (+7 more)

### Community 187 - "world.py"
Cohesion: 0.11
Nodes (19): Resources, KillOnFirstCall, main(), rig(), build_world(), dump(), implementation_script(), install() (+11 more)

### Community 188 - "test_env_scripts.py"
Cohesion: 0.23
Nodes (25): assert_no_values(), files(), run(), test_a_file_that_is_not_utf8_is_reported_by_path_only(), test_an_advanced_setting_is_known_and_survives_a_sync(), test_an_empty_required_key_counts_as_missing(), test_an_unclosed_quote_never_turns_value_lines_into_key_names(), test_apply_backs_up_and_rewrites_with_the_example_comments() (+17 more)

### Community 189 - "graphify-validation.yml"
Cohesion: 0.08
Nodes (30): concurrency, cancel-in-progress, group, if, runs-on, steps, timeout-minutes, jobs (+22 more)

### Community 190 - "test_local_status.py"
Cohesion: 0.16
Nodes (20): main(), _client(), _default_queue_name(), _missing(), _outbox_client(), _queue_stub(), _queue_with(), _Stub (+12 more)

### Community 191 - "test_release_enforcement.py"
Cohesion: 0.19
Nodes (19): ReleaseManifest, _fresh_manifest_cache(), _manifest(), _no_manifest(), Probe, _prod(), _start(), test_a_local_image_that_is_not_the_approved_artifact_is_refused() (+11 more)

### Community 192 - "test_workflow_browser.py"
Cohesion: 0.18
Nodes (23): FakeProvider, rig_for(), status(), test_a_browser_that_cannot_start_also_hides_the_credential_references(), test_a_browser_that_cannot_start_does_not_fail_the_attempt(), test_a_labelled_target_gets_one_fresh_session_per_phase_run(), test_a_phase_timeout_still_closes_the_session(), test_a_story_without_a_website_never_starts_a_browser() (+15 more)

### Community 193 - "test_delivery_without_tests.py"
Cohesion: 0.19
Nodes (25): check(), compiled(), compiler(), manifest_of(), refusals(), test_a_body_over_the_size_limit_is_still_rejected(), test_a_changed_test_file_fails_before_anything_runs(), test_a_compile_that_cannot_run_is_blocked_not_passed() (+17 more)

### Community 194 - "StoryAttachment"
Cohesion: 0.08
Nodes (8): Revision slots (2026-12-08), Review revisions (ADR-022), _is_bad_request(), _is_request_too_large(), _log_attachments_sent(), _without(), StoryAttachment, BrowserPort

### Community 195 - "test_agent_integration.py"
Cohesion: 0.10
Nodes (16): story(), test_a_multi_repository_run_is_told_what_the_other_repositories_are_for(), test_a_single_repository_run_is_told_what_its_repository_is_for(), test_nothing_is_added_without_a_mapping(), build(), captured(), _Session, settings() (+8 more)

### Community 196 - "test_delivery_evidence.py"
Cohesion: 0.18
Nodes (23): honest(), automatic(), awaiting_final(), kinds(), _legacy(), on_test(), _other_attempt(), _other_changeset() (+15 more)

### Community 197 - "test_repair_cycles.py"
Cohesion: 0.18
Nodes (21): assert_not_delivered(), automatic(), bad(), kinds(), run(), test_a_change_that_passes_first_time_spends_no_repair_cycle(), test_a_failed_run_still_records_its_usage(), implement() (+13 more)

### Community 198 - "test_delivery_eligibility.py"
Cohesion: 0.21
Nodes (24): _evidence(), passed(), baseline(), refusals(), _runner(), test_a_blocked_source_coverage_check_is_refused_whatever_the_decision(), test_a_legacy_report_is_refused_first_as_missing_evidence(), test_a_legacy_report_without_evidence_is_never_deliverable() (+16 more)

### Community 199 - "environment"
Cohesion: 0.07
Nodes (29): name, FLOCI_DEFAULT_REGION, FLOCI_SERVICES_DOCKER_NETWORK, FLOCI_SERVICES_UI_BIND_ADDRESS, FLOCI_SERVICES_UI_IMAGE, FLOCI_STORAGE_MODE, FLOCI_STORAGE_PERSISTENT_PATH, FLOCI_STORAGE_SERVICES_DYNAMODB_ITEM_LAYOUT (+21 more)

### Community 200 - "test_artifact_service.py"
Cohesion: 0.11
Nodes (17): ArtifactRedactionError, redact_text(), prepare_for_storage(), _Doc, service(), test_a_fine_grained_pat_is_redacted_from_artifact_text(), test_a_kind_without_a_policy_fails_closed(), test_attachment_bytes_are_stored_verbatim_and_never_decoded() (+9 more)

### Community 201 - ".run_once"
Cohesion: 0.09
Nodes (15): BeatScriptQueue, test_a_dead_hook_gets_the_code_and_a_failing_one_is_listed_again(), refused(), test_a_failing_on_dead_hook_never_escapes(), refused(), test_a_hung_heartbeat_times_out_before_the_lease_runs_out_and_records_nothing(), test_a_job_that_ends_dead_runs_its_kind_on_dead_hook_once(), on_dead() (+7 more)

### Community 202 - "test_dependency_bundle_docker.py"
Cohesion: 0.12
Nodes (17): validate_requests(), _ok(), preparer(), _requirements(), sandbox(), sandbox_without_bundle(), test_projects_with_very_large_index_pages_are_verified(), test_real_bundle_offline_install_cache_and_tamper_rejection() (+9 more)

### Community 203 - "jira.py"
Cohesion: 0.13
Nodes (16): VerificationResult, JiraCloudSignatureVerifier, adf(), sign(), test_altered_body_mismatch(), test_malformed_signature(), test_missing_signature(), test_rejects_short_secret() (+8 more)

### Community 204 - "test_login_runner.py"
Cohesion: 0.11
Nodes (16): granted(), post(), PostRoute, test_a_route_decision_that_raises_is_a_refusal_never_a_hang(), test_a_valid_login_reaches_the_driver_with_the_default_timeout(), test_credentials_are_scrubbed_from_every_output_the_page_can_influence(), test_get_and_head_still_work_while_a_grant_is_open(), test_login_arguments_are_validated_and_errors_never_echo_values() (+8 more)

### Community 205 - "test_node_image_docker.py"
Cohesion: 0.10
Nodes (13): NodeContainerToolchain, check_image_present(), _docker(), docker_ready(), _exec(), sandbox(), test_a_python_image_is_never_taken_for_the_node_image(), test_node_options_are_empty_in_the_sandbox() (+5 more)

### Community 206 - "test_resolver_tls_docker.py"
Cohesion: 0.13
Nodes (15): EgressViaTestNetwork, Index, Pki, _preparer(), RecordingRunner, _request(), _requirements(), _run() (+7 more)

### Community 207 - "test_revision_webhook.py"
Cohesion: 0.19
Nodes (21): comment_payload(), policy(), send(), story_known(), test_a_comment_event_without_its_issue_or_comment_is_refused(), test_a_comment_in_another_project_is_out_of_scope(), test_a_comment_on_a_story_without_a_request_is_ignored(), test_a_malformed_comment_is_refused() (+13 more)

### Community 208 - "browser-image-release.yml"
Cohesion: 0.07
Nodes (28): concurrency, cancel-in-progress, group, defaults, run, BUILDX_NO_DEFAULT_ATTESTATIONS, REFERENCE, jobs (+20 more)

### Community 209 - "node-image-release.yml"
Cohesion: 0.07
Nodes (28): concurrency, cancel-in-progress, group, defaults, run, BUILDX_NO_DEFAULT_ATTESTATIONS, REFERENCE, jobs (+20 more)

### Community 210 - "GateStatus"
Cohesion: 0.18
Nodes (21): decide(), GateStatus, _filled(), _gate(), _replace(), test_a_blocked_mandatory_gate_is_blocked(), test_a_complete_local_pass_is_approved(), test_a_duplicate_gate_is_incomplete() (+13 more)

### Community 211 - "test_webhook_items.py"
Cohesion: 0.11
Nodes (15): new_job(), NewJob, test_indexes_are_sparse(), accepted(), FixedClock, issue_taken(), _no_sleep(), stubbed() (+7 more)

### Community 212 - "frame"
Cohesion: 0.19
Nodes (23): focus(), frame(), _baseline(), _extract(), test_1001_created_tests_and_a_600_character_id_pass(), test_a_baseline_frame_keeps_per_file_counts_ids_and_deselection(), test_a_config_change_that_deselects_more_is_blocked(), test_a_config_change_that_drops_an_unchanged_test_file_is_blocked() (+15 more)

### Community 213 - "Duplex"
Cohesion: 0.08
Nodes (6): Duplex, _ProcessDuplex, Spawner, SubprocessSpawner, test_subprocess_spawner_exchanges_lines_with_a_real_process(), test_no_docker_client_environment_holds_the_token()

### Community 214 - "test_jira_architecture.py"
Cohesion: 0.11
Nodes (16): _imports(), test_application_depends_only_inward(), test_domain_has_no_http_or_web_imports(), test_httpx_is_a_runtime_dependency(), test_no_http_route_exposes_jira_rest(), test_no_http_write_calls_in_jira_integration(), test_the_reporter_only_adds_a_comment(), imports() (+8 more)

### Community 215 - "ReportState"
Cohesion: 0.12
Nodes (10): ReportState, rig(), test_a_permanent_failure_is_recorded_once(), test_a_report_is_stored_before_the_post_and_settles_out_of_the_retry_index(), test_a_stale_claim_is_recovered_once_and_concurrent_claims_get_one_winner(), test_cancel_settles_only_a_pending_report(), test_requeue_refuses_a_cancelled_report(), test_requeue_sends_only_a_permanent_failure_back_to_the_retry_index() (+2 more)

### Community 216 - "body_bytes"
Cohesion: 0.23
Nodes (23): RejectionCode, body_bytes(), payload(), make(), reject_code(), test_content_type_must_be_json(), test_delivery_id_missing_or_malformed_rejected(), test_duplicate_delivery_is_reported_duplicate() (+15 more)

### Community 217 - "s3.py"
Cohesion: 0.12
Nodes (12): _error_code(), list_keys(), put_if_absent(), read_bounded(), S3ObjectExists, S3ObjectMissing, S3ObjectTooLarge, S3Unavailable (+4 more)

### Community 218 - "local_status.py"
Cohesion: 0.13
Nodes (11): app_table_name(), _depths(), floci(), idle(), infra(), job_queue_name(), _outbox(), _outbox_lines() (+3 more)

### Community 219 - "test_boundaries.py"
Cohesion: 0.12
Nodes (17): 10. Local POC demo on Floci, acceptance_criteria(), Story, story_of(), imports(), story(), test_a_story_without_a_url_is_unchanged(), test_the_agent_package_sees_the_browser_only_through_the_port_and_the_url_rules() (+9 more)

### Community 220 - "aws/variables.tf"
Cohesion: 0.16
Nodes (25): aws_instance.worker, data.aws_ssm_parameter.ubuntu, local.worker_environment, module.webhook, var.ami_id, var.app_env, var.associate_public_ip_address, var.aws_region (+17 more)

### Community 221 - "ResolverEgress"
Cohesion: 0.15
Nodes (12): ResolverEgress, main(), test_the_resolver_egress_proxy_is_bounded_in_cpu_swap_and_open_files(), Docker, PsDocker, test_a_missing_network_is_created_internal_and_proxy_failure_fails_closed(), test_an_empty_allow_list_is_rejected(), test_an_existing_routable_network_is_never_used() (+4 more)

### Community 222 - "test_teardown_shield.py"
Cohesion: 0.15
Nodes (12): drain_teardowns(), tear_down(), _teardown_done(), Runtime, Sandboxes, test_a_second_cancellation_cannot_interrupt_the_teardown(), test_a_teardown_cut_off_by_cancellation_can_be_awaited_before_the_loop_closes(), test_both_steps_run_in_order() (+4 more)

### Community 223 - "_env.sh"
Cohesion: 0.15
Nodes (20): ensure_queue(), queue_attribute(), 10-sqs.sh script, 20-s3.sh script, create_table(), ensure_table(), gsi_layout(), 60-dynamodb.sh script (+12 more)

### Community 224 - "browser.py"
Cohesion: 0.13
Nodes (11): StoryBrowserTarget, BrowserProvider, browser_for_phase(), _target_hosts(), _events(), test_a_cleanup_failure_after_the_agent_finished_is_still_closed_and_finished(), test_a_finished_run_logs_started_with_sorted_hosts_then_closed(), test_a_session_that_cannot_start_logs_neither_started_nor_closed() (+3 more)

### Community 225 - "Job"
Cohesion: 0.10
Nodes (12): Job, _correlation_ids(), Tracker, test_a_job_claimed_after_stop_is_given_back_with_its_attempt(), claim(), test_each_job_runs_inside_its_own_job_context(), handler(), test_every_log_line_of_a_job_carries_its_correlation_ids_and_no_secret() (+4 more)

### Community 226 - "GitHubRequestPolicy"
Cohesion: 0.09
Nodes (3): gate_key(), GitHubRequestPolicy, RateLimit

### Community 227 - "test_node_checks_docker.py"
Cohesion: 0.18
Nodes (15): _check(), baseline(), _docker(), docker_ready(), _pkg(), test_a_failing_lint_is_blamed_on_the_change_only_when_the_base_passes(), test_a_js_file_with_jsx_defers_to_the_repository_script(), test_a_jsx_change_is_judged_by_the_repository_lint_script_in_the_sandbox() (+7 more)

### Community 228 - "AI Code Change Agent: Low-Level Design"
Cohesion: 0.08
Nodes (24): 10. Artifact storage, 11.1 Request lifecycle, 11.2 Job lifecycle (`JobStatus`), 11.3 Attempt lifecycle (`AttemptStatus`), 11.4 Durable Jira report lifecycle (`ReportState`), 11. State machines, 12.1 Fields, 12. Configuration reference (+16 more)

### Community 229 - "task_options_rules.py"
Cohesion: 0.14
Nodes (14): add(), paths(), is_java_test_path(), changeset_violations(), is_test_path(), plan_violations(), TaskOptionViolation, test_java_test_place_has_one_definition() (+6 more)

### Community 230 - "Multi-repository issues"
Cohesion: 0.09
Nodes (23): Choosing repositories: Summary keywords, Create a multi-repository issue, Cross-repository contracts, Declaration format, Description annotations (optional), Design, Example 1: one repository, Example 2: two independent repositories (+15 more)

### Community 231 - "test_private_policy.py"
Cohesion: 0.17
Nodes (17): judged(), parse_policy(), policy_for(), test_a_named_host_cannot_move_to_other_private_addresses_during_the_session(), test_a_private_address_the_issue_does_not_name_is_refused(), test_a_target_of_the_issue_may_resolve_to_any_private_form(), test_a_target_that_also_resolves_publicly_may_not_reach_private_addresses(), test_an_http_target_may_upgrade_to_https_but_not_the_reverse() (+9 more)

### Community 232 - "issues.py"
Cohesion: 0.20
Nodes (16): fetch(), comment_page_items(), collect_pages(), Page, _fetcher(), fetch(), test_collects_all_pages(), test_empty_first_page() (+8 more)

### Community 233 - "test_node_command_policy.py"
Cohesion: 0.16
Nodes (17): check(), test_a_java_command_cannot_use_the_network(), test_everything_else_is_refused(), test_other_toolchains_do_not_allow_maven(), test_the_allowed_java_commands(), test_the_java_toolchain_does_not_allow_other_commands(), test_the_kind_must_match_the_rule(), check() (+9 more)

### Community 234 - "doctor.py"
Cohesion: 0.18
Nodes (11): arch_label(), ca_status(), check_docker(), check_uv(), classify_error(), default_run(), find_python(), find_tool() (+3 more)

### Community 235 - "to_rich_text"
Cohesion: 0.24
Nodes (18): to_rich_text(), adf(), _doc(), _p(), _t(), test_depth_limit_does_not_recurse_forever(), test_injection_text_is_plain_data(), test_inline_nodes() (+10 more)

### Community 236 - "test_webhook_ingress_policy.py"
Cohesion: 0.14
Nodes (13): _actions(), _policy(), _statement(), test_dynamodb_grants_exactly_the_intake_actions_on_the_table_only(), test_dynamodb_is_limited_to_the_intake_partitions(), test_every_partition_intake_touches_matches_a_leading_key_prefix(), test_logs_are_limited_to_the_function_log_group(), test_no_other_service_is_granted() (+5 more)

### Community 237 - "test_result_capture_runtime.py"
Cohesion: 0.15
Nodes (16): _pairs(), _stdin(), test_a_baseline_collect_only_request_is_marked_in_the_request(), test_a_captured_test_command_runs_through_the_launcher(), test_a_child_that_never_reads_stdin_does_not_hang_the_runner(), test_an_image_without_the_launcher_fails_closed(), test_capture_changes_nothing_in_the_sandbox_hardening(), test_interpreter_options_before_dash_m_pytest_are_refused_by_the_command_policy() (+8 more)

### Community 238 - "test_verify_cli.py"
Cohesion: 0.21
Nodes (12): hub(), run(), settings(), test_a_missing_or_invalid_pat_fails_without_echoing_it(), test_a_next_page_on_another_host_is_refused(), test_a_transport_failure_is_sanitised(), test_an_unparseable_next_link_is_a_typed_failure_without_a_traceback(), test_json_output_is_one_document_without_the_token() (+4 more)

### Community 239 - "MemoryQueue"
Cohesion: 0.12
Nodes (5): FlakyQueue, MemoryQueue, test_a_dead_hook_cut_off_by_the_maintenance_budget_counts_as_a_failure(), test_shutdown_lets_a_short_job_finish(), test_the_relay_keeps_dispatching_while_jira_reporting_hangs()

### Community 240 - "test_architecture.py"
Cohesion: 0.17
Nodes (14): files(), imports(), test_github_adapters_use_rest_only_and_keep_the_token_out_of_urls_and_processes(), test_github_writes_never_merge_force_or_touch_other_verbs(), test_no_redis_and_no_static_allowlist(), test_nothing_imports_a_sql_driver_orm_or_migration_tool(), test_only_the_anthropic_and_bedrock_providers_exist(), test_sdk_imports_are_confined() (+6 more)

### Community 241 - "test_node_image_release_workflow.py"
Cohesion: 0.14
Nodes (16): _steps(), test_checkout_does_not_keep_the_token(), test_every_third_party_action_is_pinned_to_a_full_commit_sha(), test_exactly_one_published_digest_is_required(), test_it_deploys_nothing_approves_nothing_and_writes_to_no_repository(), test_it_runs_the_existing_harness_unchanged_and_requires_linux(), test_only_the_node_image_is_built_tagged_or_pushed(), test_the_evidence_is_kept_even_when_a_step_fails() (+8 more)

### Community 242 - "test_execution_references.py"
Cohesion: 0.20
Nodes (18): check(), run(), test_a_deleted_module_still_loaded_by_name_is_blocked(), test_a_hidden_assertion_or_an_aliased_block_is_not_evidence(), test_a_launch_inside_a_test_that_cannot_pass_is_not_evidence(), test_a_literal_dynamic_reference_links_the_module(), test_a_load_whose_failure_is_expected_or_swallowed_is_not_evidence(), test_a_test_helper_that_runs_the_command_counts() (+10 more)

### Community 243 - "support/revisions.py"
Cohesion: 0.14
Nodes (3): FakePullRequests, MemoryRevisionStore, RecordingReporter

### Community 244 - "DynamoDB data model, job model and checkpointer"
Cohesion: 0.10
Nodes (21): 10.1 DynamoDB (`docs/services/dynamodb.md` at 2.5.0), 10.2 SQS and S3 (used by the job model and artifact store), 10.3 Bedrock Runtime (`docs/services/bedrock-runtime.md` at 2.5.0), 10.4 Gaps to design and test around, 10. Floci 2.5.0 verification, 11. LLM modes, 12. Where data lives, 13. Cost (+13 more)

### Community 245 - "Local end-to-end run: one real Jira issue, one command"
Cohesion: 0.10
Nodes (21): Approval signing key, Approvals, reports and failed jobs, Command reference, Dry run, then the real run, Duplicates, `.env` settings for a real run, Issue Summary, Jira issues, runs and results (+13 more)

### Community 246 - "ApprovalGate"
Cohesion: 0.22
Nodes (12): ApprovalGate, approve(), status(), test_a_profile_without_the_python_toolchain_blocks_the_attempt(), test_a_rejected_plan_ends_the_workflow(), test_a_thread_index_failure_never_fails_the_phase(), test_a_validation_failure_is_repaired_once_with_feedback(), test_an_operator_rejection_at_the_final_gate_names_that_gate() (+4 more)

### Community 247 - "._check_login_targets"
Cohesion: 0.14
Nodes (7): _cookie_domain_matches(), _host_of(), _LoginGrant, _origin_of(), _origin_path(), _port_of(), _request_target()

### Community 248 - "test_bedrock_proxy.py"
Cohesion: 0.17
Nodes (10): _docker(), _image(), MemoryStore, Proxy, proxy(), read_file(), settings(), test_a_stream_is_translated_into_bedrock_events() (+2 more)

### Community 249 - "browser_app.py"
Cohesion: 0.12
Nodes (3): Handler, _redirect(), Handler

### Community 250 - "task_options.py"
Cohesion: 0.23
Nodes (11): parse_task_options(), TaskOptionError, checkboxes(), issue_with(), test_a_value_that_is_not_an_option_list_is_refused(), test_an_unknown_label_is_a_typed_refusal(), test_free_text_in_the_description_is_never_an_option(), test_missing_null_or_empty_is_no_option_so_no_tests() (+3 more)

### Community 251 - "test_execution_image_release_workflow.py"
Cohesion: 0.15
Nodes (14): _steps(), test_checkout_does_not_keep_the_token(), test_every_third_party_action_is_pinned_to_a_full_commit_sha(), test_exactly_one_published_digest_is_required(), test_it_deploys_nothing_approves_nothing_and_writes_to_no_repository(), test_it_runs_the_existing_harness_unchanged_and_requires_linux(), test_the_evidence_is_kept_even_when_a_step_fails(), test_the_image_is_built_once_and_only_in_the_publish_job() (+6 more)

### Community 252 - "test_linux_sandbox_workflow.py"
Cohesion: 0.10
Nodes (4): test_every_approved_image_is_pulled_by_digest_and_never_built(), test_every_third_party_action_is_pinned_to_a_full_commit_sha(), test_it_runs_on_a_hosted_ubuntu_runner_with_a_timeout(), test_it_touches_no_secret_deployment_or_repository_write_path()

### Community 253 - "worker.tf"
Cohesion: 0.16
Nodes (18): aws_iam_instance_profile.worker, aws_iam_role_policy_attachment.worker_ssm, aws_iam_role.worker, aws_s3_object.source, aws_security_group.worker, aws_vpc_security_group_egress_rule.worker, data.aws_iam_policy_document.assume_ec2, data.aws_partition.current (+10 more)

### Community 254 - "test_sandbox_cleanup.py"
Cohesion: 0.19
Nodes (7): _PlantsEntry, _Raises, test_an_agent_created_link_or_special_file_fails_the_attempt_closed(), test_the_sandbox_and_workspace_are_cleaned_when_the_agent_raises(), test_the_sandbox_and_workspace_are_cleaned_when_the_phase_is_cancelled(), _to_implementation(), _workspaces()

### Community 255 - "check_execution_image.py"
Cohesion: 0.21
Nodes (9): build_argv(), ca_file(), _dotenv_value(), expected_protocol(), image_protocol(), inspect_image(), main(), resolve_image() (+1 more)

### Community 256 - "acceptance/report.py"
Cohesion: 0.23
Nodes (13): GateResult, AcceptanceReport, _actual(), build_report(), _focus(), _gate(), _handoff(), _matrix() (+5 more)

### Community 257 - "publish"
Cohesion: 0.12
Nodes (18): BUILDX_NO_DEFAULT_ATTESTATIONS, REFERENCE, jobs, publish, verify, reference, contents, packages (+10 more)

### Community 258 - "publish"
Cohesion: 0.12
Nodes (18): BUILDX_NO_DEFAULT_ATTESTATIONS, REFERENCE, jobs, publish, verify, reference, contents, packages (+10 more)

### Community 259 - "test_validation_comment_lines.py"
Cohesion: 0.18
Nodes (11): validation_detail(), cmd(), report(), test_a_detail_that_looks_like_a_secret_is_shown_not_withheld(), test_every_blocking_code_has_a_short_hint(), test_failed_blocked_and_skipped_results_have_distinct_labels(), test_nothing_that_did_not_pass_means_no_detail(), test_the_detail_is_bounded_and_says_how_much_was_left_out() (+3 more)

### Community 260 - "python_toolchain.py"
Cohesion: 0.16
Nodes (5): dependency_args(), container_env(), launcher_argv(), PythonContainerToolchain, runs_pytest()

### Community 261 - "test_java_image_docker.py"
Cohesion: 0.20
Nodes (11): _docker(), docker_ready(), _exec(), sandbox(), test_a_python_image_is_never_taken_for_the_java_image(), test_the_container_environment_is_the_toolchain_environment(), test_the_effective_controls_are_recorded_for_the_linux_acceptance_run(), test_the_image_is_the_pinned_runtime_and_declares_its_toolchain() (+3 more)

### Community 262 - "ADR-010: Dynamic dependency provisioning by trusted infrastructure"
Cohesion: 0.12
Nodes (17): ADR-010: Dynamic dependency provisioning by trusted infrastructure, Alternatives, Amendment: manifest discovery (2026-12-04), Behaviour before this ADR (C2), Context, Decision, Hardening and verified behaviour (2026-11-26), Implemented form (+9 more)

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

### Community 268 - "test_settings_docs.py"
Cohesion: 0.22
Nodes (13): configuration_rows(), documented_names(), env_name(), example_blocks(), secret_names(), setting_names(), test_env_example_assigns_a_short_list_of_settings_once_each(), test_env_example_offers_the_optional_settings_commented_out() (+5 more)

### Community 269 - "AI Code Change Agent: High-Level Design"
Cohesion: 0.12
Nodes (16): 10. Known limitations, 11. Deferred decisions (not implemented), 12. Last verified, 1. Purpose, 2. Scope, 3. System overview, 4. System context, 5. Container and runtime architecture (+8 more)

### Community 270 - "Operations runbook: local commands and troubleshooting"
Cohesion: 0.12
Nodes (16): 1. Daily commands, 3. How to read a failed issue, 4. Issue attachments: skipped files and attachment failures, 5. Why the draft PR line can be empty in `run-issue`, 6. Workspace limits and the workspace reaper, 7. Agent loop: repair cycles, budgets and retries, 8. Review revisions (`/revise`, ADR-022), Commit identity (+8 more)

### Community 271 - "S2138: dynamic browser access (architecture)"
Cohesion: 0.12
Nodes (16): 10. Downloads and uploads, 11. Events, 12. Limitations (stated up front), 13. Official documentation checked (and what it changed), 16. Security close-out (read-only browsing and denied host addresses), 18. AWS deployment notes (browser), 1. Goal and non-goals, 20. Combined Python + browser boundary review (policy changes) (+8 more)

### Community 272 - "linux-sandbox-acceptance.yml"
Cohesion: 0.12
Nodes (15): runs-on, timeout-minutes, concurrency, cancel-in-progress, group, defaults, run, jobs (+7 more)

### Community 273 - "test_issue_targets.py"
Cohesion: 0.20
Nodes (9): with_browser_targets(), story(), test_a_documentation_link_in_the_environment_field_is_not_a_target(), test_a_url_in_the_environment_field_is_a_target(), test_an_ordinary_international_name_is_still_accepted(), test_every_issue_type_keeps_its_environment_field(), test_targets_of_both_fields_are_merged_and_deduplicated(), test_the_session_is_opened_for_exactly_the_issues_targets() (+1 more)

### Community 274 - "test_command_policy.py"
Cohesion: 0.26
Nodes (13): check(), test_allowed_commands(), test_bad_cwd(), test_cross_family_executables_are_rejected(), test_cwd_ok(), test_denied_commands(), test_empty_argv(), test_environment_is_allow_listed() (+5 more)

### Community 276 - "steps"
Cohesion: 0.13
Nodes (15): steps, IMAGE_PIN_SOURCE, REQUIRE_DOCKER, env, if, name, run, uses (+7 more)

### Community 277 - "esm/package.json"
Cohesion: 0.15
Nodes (11): yocto-queue, ms, q, dependencies, ms@2.1.3, yocto-queue@1.1.1, ms, name (+3 more)

### Community 279 - "main"
Cohesion: 0.21
Nodes (6): run_acceptance(), main(), _report(), test_a_blocked_report_exits_1(), test_acceptance_without_a_command_exits_2(), test_local_exits_0_only_for_technical_approval()

### Community 280 - "branch.py"
Cohesion: 0.22
Nodes (8): branch_name(), checked_branch_format(), _fill(), is_delivery_branch(), _valid_ref(), valid_default_branch(), test_a_key_too_long_for_the_limit_is_refused(), test_jira_text_that_is_not_an_issue_key_is_never_put_into_a_name()

### Community 281 - "test_a_multi_repository_story_in_manual_mode_completes_its_parent_once"
Cohesion: 0.19
Nodes (9): cli(), run(), test_a_multi_repository_story_in_manual_mode_completes_its_parent_once(), at_final(), b_ended(), both_at_plan(), parent_reported(), status_of() (+1 more)

### Community 282 - "test_crash_recovery.py"
Cohesion: 0.30
Nodes (8): entries(), recover(), root(), run_worker(), test_a_crash_after_publication_is_reused_after_verification(), test_a_crash_before_publication_leaves_nothing_usable(), test_a_crashed_partial_bundle_never_verifies_as_a_cache_entry(), test_two_worker_processes_prepare_the_same_set_concurrently()

### Community 283 - "test_java_prefetch_script_docker.py"
Cohesion: 0.31
Nodes (10): calls(), _ok(), project(), _requirements(), run_script(), test_a_corporate_ca_is_added_to_a_copy_of_the_jdk_trust_store(), test_the_exit_code_is_the_first_failing_mvn_exit_code(), test_the_script_and_probe_are_root_owned_and_not_writable() (+2 more)

### Community 284 - "test_report_attachment_section.py"
Cohesion: 0.33
Nodes (7): _Attachments, _report(), _rig(), test_an_unreadable_manifest_does_not_block_the_report(), test_the_attachment_section_starts_on_its_own_line(), test_the_report_lists_skipped_attachments_and_screenshot_evidence(), test_without_attachments_the_report_has_no_attachment_lines()

### Community 285 - "test_usage_items.py"
Cohesion: 0.22
Nodes (8): _call(), _key(), _no_sleep(), stubbed(), test_a_corrupt_item_names_the_attribute_only(), test_items_round_trip_with_sql_column_limits_and_rounding(), test_keys_still_unprocessed_after_the_retries_fail(), test_unprocessed_keys_are_sent_again()

### Community 286 - "._generate"
Cohesion: 0.15
Nodes (3): _bedrock_error(), _generate(), _generate()

### Community 287 - ".login"
Cohesion: 0.14
Nodes (5): ADR-018: Host-bound browser credentials, a single login POST, screenshots the model can see, browser evidence, Consequences, Context, Decision, 17. Slice 4: credentials, screenshots the model can see, browser evidence (implemented)

### Community 288 - "Ctx"
Cohesion: 0.19
Nodes (6): Ctx, _failing_release(), _refused_start(), start_attempt(), test_a_job_that_dies_between_claim_and_attempt_releases_the_slot(), test_a_refusal_after_the_claim_releases_the_slot()

### Community 289 - "Advanced: the default is fine"
Cohesion: 0.15
Nodes (13): Advanced: the default is fine, Agent loop semantics, Budgets and limits, Common (all processes), GitHub, Jira REST, Lambda webhook intake, Model provider and Deep Agent (+5 more)

### Community 290 - "Getting started: setup and run"
Cohesion: 0.15
Nodes (13): 1. Prerequisites, 2. Install and configure, 3. Local AWS (Floci), images and the webhook Lambda, 4. Jira webhook, 5. Choose repositories (no registration), 6. Run the worker, 7. Create an issue, 8. Operate (+5 more)

### Community 291 - "Code graph (Graphify)"
Cohesion: 0.15
Nodes (12): Changing the Graphify version, CI validation (opt-in), Code graph (Graphify), Commands, Limits, Merge conflicts, Normal use, Required check (administrators) (+4 more)

### Community 292 - "generated_output.py"
Cohesion: 0.28
Nodes (8): output_prefixes(), changed_paths(), without_generated_output(), test_a_deleted_poms_target_is_still_build_output(), test_a_package_named_target_is_a_source_not_build_output(), test_maven_build_output_never_enters_the_changeset(), test_tracked_target_files_and_other_families_are_left_alone(), _tree()

### Community 293 - "redact_sensitive"
Cohesion: 0.19
Nodes (7): redact_sensitive(), _scrub(), test_a_token_in_any_logged_value_is_masked(), test_emits_json_without_secret(), test_every_sensitive_key_family_is_redacted(), test_github_token_and_authorization_log_fields_are_redacted(), test_redacts_sensitive_keys()

### Community 294 - "HangingBeatQueue"
Cohesion: 0.17
Nodes (7): HangingBeatQueue, test_a_handler_that_finishes_after_a_heartbeat_timeout_is_not_completed(), test_a_handler_that_swallows_the_shutdown_cancel_is_never_completed(), test_a_hung_heartbeat_does_not_delay_a_job_that_finishes_in_time(), quick(), stubborn(), test_worker_shutdown_with_a_hung_heartbeat_stops_cleanly()

### Community 295 - "local/main.tf"
Cohesion: 0.27
Nodes (9): aws_dynamodb_table.local, aws_s3_bucket.artifacts, aws_sqs_queue.jobs, aws_sqs_queue.jobs_dlq, Terraform module: infra/terraform/local, local.dynamodb_tables, local.prefix, provider.aws (+1 more)

### Community 296 - "ts/package.json"
Cohesion: 0.20
Nodes (11): @types/node, typescript, devDependencies, @types/node@22.9.0, typescript@5.6.3, name, private, scripts (+3 more)

### Community 297 - "egress_proxy.py"
Cohesion: 0.30
Nodes (6): decide(), global_addresses(), handle(), log(), main(), pipe()

### Community 298 - "host_name_addresses"
Cohesion: 0.18
Nodes (5): host_name_addresses(), HostLookupError, test_a_host_name_that_does_not_exist_is_skipped(), test_an_unanswered_host_name_lookup_is_a_failure_not_an_empty_answer(), lookup()

### Community 299 - "adf.py"
Cohesion: 0.41
Nodes (7): _attr(), _blocks(), _children(), _inline(), _list(), _render(), _State

### Community 300 - "tests/conftest.py"
Cohesion: 0.24
Nodes (6): _isolated_cwd(), _no_real_github_or_jira(), guarded(), guarded_async(), _refuse_vendors(), settings()

### Community 301 - "test_table_schema.py"
Cohesion: 0.24
Nodes (7): _index_keys(), projections(), schema(), test_both_tables_are_on_demand_standard_class(), test_no_index_projects_all_attributes(), test_terraform_and_bootstrap_enable_the_same_ttl_attributes(), test_terraform_decodes_the_same_schema_files()

### Community 303 - "execution-image-release.yml"
Cohesion: 0.18
Nodes (10): concurrency, cancel-in-progress, group, defaults, run, name, on, workflow_dispatch (+2 more)

### Community 304 - "java-image-release.yml"
Cohesion: 0.18
Nodes (10): concurrency, cancel-in-progress, group, defaults, run, name, on, workflow_dispatch (+2 more)

### Community 305 - "AI Code Change Agent"
Cohesion: 0.18
Nodes (11): AI Code Change Agent, Documentation, End-to-end flow, Features, Not built yet, Opt-in and opt-out, Pending testing, Quick start (+3 more)

### Community 306 - "acceptance/test_runner.py"
Cohesion: 0.22
Nodes (4): test_a_timeout_is_exit_124(), test_apply_push_and_vendor_hosts_are_refused(), test_child_processes_see_no_vendor_credentials(), test_terraform_gate_initialises_each_root_without_a_backend_before_validate()

### Community 307 - "test_task_options_snapshot.py"
Cohesion: 0.33
Nodes (7): attempt(), item_of(), test_a_damaged_snapshot_is_a_corrupt_item(), test_a_new_attempt_has_no_snapshot_yet(), test_the_item_round_trips_and_an_old_item_reads_as_not_recorded(), test_the_snapshot_is_recorded_once(), test_the_snapshot_refuses_unknown_values_and_terminal_attempts()

### Community 308 - "Automated Jira-to-draft-PR pipeline"
Cohesion: 0.20
Nodes (10): Automated Jira-to-draft-PR pipeline, Automatic policy gates, Configuration (production-like), Failure, retry and idempotency, Flow, Jira reporting, LLM cost, Onboarding a repository (no registration, no redeploy) (+2 more)

### Community 309 - "Docker debugging"
Cohesion: 0.20
Nodes (10): AWS CLI against Floci (read-only checks), Compose: status and logs, ctop (live resource use), dive (image layers), Docker debugging, Floci web console, lazydocker (terminal UI), Sandboxes and other worker containers: safe filters (+2 more)

### Community 310 - "GitHub setup (personal access token)"
Cohesion: 0.20
Nodes (10): Classic tokens, Create the token, Diagnosing GitHub permission errors, GitHub setup (personal access token), Give it to the worker, How the platform uses the token, Limitations, Live authorisation (how a repository becomes allowed) (+2 more)

### Community 311 - "images"
Cohesion: 0.20
Nodes (9): defaultDockerImage, images, architecture, creationDate, description, dockerImage, guestRuntime, imageId (+1 more)

### Community 313 - "DeliveryPublishers"
Cohesion: 0.24
Nodes (3): DeliveryPublisher, DeliveryPublishers, publishers()

### Community 314 - "cjs/package.json"
Cohesion: 0.22
Nodes (9): dependencies, ms@2.1.3, ms, main, name, private, scripts, lint (+1 more)

### Community 315 - "test_opaque_entries.py"
Cohesion: 0.36
Nodes (5): _plan(), _run(), test_a_plan_test_path_under_an_opaque_entry_fails_before_any_agent_work(), test_a_plan_touching_an_opaque_path_fails_before_any_agent_work(), test_a_repository_with_opaque_entries_is_worked_on_and_reaches_final_approval()

### Community 316 - "test_plan_test_paths.py"
Cohesion: 0.42
Nodes (7): _plan(), _scope(), test_kan57_shape_passes_plan_scope_and_completion(), test_other_layouts(), test_plan_test_path(), test_unnamed_file_and_delete_still_rejected(), test_unusable_entries_allow_nothing()

### Community 317 - "Architecture"
Cohesion: 0.22
Nodes (9): Architecture, Attempt states, Components, Components, Flow, Issue attachments, Multi-repository issues and research, State and persistence (+1 more)

### Community 318 - "Java execution (Maven only, JDK 21)"
Cohesion: 0.22
Nodes (9): Command selection (deterministic, nothing invented), Deferred and known limits, Dependencies: an offline repository bundle, no lockfile, Image (JDK 21, Maven 3.9.16), Java execution (Maven only, JDK 21), Release and acceptance, Scope, Security (+1 more)

### Community 319 - "Node.js execution (JavaScript and TypeScript, npm only)"
Cohesion: 0.22
Nodes (9): Acceptance, Command selection (deterministic, nothing invented), Deferred and known limits, Image (Node 24), Node.js execution (JavaScript and TypeScript, npm only), Scope, Security, Tests: always NOT RUN (+1 more)

### Community 320 - "Jira webhook setup"
Cohesion: 0.22
Nodes (9): Jira webhook setup, Local POC demo on Floci, Reporting (optional), Repository declaration in the Summary, Request contract, Responses and duplicate behaviour, Review revisions (`/revise`), Task option: Add tests (optional) (+1 more)

### Community 321 - "scripts/package.json"
Cohesion: 0.28
Nodes (8): bufferutil, esbuild, dependencies, bufferutil@4.0.8, esbuild@0.24.0, name, private, version

### Community 322 - "docker/__init__.py"
Cohesion: 0.28
Nodes (3): test_ordinary_paths_are_not_state_changing(), test_state_changing_paths_are_recognised_after_percent_decoding(), test_the_small_png_chunks_have_fixed_sizes_so_nothing_hides_in_them()

### Community 323 - "compilerOptions"
Cohesion: 0.22
Nodes (8): compilerOptions, module, noEmit, skipLibCheck, strict, target, types, include

### Community 324 - "Deploy ACCA"
Cohesion: 0.25
Nodes (8): 1. Test the whole stack locally on Floci, 2. What you need for AWS, 3. Apply, 4. Set the secrets, 5. Check, 6. Update and destroy, A real run on the local instance (optional; calls Jira, GitHub and a paid model), Deploy ACCA

### Community 325 - "How the project works (end to end)"
Cohesion: 0.25
Nodes (8): Components, How the project works (end to end), Local run from a fresh clone, Multi-repository issue, Optional: investigate a website the issue names, Safety in one place, Single-repository issue, Where to go next

### Community 326 - "Python execution and documentation research"
Cohesion: 0.25
Nodes (8): A repository that is already red (baseline attribution), Allowed commands, Dependency preparation (ADR-010), Execution image, Pytest plugins and validation outcomes, Python execution and documentation research, Sandbox, TODO: other languages

### Community 329 - "LLM API usage and cost tracking"
Cohesion: 0.29
Nodes (7): Bedrock (staging and production), Limitations, LLM API usage and cost tracking, Pricing, Provider and model, Reports, Verified run: KAN-7, 2026-11-25

### Community 332 - "AWS deployment readiness"
Cohesion: 0.33
Nodes (6): 1. What is proven locally, 2. Service-to-component map, 3. What a real deployment still needs (needs approval), 4. Floci gaps to remember, AWS deployment readiness, Cost (summary)

### Community 333 - "floci"
Cohesion: 0.33
Nodes (5): FLOCI_SERVICES_EC2_IMAGE_CATALOG_PATH, environment, volumes, services, floci

### Community 335 - "_crash_naming_the_attempt"
Cohesion: 0.33
Nodes (4): start(), _crash_naming_the_attempt(), crash(), test_adopting_an_attempt_the_record_names_never_moves_it_back()

### Community 336 - "ADR-012: LLM usage and cost ledger"
Cohesion: 0.40
Nodes (4): ADR-012: LLM usage and cost ledger, Consequences, Context, Decision

### Community 337 - "ADR-014: Floci as the local AWS emulator"
Cohesion: 0.40
Nodes (5): ADR-014: Floci as the local AWS emulator, Consequences, Context, Decision, Rejected alternatives

### Community 338 - "ADR-017: Jira Story attachments as multimodal agent input"
Cohesion: 0.40
Nodes (5): ADR-017: Jira Story attachments as multimodal agent input, Alternatives rejected, Consequences, Context, Decision

### Community 339 - "ADR-021: Owner-scoped credentials and Jira-field-authoritative repository selection"
Cohesion: 0.40
Nodes (5): ADR-021: Owner-scoped credentials and Jira-field-authoritative repository selection, Consequences, Context, Decision, GitHub App (future, out of scope)

### Community 340 - "ADR-023: The Jira Summary's keywords select repositories through a mapping table"
Cohesion: 0.40
Nodes (5): ADR-023: The Jira Summary's keywords select repositories through a mapping table, Consequences, Context, Decision, Relation to ADR-020

### Community 341 - "retry_delay_seconds"
Cohesion: 0.40
Nodes (3): backoff_seconds(), retry_delay_seconds(), test_backoff_is_exponential_and_capped()

### Community 346 - "reference_sources.yaml"
Cohesion: 0.50
Nodes (3): allowed_hosts, secondary_hosts, version

### Community 348 - "Architecture documentation"
Cohesion: 0.50
Nodes (4): Architecture documentation, Diagrams, Last verified, Regenerating the diagrams

### Community 349 - "ADR-019: Live PAT repository resolution"
Cohesion: 0.50
Nodes (4): ADR-019: Live PAT repository resolution, Consequences, Context, Decision

### Community 350 - "ADR-022: Same-PR review revisions triggered by a Jira comment"
Cohesion: 0.50
Nodes (4): ADR-022: Same-PR review revisions triggered by a Jira comment, Consequences, Context, Decision

### Community 351 - "ADR-024: Platform-owned test result capture"
Cohesion: 0.50
Nodes (4): ADR-024: Platform-owned test result capture, Consequences, Context, Threat model and what stays open

### Community 353 - "ADR-020: Repository registry removed"
Cohesion: 0.67
Nodes (3): ADR-020: Repository registry removed, Consequences, Context

## Knowledge Gaps
- **17 isolated node(s):** `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_DEFAULT_REGION`, `AWS_REGION`, `AWS_CONFIG_FILE` (+12 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 4472 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **95 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Settings` connect `Settings` to `orchestration/intake.py`, `CodeChangeService`, `test_slice4_config.py`, `hashlib`, `test_browser_release.py`, `test_jira_webhook_simulator.py`, `test_coding_agent.py`, `test_run_issue.py`, `test_settings_docs.py`, `lambda_handler.py`, `attachments.py`, `run`, `Coordinator`, `PriceTable`, `require_execution_image`, `config.py`, `typing`, `safety.py`, `dynamo.py`, `unit/test_composition.py`, `test_usage_items.py`, `InMemoryWebhookRepository`, `deploy_webhook_lambda_floci.py`, `pathlib`, `test_portable_paths.py`, `publish_rig`, `Rejection`, `DestinationPolicy`, `tests/conftest.py`, `receive.py`, `test_resolver_tls.py`, `composition.py`, `pipeline.py`, `GitHubTokenAuth`, `ConfigurationError`, `json`, `test_intake_and_composition.py`, `test_checkpointer.py`, `GitHub setup (personal access token)`, `test_settings.py`, `test_pipeline.py`, `test_checkpointer_dynamo.py`, `ArtifactKind`, `world.py`, `test_execution_adapters.py`, `test_release_enforcement.py`, `main.py`, `test_operations.py`, `test_agent_integration.py`, `run_issue.py`, `operations.py`, `stores.py`, `test_browser_e2e_offline.py`, `GateStatus`, `test_webhook_items.py`, `ChangeConflictError`, `test_reference_hosts.py`, `local_status.py`, `AwsClients`, `test_bedrock_proxy.py`, `test_pipeline_floci.py`, `test_private_policy.py`, `test_maven_dependency_preparer.py`, `workflow.py`, `test_reference_search.py`, `test_webhook_ingress_policy.py`, `fake_github.py`, `test_verify_cli.py`, `test_node_image.py`, `test_llm_provider.py`, `argparse`?**
  _High betweenness centrality (0.024) - this node is a cross-community bridge._
- **Are the 206 inferred relationships involving `Settings` (e.g. with `2.3 Configuration loading` and `Configuration (environment contract)`) actually correct?**
  _`Settings` has 206 INFERRED edges - model-reasoned connections that need verification._
- **What connects `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_DEFAULT_REGION` to the rest of the system?**
  _17 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `workspaces/models.py` be split into smaller, more focused modules?**
  _Cohesion score 0.016733143399810066 - nodes in this community are weakly interconnected._
- **Why does `Table` connect `Table` to `CodeChangeService`, `test_multirepo.py`, `change_store.py`, `dynamo.py`, `Outcome`, `test_usage_items.py`, `deploy_webhook_lambda_floci.py`, `keys.py`, `DynamoRevisionStore`, `receive.py`, `composition.py`, `DockerSandbox`, `main.py`, `test_operations.py`, `usage_store.py`, `stores.py`, `DynamoSqsJobQueue`, `Settings`, `ChangeConflictError`, `ReportState`, `DynamoUnitOfWork`, `DynamoMultiRepoStore`, `test_change_store_dynamo.py`, `AwsClients`, `table.py`?**
  _High betweenness centrality (0.017) - this node is a cross-community bridge._
- **Are the 16 inferred relationships involving `Table` (e.g. with `DynamoChangeUnitOfWork` and `DynamoJiraReportStore`) actually correct?**
  _`Table` has 16 INFERRED edges - model-reasoned connections that need verification._
- **Should `orchestration/intake.py` be split into smaller, more focused modules?**
  _Cohesion score 0.024646781789638934 - nodes in this community are weakly interconnected._