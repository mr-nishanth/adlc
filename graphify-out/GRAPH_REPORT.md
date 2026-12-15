# Graph Report - ai-code-change-agent

## Corpus Check
- 788 files · ~727,423 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 25 file(s) not represented in the graph (top: (none) 14, .tftpl 3, .example 2)

## Summary
- 16202 nodes · 54988 edges · 448 communities (350 shown, 98 thin omitted)
- Extraction: 84% EXTRACTED · 16% INFERRED · 0% AMBIGUOUS · INFERRED: 8924 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- steps.py
- typing
- java_checks.py
- Job
- pathlib
- CodeChangeAttempt
- DependencyPolicyError
- test_multirepo.py
- test_java_checks.py
- validation/test_evidence.py
- FileChange
- composition.py
- uuid
- subprocess
- orchestration/intake.py
- MemoryChanges
- re
- test_coding_agent.py
- RepositorySelectionError
- CheckStatus
- ProcessResult
- test_preflight.py
- DockerWorkspaceRuntime
- run
- agent.py
- publish_rig
- test_pipeline_floci.py
- LimitBreach
- test_lambda_handler.py
- revision.py
- changes/models.py
- test_session.py
- Table
- make_rig
- test_linux_sandbox_acceptance_script.py
- BaselineError
- Coordinator
- test_workspace_reaper.py
- test_outcome_classification.py
- DynamoSqsJobQueue
- test_dependency_preparer.py
- test_slice5_security_fixes.py
- receive.py
- test_login_adapter.py
- PlaywrightDriver
- DockerDependencyPreparer
- inventory.py
- run_launcher
- json
- deploy_webhook_lambda_floci.py
- CredentialError
- DependencyBundle
- StoryContext
- test_baseline_reader.py
- Settings
- test_credentials.py
- ValidationReport
- test_operations.py
- test_dependency_inventory.py
- ParentStatus
- DestinationPolicy
- test_tool_trace.py
- change_store.py
- test_revision_slots.py
- AttemptStatus
- BrowserSession
- ArtifactScope
- GitHubTokenAuth
- test_browser_e2e_local.py
- test_attachment_requests.py
- test_delivery_and_report_retry.py
- ListBaseline
- workflow.py
- worker_app
- templates.py
- test_rate_limits.py
- test_dead_jobs.py
- publisher.py
- Outcome
- delivered
- ApprovalGate
- ChangeConflictError
- S3ArtifactStore
- changes.py
- CodeChangeService
- DependencyFailureCode
- PriceTable
- test_run_issue.py
- test_source_coverage.py
- test_browser_e2e_offline.py
- test_jira_webhook_simulator.py
- usage_store.py
- keys.py
- Rig
- usage.py
- pytest
- Any
- StepResult
- attachments.py
- test_execution_adapters.py
- test_lambda_package.py
- MetadataVerifier
- DynamoUnitOfWork
- browser/test_evidence.py
- test_review_fixes.py
- test_maven_dependency_preparer.py
- test_java_image.py
- test_receive_webhook.py
- test_linux_sandbox_acceptance.py
- jira/errors.py
- httpx
- canonical_host
- JiraIssue
- revision_store.py
- test_workflow_browser.py
- test_queue_stubbed.py
- make_client
- test_node_image.py
- ArtifactService
- Rejection
- targets.py
- test_dependency_selection.py
- test_architecture.py
- env_contract.py
- recorded_prs
- DurableJiraReporter
- test_result_capture_fix_wave2.py
- build_browser_tools
- aws_lambda_function.webhook
- test_portable_paths.py
- FakeGitHub
- mapper.py
- test_llm_provider.py
- test_intake_resolution.py
- org.junit.jupiter.api.Test
- ARCHITECTURE-DECISIONS.md
- attachment_files.py
- LocalFilesystemArtifactStore
- LlmCallRecord
- ReferenceRefusedError
- test_slice4_config.py
- test_publisher_revision.py
- FakeDriver
- source_coverage.py
- test_pytest_env.py
- pipeline.py
- SandboxLimits
- aws_local_test.py
- test_reference_hosts.py
- browser/runner.py
- unit/test_composition.py
- test_change_store_dynamo.py
- test_execution_image.py
- test_makefile.py
- safety.py
- GitHubAuthError
- ArtifactStore
- test_delivery_eligibility.py
- test_resolver_tls_docker.py
- test_java_image_docker.py
- test_delivery_evidence.py
- test_artifact_service.py
- json_response
- test_model_fallback.py
- test_validation_comment_lines.py
- CommandKind
- ManifestError
- test_collector.py
- Decision
- ResolverRoute
- test_java_checks_docker.py
- fetcher.py
- aws/outputs.tf
- test_checkpointer_dynamo.py
- test_resolver_tls.py
- test_image_identity.py
- test_settings.py
- ConfigurationError
- test_token.py
- test_commit_subject.py
- test_browser_release.py
- FakeContext
- test_blocked_validation.py
- test_graphify_hook.py
- find_secrets
- CommentJira
- webhook_repository.py
- _SafeRepoReader
- test_stored_target.py
- ResolverEgress
- execution_references.py
- test_env_scripts.py
- graphify-validation.yml
- test_local_status.py
- test_release_enforcement.py
- ._call
- test_revision_webhook.py
- make_runtime
- Architecture decisions (owner-approved 2026-11-25)
- AI Code Change Agent: Low-Level Design
- ResumeHandler
- environment
- test_execution_release_candidate.py
- acca_pytest_launcher.py
- lambda_handler
- test_issue_targets.py
- browser-image-release.yml
- node-image-release.yml
- HttpReferenceFetcher
- Path
- test_repair_cycles.py
- read_file
- local_status.py
- HostAddresses
- test_pipeline.py
- GateStatus
- Duplex
- s3.py
- JiraOutcomeReporter
- aws/variables.tf
- CliStores
- release_manifest.py
- test_private_policy.py
- Page
- test_reference_search.py
- test_browser_login_redirect_docker.py
- test_teardown_shield.py
- _env.sh
- Result
- jira_reports.py
- test_node_checks_docker.py
- test_paths_fs_policy.py
- test_verify_cli.py
- jira_report_store.py
- node_project.py
- Multi-repository issues
- test_report_attachment_section.py
- doctor.py
- test_node_dependency_toolchain.py
- test_dependency_bundle_docker.py
- test_workspace_limits_docker.py
- test_agent_integration.py
- test_execution_references.py
- DockerSandbox
- Advanced: the default is fine
- DynamoDB data model, job model and checkpointer
- Local end-to-end run: one real Jira issue, one command
- test_checkpointer.py
- RepositoryAccessError
- acceptance/runner.py
- test_workspace_reaper_dynamo.py
- test_jira_attachments.py
- test_login_runner.py
- acceptance/report.py
- test_score.py
- test_browser_image_release_workflow.py
- test_execution_image_release_workflow.py
- build_cost_reporter
- worker.tf
- check_execution_image.py
- to_rich_text
- is_test_path
- 2.2 Worker (`worker_app`, `composition.py:517-664`)
- publish
- publish
- ._serve
- test_webhook_items.py
- _approver
- with
- with
- with
- with
- floci
- parse_task_options
- main
- MemoryReportStore
- logged_in_driver
- test_settings_docs.py
- ADR-010: Dynamic dependency provisioning by trusted infrastructure
- Operations runbook: local commands and troubleshooting
- S2138: dynamic browser access (architecture)
- linux-sandbox-acceptance.yml
- test_command_policy.py
- test_usage_items.py
- steps
- esm/package.json
- safe_prose
- test_node_lock.py
- MemoryRevisionStore
- Getting started: setup and run
- Code graph (Graphify)
- _pytest
- test_dynamo_call_counts.py
- test_node_command_policy.py
- local/main.tf
- ts/package.json
- pricing.py
- PythonContainerToolchain
- adf.py
- tests/conftest.py
- Tally
- test_mappings_cli.py
- test_manifest_generated_output.py
- AI Code Change Agent: High-Level Design
- execution-image-release.yml
- java-image-release.yml
- AI Code Change Agent
- without_generated_output
- Browser
- test_task_options_snapshot.py
- Docker debugging
- GitHub setup (personal access token)
- images
- scripts/__init__.py
- build_attachment_collector
- cjs/package.json
- TraceRecorder
- RetryQueue
- test_opaque_entries.py
- test_plan_test_paths.py
- Architecture
- Automated Jira-to-draft-PR pipeline
- Java execution (Maven only, JDK 21)
- Node.js execution (JavaScript and TypeScript, npm only)
- Python execution and documentation research
- Jira webhook setup
- _Text
- scripts/package.json
- docker/__init__.py
- BrowserPort
- .__call__
- compilerOptions
- Deploy ACCA
- Dynamic dependency provisioning
- How the project works (end to end)
- JavaContainerToolchain
- NodeContainerToolchain
- local_session
- _Port
- AGENTS.md
- _policy
- Handler
- test_a_validation_command_over_the_entry_cap_fails_without_a_repair
- AWS deployment readiness
- ADR-015: DynamoDB, SQS and S3 as the application's persistence
- floci
- use_checkpoint_serde
- _Signals
- .handle
- main
- test_session_deny_args.py
- test_check_image_present_reads_the_result_protocol_label
- ADR-012: LLM usage and cost ledger
- ADR-014: Floci as the local AWS emulator
- ADR-016: Native Lambda webhook ingress behind an API Gateway HTTP API
- ADR-017: Jira Story attachments as multimodal agent input
- ADR-021: Owner-scoped credentials and Jira-field-authoritative repository selection
- ADR-023: The Jira Summary's keywords select repositories through a mapping table
- _check_well_formed
- test_a_failed_refresh_never_shrinks_the_known_host_addresses
- reference_sources.yaml
- Architecture documentation
- ADR-019: Live PAT repository resolution
- ADR-022: Same-PR review revisions triggered by a Jira comment
- ADR-024: Platform-owned test result capture
- ADR-013: Multi-repository Stories by parent/child fan-out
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
- `8. Security architecture` --references--> `search_docs()`  [INFERRED]
  docs/architecture/HLD.md → src/ai_code_change_agent/agents/coding/tools.py

## Import Cycles
- None detected.

## Communities (448 total, 98 thin omitted)

### Community 0 - "steps.py"
Cohesion: 0.02
Nodes (133): 7.4.2 Outcomes and aggregation, 7.4.3 Repair eligibility and routing, 7.4.4 Jira wording, 7.4.6 Source coverage, 7.4.7 Tests are opt-in, 7.4 Validation, 7.8 Execution adapters, Decision (+125 more)

### Community 1 - "typing"
Cohesion: 0.02
Nodes (40): _utc_now(), BrowserProvider, _LeaseLost, _ShutdownCancelled, wrapper(), retry_delay(), RetryingService, add_acceptance_parser() (+32 more)

### Community 2 - "java_checks.py"
Cohesion: 0.02
Nodes (93): Future worker deployment (proposed, not implemented), 7.1 Image, 7.2 Agent sandbox (one per phase), 7.6 Cleanup, 7. Docker execution, storable_text(), current_claim(), CleanupResult (+85 more)

### Community 3 - "Job"
Cohesion: 0.03
Nodes (74): 8.1 State machine, Job, JobQueue, backoff_seconds(), _cancelled_by(), _code(), _correlation_ids(), _lost() (+66 more)

### Community 4 - "pathlib"
Cohesion: 0.02
Nodes (40): Execution adapters (2026-12-09), _exact(), wrapper(), _has_exact_case(), GeneratedOutput, _create_checkout_storage_parent(), target_sites(), _docker() (+32 more)

### Community 5 - "CodeChangeAttempt"
Cohesion: 0.03
Nodes (36): 6.2 Steps (`orchestration/steps.py`), load_verified(), sha256_hex(), store_model(), DeliveryManifest, DependencyToolchain, BaselineEntry, DeliveryTarget (+28 more)

### Community 6 - "DependencyPolicyError"
Cohesion: 0.03
Nodes (82): canonical_json(), inventory_summary(), PythonDependencyToolchain, compact_inventory(), failed_inventory(), InventoryNotice, RepositoryInventory, _scan() (+74 more)

### Community 7 - "test_multirepo.py"
Cohesion: 0.05
Nodes (96): ChildStatus, ReportState, CommentResult, declare(), artifact_service(), AttemptChanges, begin(), by_key() (+88 more)

### Community 8 - "test_java_checks.py"
Cohesion: 0.05
Nodes (106): Dependencies: `npm ci --ignore-scripts`, never in the sandbox, class_source_path(), ClassCounts, _count(), _invalid(), limit_exceeded(), _read_suite(), summarise() (+98 more)

### Community 9 - "validation/test_evidence.py"
Cohesion: 0.04
Nodes (88): 7.4.5 Platform test result capture, is_test_file(), _baseline_tests(), ChangesetTests, RunnerCounts, attribute(), BaselineTests, changed_paths() (+80 more)

### Community 10 - "FileChange"
Cohesion: 0.05
Nodes (94): Platform test result capture (ADR-024), ChangeOp, FileChange, _names_changed_file(), changeset(), touches_test_config(), _docker(), docker_ready() (+86 more)

### Community 11 - "composition.py"
Cohesion: 0.03
Nodes (57): Node.js adapter (2026-12-12), project_digest(), _names(), NodeDependencyToolchain, NodePreparer, DependencyPreparer, JobLeaseReader, build_dependency_preparer() (+49 more)

### Community 12 - "uuid"
Cohesion: 0.03
Nodes (46): main(), ArtifactNotFoundError, _is_regular_file(), decode_meta(), encode_meta(), pytest_collection_modifyitems(), pytest_collection_modifyitems(), bucket() (+38 more)

### Community 13 - "subprocess"
Cohesion: 0.03
Nodes (72): docker(), main(), docker_ready(), gh_check(), _run(), worker_running(), _empty_directory(), e2e_ready() (+64 more)

### Community 14 - "orchestration/intake.py"
Cohesion: 0.03
Nodes (50): 3.2 Dedupe and enqueue (one transaction), 3.3 Intake job (`code_change.intake`), 3.4 Repository resolution (live, PAT-authorised; no model), 3. Jira intake, Decision, check_repositories(), repository_mappings(), RepositoryAccess (+42 more)

### Community 15 - "MemoryChanges"
Cohesion: 0.05
Nodes (58): JobFailedError, IntakeHandler, MemoryChanges, live_resolver(), RepositoryJira, FakeMappings, FakeJira, NoRepositoryJira (+50 more)

### Community 16 - "re"
Cohesion: 0.03
Nodes (64): normalise(), parse_request(), _release(), test_compose_pins_the_console_to_loopback(), _actions(), _policy(), _statement(), test_dynamodb_grants_exactly_the_intake_actions_on_the_table_only() (+56 more)

### Community 17 - "test_coding_agent.py"
Cohesion: 0.06
Nodes (60): Revision slots (2026-12-08), Review revisions (ADR-022), AgentRunError, CodingAgent, AgentPhase, CodingAgentConfig, test_the_deep_agent_plans_and_implements_inside_the_real_sandbox(), call() (+52 more)

### Community 18 - "RepositorySelectionError"
Cohesion: 0.05
Nodes (47): _default_store(), _run(), run_mappings(), build_repository_mappings(), normalise_keyword(), parse_declaration(), map_keywords(), MappedRepository (+39 more)

### Community 19 - "CheckStatus"
Cohesion: 0.09
Nodes (83): CheckStatus, FakeRunner, _answer(), test_a_base_run_without_a_verdict_is_blocked_never_passed_or_failed(), test_a_base_tree_that_cannot_be_restored_is_blocked(), broken(), test_a_green_script_never_runs_on_the_base(), test_a_reset_that_leaves_the_tree_different_from_the_base_is_blocked_not_run() (+75 more)

### Community 20 - "ProcessResult"
Cohesion: 0.06
Nodes (74): ProcessResult, captured(), answer(), focus(), honest_response(), _launcher(), launcher_module(), payload() (+66 more)

### Community 21 - "test_preflight.py"
Cohesion: 0.03
Nodes (51): declarations_of(), resolve_summary(), declarations_for(), test_children_resumed_after_their_gates_finish_the_parent_once(), test_the_owner_preflight_record_is_stored_without_any_token(), Hub, repo(), mappings_of() (+43 more)

### Community 22 - "DockerWorkspaceRuntime"
Cohesion: 0.05
Nodes (33): WorkspaceRuntimeError, OwnershipReader, ReapPolicy, DockerWorkspaceRuntime, finish(), kill(), kill(), _lexists() (+25 more)

### Community 23 - "run"
Cohesion: 0.05
Nodes (79): FakePort, good_capture(), make(), make_open(), run(), test_a_click_that_leaves_the_story_site_blocks_reading_until_reopened(), test_a_failed_login_is_reported_and_attempts_are_limited(), test_a_failed_navigation_leaves_the_page_untrusted() (+71 more)

### Community 24 - "agent.py"
Cohesion: 0.03
Nodes (40): _part_size(), request_bytes(), request_size(), _single_agent_profile(), task_message(), _without(), StoryAttachmentNote, count_tokens() (+32 more)

### Community 25 - "publish_rig"
Cohesion: 0.05
Nodes (76): branch_name(), checked_branch_format(), _fill(), is_delivery_branch(), _valid_ref(), Fault, later_policy(), _no_sleep() (+68 more)

### Community 26 - "test_pipeline_floci.py"
Cohesion: 0.05
Nodes (54): docker(), Resources, all_s3_objects(), assert_token_never_stored(), change_items(), child_implementation_script(), cli(), deliver_twice() (+46 more)

### Community 27 - "LimitBreach"
Cohesion: 0.04
Nodes (39): 7.7 Workspace limits, meta.json and the reaper, WorkspaceDiskSpaceLowError, WorkspaceFileCountError, WorkspaceLimitError, evaluate(), _in_monitor_thread(), body(), settle() (+31 more)

### Community 28 - "test_lambda_handler.py"
Cohesion: 0.08
Nodes (71): reset(), WebhookHandler, test_a_signed_webhook_is_one_dynamodb_transaction(), http_api_event(), post(), body_bytes(), headers(), payload() (+63 more)

### Community 29 - "revision.py"
Cohesion: 0.05
Nodes (20): 6.2.1 Review revision job (`code_change.revise`, ADR-022), JobRetryableError, CommentReader, PullRequestReader, RevisionConflictError, RevisionStore, can_transition(), newest_delivered() (+12 more)

### Community 30 - "changes/models.py"
Cohesion: 0.05
Nodes (35): actor_allowed(), _approval_payload(), ApprovalAuthority, format_timestamp(), _mac(), ApprovalRequiredError, ChangeError, ChangeValidationError (+27 more)

### Community 31 - "test_session.py"
Cohesion: 0.06
Nodes (65): words(), BrowserLimits, BrowserSessionError, test_a_network_listing_failure_fails_the_session_closed(), test_deeply_nested_runner_output_is_an_invalid_response_not_a_crash(), test_every_docker_network_gateway_and_the_owner_cidrs_reach_the_proxy(), test_more_than_the_inspect_chunk_of_networks_is_covered_and_a_huge_count_fails(), test_session_ids_are_96_bits_and_tmpfs_is_nodev() (+57 more)

### Community 32 - "Table"
Cohesion: 0.06
Nodes (58): Table, _empty_bucket(), resources(), acli(), _job(), test_changes_approve_is_hash_bound_and_sends_the_resume_job(), test_costs_by_attempt_and_issue_from_the_dynamodb_ledger(), test_reports_and_the_dlq_are_observable_from_the_cli() (+50 more)

### Community 33 - "make_rig"
Cohesion: 0.06
Nodes (57): ImplementationPlan, ArtifactKind, complete_plan_scope(), make_rig(), _record(), test_both_phases_receive_the_validated_attachments_downloaded_once(), test_without_a_collector_the_story_is_text_only_as_before(), _container() (+49 more)

### Community 34 - "test_linux_sandbox_acceptance_script.py"
Cohesion: 0.06
Nodes (62): 7.8.1 Sandbox acceptance and execution image identity, _docker(), engine_facts(), fingerprint(), genuineness_reasons(), image_identity(), main(), _options() (+54 more)

### Community 35 - "BaselineError"
Cohesion: 0.06
Nodes (29): BaselineReaders, ProviderRepository, RepositoryBaselineReader, VerifiedBaseline, BaselineError, BaselineFile, BaselineSource, TargetBaselineProvider (+21 more)

### Community 36 - "Coordinator"
Cohesion: 0.05
Nodes (19): 8.3 Outbox evaluated, 8.4 Duplicate safety, 8.5 Dead jobs: every DEAD path runs the job kind's hook, 8.6 Jira reports (durable reporting), 8. Job model: DynamoDB state, SQS delivery, transactional outbox, _blocked_report(), ChildContext, Coordinator (+11 more)

### Community 37 - "test_workspace_reaper.py"
Cohesion: 0.06
Nodes (43): JobLease, AttemptGetter, AttemptStatusReader, Clock, decide(), Evidence, LeaseState, OwnerState (+35 more)

### Community 38 - "test_outcome_classification.py"
Cohesion: 0.06
Nodes (72): _artifacts(), chk(), classify_captured(), classify_run(), _input(), baseline(), _pytest_result(), rec() (+64 more)

### Community 39 - "DynamoSqsJobQueue"
Cohesion: 0.06
Nodes (22): JobStatus, decode_int(), decode_json(), encode_timestamp(), new_job(), NewJob, _code(), _Duplicate (+14 more)

### Community 40 - "test_dependency_preparer.py"
Cohesion: 0.07
Nodes (54): WheelVerification, PublishedVerifier, test_every_dependency_container_shares_the_limits_including_the_ca_reader(), test_resolver_and_installer_carry_cpu_nofile_and_fsize_limits(), test_the_dependency_containers_run_by_the_image_id_they_were_keyed_under(), test_the_installer_may_write_files_larger_than_the_wheel_download_cap(), value_after(), FakeDocker (+46 more)

### Community 41 - "test_slice5_security_fixes.py"
Cohesion: 0.05
Nodes (55): 14. Slice 2: the browser runtime (implemented and verified on real Docker), test_credentials_are_scrubbed_from_every_output_the_page_can_influence(), driver(), Route, test_console_and_page_errors_are_bounded_and_cleared_by_reading(), test_only_web_schemes_are_let_through(), test_the_browser_is_read_only_no_request_that_changes_state_leaves_it(), test_a_long_encoded_form_cut_at_the_limit_leaves_no_prefix() (+47 more)

### Community 42 - "receive.py"
Cohesion: 0.06
Nodes (44): 3.1 Webhook verification (Lambda), adf_text(), _Comment, comment_content_sha256(), comment_event(), _CommentAuthor, CommentEvent, _CommentEvent (+36 more)

### Community 43 - "test_login_adapter.py"
Cohesion: 0.08
Nodes (64): BrowserToolError, b64(), BrokenArtifacts, corrupted(), FakeSession, new_scope(), opened(), Opened (+56 more)

### Community 44 - "PlaywrightDriver"
Cohesion: 0.05
Nodes (14): ADR-018: Host-bound browser credentials, a single login POST, screenshots the model can see, browser evidence, Consequences, Context, Decision, redact(), _cookie_domain_matches(), log(), _LoginGrant (+6 more)

### Community 45 - "DockerDependencyPreparer"
Cohesion: 0.05
Nodes (13): LockedPackage, NodeProjectFiles, _reap_dependency_orphans(), DockerDependencyPreparer, _freeze(), _sha256(), _tree_digest(), WheelVerifierPort (+5 more)

### Community 46 - "inventory.py"
Cohesion: 0.06
Nodes (18): ExcludedPath, _Facts, InventoryReader, _join(), load_ini(), _load_json(), _load_toml(), _manifest_root() (+10 more)

### Community 47 - "run_launcher"
Cohesion: 0.07
Nodes (60): LauncherRun, node_hash(), run_launcher(), frame_of(), test_a_collect_only_configuration_executes_nothing(), test_a_fabricated_summary_after_the_session_is_ignored(), test_a_hookwrapper_rewriting_reports_is_a_known_forgery(), test_a_large_output_cannot_push_the_frame_away() (+52 more)

### Community 48 - "json"
Cohesion: 0.04
Nodes (41): _browser_runtime(), CandidateError, _inspect(), _run_chrome(), _as_list(), _requirements(), redact_sensitive(), _scrub() (+33 more)

### Community 49 - "deploy_webhook_lambda_floci.py"
Cohesion: 0.06
Nodes (43): _code(), delete(), deploy(), DeployError, _ensure_api(), _ensure_function(), _ensure_role(), find_api_ids() (+35 more)

### Community 50 - "CredentialError"
Cohesion: 0.05
Nodes (29): 17. Slice 4: credentials, screenshots the model can see, browser evidence (implemented), Credential, CredentialError, CredentialStore, _host(), _parse(), _ports(), _text() (+21 more)

### Community 51 - "DependencyBundle"
Cohesion: 0.05
Nodes (30): decode_inputs(), encode_inputs(), MavenDependencyToolchain, MavenPreparer, DependencyBundle, MavenProjectFiles, MavenDependencyPreparer, _listing() (+22 more)

### Community 52 - "StoryContext"
Cohesion: 0.06
Nodes (51): Do the role and description reach the agent?, MultiRepoBrief, StoryContext, _attachments_text(), _browser_block(), implementation_system(), implementation_task(), _known() (+43 more)

### Community 53 - "test_baseline_reader.py"
Cohesion: 0.08
Nodes (60): blob_bytes(), commit(), git(), reader_rig(), ReaderRig, add_member(), run(), copy_all() (+52 more)

### Community 54 - "Settings"
Cohesion: 0.05
Nodes (15): _configured(), _settings_for_run(), open_change_service(), _load_settings(), build_jira_reporter(), build_workspace_reaper(), _jira_authenticator(), workspace_reap_policy() (+7 more)

### Community 55 - "test_credentials.py"
Cohesion: 0.10
Nodes (59): load_credentials(), code_of(), doc(), entry(), load_doc(), test_a_directory_instead_of_a_file_is_refused(), test_a_duplicate_host_inside_one_entry_is_refused(), test_a_fifo_is_not_a_regular_file() (+51 more)

### Community 56 - "ValidationReport"
Cohesion: 0.06
Nodes (41): build_pull_request(), _option_labels(), _result(), safe(), safe_path(), tests_not_run_line(), PullRequestSpec, weaker_proof_note() (+33 more)

### Community 57 - "test_operations.py"
Cohesion: 0.06
Nodes (33): _ExecutorCostQuery, FakeChanges, FakeQueue, FakeStores, local(), run(), _Sts, test_a_decision_wakes_the_workflow_through_the_dynamodb_job_queue() (+25 more)

### Community 58 - "test_dependency_inventory.py"
Cohesion: 0.08
Nodes (62): LockfileRecord, ManifestRecord, _bytes(), _codes(), _config(), _dump(), _excluded(), inventory_dependency_files() (+54 more)

### Community 59 - "ParentStatus"
Cohesion: 0.09
Nodes (34): 11.5 Multi-repository parent and child, snapshot(), ParentStatus, ReportClaim, encode_json(), _child(), _child_values(), DynamoMultiRepoStore (+26 more)

### Community 60 - "DestinationPolicy"
Cohesion: 0.08
Nodes (45): DestinationPolicy, BrowserProxy, main(), fake_dns(), fetch(), get(), make_proxy(), make() (+37 more)

### Community 61 - "test_tool_trace.py"
Cohesion: 0.04
Nodes (29): 6.4 The Deep Agent, 6.7 Tracing, 6. Agent orchestration, Known live-provider limits (not verified live), Multimodal Jira attachments (design), Not in scope, Provider representation, Security boundaries (unchanged or added) (+21 more)

### Community 62 - "change_store.py"
Cohesion: 0.07
Nodes (25): AttemptListing, _approval(), _attempt(), DynamoChangeStore, _encode_target(), _listing(), _opt_int(), _opt_str() (+17 more)

### Community 63 - "test_revision_slots.py"
Cohesion: 0.06
Nodes (45): Ctx, before_start(), start(), _crash_naming_the_attempt(), _failing_release(), _overlapped(), _refused_start(), start_attempt() (+37 more)

### Community 64 - "AttemptStatus"
Cohesion: 0.09
Nodes (46): OpaqueEntry, AttemptStatus, _patch_baseline_files(), _java_rig(), test_a_maven_project_discovers_and_prepares_its_bundle_without_any_task_option(), test_an_unsupported_java_project_is_blocked_before_any_agent_work(), _node_rig(), _plan() (+38 more)

### Community 65 - "BrowserSession"
Cohesion: 0.09
Nodes (43): BrowserCommandError, BrowserSession, _finish(), _ro_mount(), connect_via_proxy(), exec_in(), _hits(), _login() (+35 more)

### Community 66 - "ArtifactScope"
Cohesion: 0.06
Nodes (21): ArtifactMeta, ArtifactScope, ScopedArtifacts, AttachmentBundle, AttachmentCollector, AttachmentInput, _list(), _records() (+13 more)

### Community 67 - "GitHubTokenAuth"
Cohesion: 0.05
Nodes (21): build_baseline_provider(), build_live_repository_resolver(), valid_default_branch(), GitHubTokenAuth, GitHubRequestBudgetError, GitHubRequestPolicy, http_date_epoch(), job_grants() (+13 more)

### Community 68 - "test_browser_e2e_local.py"
Cohesion: 0.10
Nodes (43): tools(), evidence_context(), framed(), non_get(), _nothing_left_behind(), rig_with(), run_agent(), session_tools() (+35 more)

### Community 69 - "test_attachment_requests.py"
Cohesion: 0.06
Nodes (32): StoryAttachment, _transient(), transient_cause(), is_transient_model_error(), jpeg(), png(), png_of_size(), _att() (+24 more)

### Community 70 - "test_delivery_and_report_retry.py"
Cohesion: 0.05
Nodes (31): 15. Known code findings, DeliveryOutcome, DeliveryPublisher, DeliveryPublishers, DeliveryReceipt, StepDependencies, publishers(), recovery_for() (+23 more)

### Community 71 - "ListBaseline"
Cohesion: 0.07
Nodes (50): WorkspaceStatus, ContainerLimits, baseline(), baseline(), created(), ListBaseline, spec(), test_a_bundle_under_the_root_is_mounted_read_only_for_validation() (+42 more)

### Community 72 - "workflow.py"
Cohesion: 0.05
Nodes (24): 4.7 Checkpoints and S3 offload, 9.4 Configuration (approved), AgentRunUsage, ImplementationReport, PlannedChange, FakeAgent, FakeReporter, FakeSandbox (+16 more)

### Community 73 - "worker_app"
Cohesion: 0.06
Nodes (32): 8.2 Flows, AWS services (DynamoDB, SQS, S3), build_artifact_service(), build_change_service(), build_github_policy(), build_job_queue(), build_usage_store(), require_tables() (+24 more)

### Community 74 - "templates.py"
Cohesion: 0.06
Nodes (43): Tests are opt-in (2026-12-11, replaces the 2026-12-09 task options), When it runs, WorkflowPreconditionError, ProfileReader, builtin_profile(), builtin_profile_document(), java_profile(), java_profile_document() (+35 more)

### Community 75 - "test_rate_limits.py"
Cohesion: 0.07
Nodes (38): classify(), GitHubRateLimitedError, _int_header(), RateLimit, requests_left(), response_message(), body(), Clock (+30 more)

### Community 76 - "test_dead_jobs.py"
Cohesion: 0.07
Nodes (31): 5.6 Job kinds, parent_report_dead(), AttemptRecovery, _uuid(), test_a_dead_report_job_settles_a_projection_left_in_progress(), attempt_in(), dead(), durable_intake() (+23 more)

### Community 77 - "publisher.py"
Cohesion: 0.09
Nodes (23): 7.3 Workspace baseline (no git clone), 8. GitHub integration, DeliveryError, opaque_conflict(), opaque_reason(), DeliveryRequest, DeliveryStep, PullRequestState (+15 more)

### Community 78 - "Outcome"
Cohesion: 0.09
Nodes (46): revision_id_for(), Outcome, ProcessingStatus, DynamoWebhookRepository, by_entity(), items(), record(), repo() (+38 more)

### Community 79 - "delivered"
Cohesion: 0.07
Nodes (45): FakePullRequests, RecordingReporter, delivered(), paused_at_final(), RevisionAgent, test_a_blocked_revision_leaves_the_pull_request_untouched_and_spends_no_repair(), test_a_closed_or_merged_pull_request_is_refused(), test_a_comment_whose_author_differs_from_the_signed_event_is_refused() (+37 more)

### Community 80 - "ApprovalGate"
Cohesion: 0.07
Nodes (34): ApprovalGate, build_graph(), checked_thread_id(), _config(), WorkflowRunner, test_the_runner_starts_on_one_saver_and_resumes_on_another(), FakeGraph, paused_rig() (+26 more)

### Community 81 - "ChangeConflictError"
Cohesion: 0.07
Nodes (48): 5.1 Unit of work, ChangeConflictError, ConcurrentModificationError, _attempt_refused(), failure(), count_calls(), item(), test_100_items_commit_and_the_101st_is_refused_before_any_call() (+40 more)

### Community 82 - "S3ArtifactStore"
Cohesion: 0.06
Nodes (23): ArtifactIntegrityError, S3ArtifactStore, S3StorageError, _keys(), test_a_missing_bucket_maps_to_a_fixed_storage_error(), test_a_second_put_under_the_same_id_is_refused_and_keeps_the_original(), test_listing_follows_pages_in_creation_order(), test_objects_use_the_documented_layout() (+15 more)

### Community 83 - "changes.py"
Cohesion: 0.05
Nodes (7): ChangeStore, ChangeUnitOfWork, CodeChangeRequest, MemoryChangeStore, MemoryChangeUow, _State, lost()

### Community 84 - "CodeChangeService"
Cohesion: 0.08
Nodes (21): CodeChangeService, retry_concurrent(), ActiveAttemptError, ChangeNotFoundError, ImmutableAssignmentError, DynamoChangeUnitOfWork, test_agent_threads_are_indexed_once_in_run_order(), test_recent_attempts_come_newest_first_from_gsi2() (+13 more)

### Community 85 - "DependencyFailureCode"
Cohesion: 0.10
Nodes (53): detect_maven_project(), MavenProject, detect_node_project(), NodeProject, DependencyFailureCode, refused(), repo(), test_a_missing_root_pom_is_refused() (+45 more)

### Community 86 - "PriceTable"
Cohesion: 0.08
Nodes (32): bedrock_base_model(), CallCost, PriceTable, TokenUsage, build_price_table(), anthropic_message(), _error_response(), handler() (+24 more)

### Community 87 - "test_run_issue.py"
Cohesion: 0.11
Nodes (43): attachment_preview(), check_environment(), preflight(), story_text(), test_run_issue_preflight_prints_the_live_fix_without_registering(), _adf(), _denied(), _failed() (+35 more)

### Community 88 - "test_source_coverage.py"
Cohesion: 0.11
Nodes (44): coverage(), delete(), mod(), new(), passing(), run(), plan(), test_a_changed_module_imported_by_a_passing_test_passes() (+36 more)

### Community 89 - "test_browser_e2e_offline.py"
Cohesion: 0.08
Nodes (36): credentials_file(), image_sha(), passwords(), RealPlanner, scope_of(), status(), store(), test_a_cancellation_mid_phase_closes_the_session() (+28 more)

### Community 90 - "test_jira_webhook_simulator.py"
Cohesion: 0.07
Nodes (33): build_event(), check_story(), describe_response(), fetch_issue(), main(), printable(), RefusedError, require_loopback() (+25 more)

### Community 91 - "usage_store.py"
Cohesion: 0.07
Nodes (28): AttemptPointers, _AlreadyRecorded, _AttemptInfo, _bool(), _cost_text(), DynamoUsageStore, _Joins, _opt_str() (+20 more)

### Community 92 - "keys.py"
Cohesion: 0.10
Nodes (46): active_attempt_guard(), agent_thread(), approval(), approval_prefix(), approval_revocation(), approval_revocation_pk(), approval_use(), approval_use_pk() (+38 more)

### Community 93 - "Rig"
Cohesion: 0.07
Nodes (38): 6.2 Refusal, retry and failure paths, 6. End-to-end workflow, 5.4 Retries and failure, Failure, retry and idempotency, DeliveryOutcomeUnknownError, FailureReportError, TransientStepError, Rig (+30 more)

### Community 94 - "usage.py"
Cohesion: 0.06
Nodes (25): 6.6 Cost ledger and budget, Bedrock (staging and production), Capture, Limitations, LLM API usage and cost tracking, Persistence and idempotency, Pricing, Provider and model (+17 more)

### Community 95 - "pytest"
Cohesion: 0.09
Nodes (45): discover_repository_dependencies(), discover_dependencies_from_files(), test_a_refused_workspace_root_names_the_setting_in_the_diagnostic(), Colour, test_decimals_are_plain_strings(), test_json_documents_over_300_kb_are_refused_with_a_domain_error(), test_json_is_compact_and_keeps_key_order_and_unicode(), test_malformed_timestamps_are_corrupt() (+37 more)

### Community 96 - "Any"
Cohesion: 0.05
Nodes (30): issue_status(), main(), _Artifacts, healthy(), _post(), _status_stores(), _StatusTable, test_a_running_worker_is_reused() (+22 more)

### Community 97 - "StepResult"
Cohesion: 0.09
Nodes (9): Nodes, _out(), GateState, StepResult, WorkflowSteps, after(), after_validate(), WorkflowState (+1 more)

### Community 98 - "attachments.py"
Cohesion: 0.07
Nodes (32): media_tokens(), _note(), Budget, Candidate, check_content(), check_metadata(), context_budget_reason(), _dictionary_top_level() (+24 more)

### Community 99 - "test_execution_adapters.py"
Cohesion: 0.09
Nodes (35): Behaviour before this ADR (C2), single_toolchain(), dependency_preparation(), python_profile(), test_dependencies_that_need_network_are_reported_not_enabled(), bound_tests(), check(), Counting (+27 more)

### Community 100 - "test_lambda_package.py"
Cohesion: 0.08
Nodes (36): application_files(), archive_contents(), build_package(), check_no_secret_names(), collect_site_files(), _install_dependencies(), main(), module_closure() (+28 more)

### Community 101 - "MetadataVerifier"
Cohesion: 0.07
Nodes (30): 7.5 Dependency provisioning and egress proxy, attested_files(), _https_fetch(), _is_tls_failure(), MetadataVerifier, trust_context(), fetcher(), json_page() (+22 more)

### Community 102 - "DynamoUnitOfWork"
Cohesion: 0.07
Nodes (11): 4.4 Conditional writes, `row_version` and transactions, _and(), DynamoUnitOfWork, _Entry, TxBuilder, _Write, publish(), test_one_operation_per_item_after_an_update() (+3 more)

### Community 103 - "browser/test_evidence.py"
Cohesion: 0.10
Nodes (44): _check_pixel_stream(), _check_png(), _chunk_length_ok(), safe_page_url(), ScreenshotInvalidError, validate_screenshot_b64(), png_colours(), b64() (+36 more)

### Community 104 - "test_review_fixes.py"
Cohesion: 0.07
Nodes (34): _body_length(), parse_request(), SecretPort, artifacts(), big(), Captures, chunk(), crafted_png() (+26 more)

### Community 105 - "test_maven_dependency_preparer.py"
Cohesion: 0.10
Nodes (38): project_request(), project_request(), classify_maven_failure(), maven_settings_xml(), _tree_digest(), mounts(), FakeDocker, preparer() (+30 more)

### Community 106 - "test_java_image.py"
Cohesion: 0.08
Nodes (39): _dockerfile(), _inspect(), _manifests(), Probe, _prod(), _s(), _start(), test_a_configured_family_without_an_adapter_never_routes_to_python() (+31 more)

### Community 107 - "test_receive_webhook.py"
Cohesion: 0.09
Nodes (36): RejectionCode, VerificationResult, JiraCloudSignatureVerifier, sign(), make(), reject_code(), test_content_type_must_be_json(), test_delivery_id_missing_or_malformed_rejected() (+28 more)

### Community 108 - "test_linux_sandbox_acceptance.py"
Cohesion: 0.11
Nodes (38): _docker_run(), inspect(), _java_sandbox(), mounts(), networks(), _node_sandbox(), test_a_browser_failure_leaves_nothing_of_either_runtime_behind(), test_a_python_failure_leaves_no_browser_resources_behind() (+30 more)

### Community 109 - "jira/errors.py"
Cohesion: 0.08
Nodes (17): Flow, run(), JiraAuthenticationError, JiraIntegrationError, JiraInvalidIssueReferenceError, JiraIssueNotFoundError, JiraPermissionError, JiraRateLimitError (+9 more)

### Community 110 - "httpx"
Cohesion: 0.08
Nodes (33): CommentStatus, ReportOutcome, pat_auth(), test_only_the_one_revised_branch_can_be_patched(), body(), _connect(), _no_sleep(), no_wait_policy() (+25 more)

### Community 111 - "canonical_host"
Cohesion: 0.07
Nodes (27): _browser_policy(), canonical_host(), _embedded_ipv4(), endpoint_denials(), is_private(), parse_ip(), parse_legacy_ipv4(), valid_host_name() (+19 more)

### Community 112 - "JiraIssue"
Cohesion: 0.08
Nodes (18): JiraAttachment, JiraComment, JiraCommentList, JiraCustomField, JiraIssue, JiraProject, JiraRichText, JiraUser (+10 more)

### Community 113 - "revision_store.py"
Cohesion: 0.07
Nodes (24): 4.1 Tables, 4.2 Index usage, 4.3 Entities and key patterns, 4.5 Idempotency guards, 4.6 Transactional outbox, 4.8 TTL and retention, 4. Persistence, Clock (+16 more)

### Community 114 - "test_workflow_browser.py"
Cohesion: 0.10
Nodes (33): browser_for_phase(), _target_hosts(), _events(), test_a_cleanup_failure_after_the_agent_finished_is_still_closed_and_finished(), test_a_finished_run_logs_started_with_sorted_hosts_then_closed(), test_a_session_that_cannot_start_logs_neither_started_nor_closed(), test_an_agent_failure_is_logged_as_not_finished_and_still_propagates(), test_nothing_is_logged_without_a_provider_or_targets() (+25 more)

### Community 115 - "test_queue_stubbed.py"
Cohesion: 0.13
Nodes (40): PersistenceError, serialize_item(), failing_heartbeat(), claimed(), _client(), condition_failed(), FixedClock, job_item() (+32 more)

### Community 116 - "make_client"
Cohesion: 0.08
Nodes (31): jira_reader(), make_client(), _get(), test_backoff_is_capped(), test_connection_error_retried_then_unavailable(), test_logs_never_contain_secrets(), test_malformed_json(), test_non_json_content_type_rejected() (+23 more)

### Community 117 - "test_node_image.py"
Cohesion: 0.08
Nodes (34): _dockerfile(), _fresh_manifest_cache(), _inspect(), _manifests(), Probe, _prod(), _s(), _start() (+26 more)

### Community 118 - "ArtifactService"
Cohesion: 0.15
Nodes (33): ArtifactService, artifacts(), att(), collector(), issue(), limits(), manifest(), Reader (+25 more)

### Community 119 - "Rejection"
Cohesion: 0.10
Nodes (39): Rejection, gif(), _cand(), _cand(), _check(), _limits(), test_8000_pixels_per_side_is_the_inclusive_limit(), test_a_truncated_or_pointerless_pdf_is_corrupt() (+31 more)

### Community 120 - "targets.py"
Cohesion: 0.10
Nodes (40): BrowserTarget, extract_targets(), _label_before(), normalize_url(), NormalizedUrl, Outcome, _rank(), _redacted() (+32 more)

### Community 121 - "test_dependency_selection.py"
Cohesion: 0.11
Nodes (42): discover(), _names(), _refused(), test_a_conflict_between_requirements_and_pyproject_groups_surfaces(), test_a_dependency_bearing_or_unparseable_setup_cfg_alone_blocks(), test_a_dev_only_requirements_file_keeps_the_pyproject_selection(), test_a_hostile_setup_cfg_line_is_parsed_in_linear_time(), test_a_huge_dotted_key_is_refused_quickly() (+34 more)

### Community 122 - "test_architecture.py"
Cohesion: 0.07
Nodes (30): _imports(), test_application_depends_only_inward(), test_domain_has_no_http_or_web_imports(), test_httpx_is_a_runtime_dependency(), test_no_http_route_exposes_jira_rest(), test_no_http_write_calls_in_jira_integration(), test_the_reporter_only_adds_a_comment(), files() (+22 more)

### Community 123 - "env_contract.py"
Cohesion: 0.09
Nodes (21): main(), DotenvFile, empty_is_unset_keys(), Entry, _env_name(), EnvFileError, forbidden_when_deployed(), _markers() (+13 more)

### Community 124 - "recorded_prs"
Cohesion: 0.08
Nodes (31): draft_pr_lines(), final_lines(), monitor(), Plan, recorded_prs(), RecordedPr, Snapshot, summary() (+23 more)

### Community 125 - "DurableJiraReporter"
Cohesion: 0.07
Nodes (7): _final(), 5.7 Dead hooks and maintenance, DurableJiraReporter, JiraReportStore, _Missing, ReportClaim, ReportState

### Community 126 - "test_result_capture_fix_wave2.py"
Cohesion: 0.12
Nodes (36): id_hashes(), _baseline(), _collect(), _extract(), _partial(), test_a_baseline_with_collection_errors_keeps_the_files_that_collected(), test_a_change_that_repairs_a_collection_error_passes(), test_a_changed_plugin_file_or_an_incomplete_plugin_list_forces_the_check() (+28 more)

### Community 127 - "build_browser_tools"
Cohesion: 0.09
Nodes (36): 15. Slice 3: agent tools, Story targets and worker wiring (implemented), 7. Agent tools (smallest surface), allowed_origins(), build_browser_tools(), browser_click(), browser_console(), render(), lines() (+28 more)

### Community 128 - "aws_lambda_function.webhook"
Cohesion: 0.09
Nodes (43): aws_apigatewayv2_api.webhook, aws_apigatewayv2_integration.webhook, aws_apigatewayv2_route.jira, aws_apigatewayv2_stage.default, aws_cloudwatch_log_group.function, aws_iam_role_policy.webhook, aws_iam_role_policy.webhook_secret, aws_iam_role.webhook (+35 more)

### Community 129 - "test_portable_paths.py"
Cohesion: 0.10
Nodes (33): find_repository_root(), repository_root(), ensure_private_root(), _refuse(), storage_root_diagnostic(), checkout(), make_checkout(), notes() (+25 more)

### Community 130 - "FakeGitHub"
Cohesion: 0.11
Nodes (4): forward_head(), is_upgrade(), Request, FakeGitHub

### Community 131 - "mapper.py"
Cohesion: 0.10
Nodes (34): _custom_field(), _internal_note(), _is_option(), map_attachments(), map_comment(), map_issue(), map_project(), map_user() (+26 more)

### Community 132 - "test_llm_provider.py"
Cohesion: 0.11
Nodes (31): require_worker_environment(), build_chat_model(), bedrock(), floci_bedrock(), s(), test_an_empty_bedrock_endpoint_means_real_bedrock(), test_anthropic_builds_the_claude_api_model_without_a_network_call(), test_anthropic_retries_rate_limits_within_the_policy() (+23 more)

### Community 133 - "test_intake_resolution.py"
Cohesion: 0.11
Nodes (26): repo_state(), ScriptedAccess, mapping_item(), live_coordinator(), test_children_follow_dependencies_then_the_declared_order(), test_every_child_carries_the_target_the_live_check_authorised(), test_more_repositories_than_the_limit_are_refused_without_extra_requests(), test_one_bad_reference_fails_the_whole_story_before_any_child() (+18 more)

### Community 134 - "org.junit.jupiter.api.Test"
Cohesion: 0.06
Nodes (14): Calculator, CalculatorTest, Calculator, CalculatorTest, Calculator, CalculatorTest, Calculator, CalculatorTest (+6 more)

### Community 136 - "attachment_files.py"
Cohesion: 0.07
Nodes (23): Failure policy, Reason codes (prompt and Jira report show the code as is), encrypted_pdf(), objstm_pdf(), pdf(), webp(), zip_bomb_pdf(), _attachment() (+15 more)

### Community 137 - "LocalFilesystemArtifactStore"
Cohesion: 0.10
Nodes (17): ArtifactStorageError, LocalFilesystemArtifactStore, artifacts(), artifacts(), backdoor(), files_of(), FilesystemBackdoor, root() (+9 more)

### Community 138 - "LlmCallRecord"
Cohesion: 0.09
Nodes (21): CostQuery, CostRow, _line(), session_summary(), task_report(), Totals, totals(), LlmCallRecord (+13 more)

### Community 139 - "ReferenceRefusedError"
Cohesion: 0.09
Nodes (28): ReferenceRefusedError, fetcher(), ok(), test_a_configured_redirect_limit_is_honoured(), once(), test_a_configured_url_cap_is_enforced_and_stated_in_the_tool_description(), handler(), test_a_host_resolving_to_public_and_private_addresses_is_refused() (+20 more)

### Community 140 - "test_slice4_config.py"
Cohesion: 0.11
Nodes (29): build_browser_provider(), settings(), test_a_deployment_that_configured_no_browser_image_starts_without_a_browser(), test_an_issue_without_a_website_never_needs_the_browser_image(), test_the_browser_is_on_by_default(), clean_environment(), settings(), test_a_credentials_file_with_wrong_permissions_stops_start_up() (+21 more)

### Community 141 - "test_publisher_revision.py"
Cohesion: 0.10
Nodes (28): commit_identity(), CommitIdentity, client(), handle(), PublishRig, commits(), settings(), test_an_invalid_identity_email_is_refused_without_echoing_it() (+20 more)

### Community 142 - "FakeDriver"
Cohesion: 0.14
Nodes (26): FakeDriver, one(), req(), run(), test_bad_arguments(), test_bad_ids_are_invalid_request_with_null_id(), test_close_ends_the_loop_and_later_requests_are_not_answered(), test_driver_errors_keep_their_code() (+18 more)

### Community 143 - "source_coverage.py"
Cohesion: 0.08
Nodes (23): _ancestors(), _beside(), classify(), _computed_import(), evaluate(), Evidence, import_targets(), _imports() (+15 more)

### Community 144 - "test_pytest_env.py"
Cohesion: 0.13
Nodes (32): 7.4.1 Pytest plugins, pytest_env(), _repository_mentions(), install(), addopts(), async_project(), container_env(), dist() (+24 more)

### Community 145 - "pipeline.py"
Cohesion: 0.13
Nodes (24): _junit(), _terraform(), CommandResult, GateResult, GateSpec, document_hashes(), _block(), _cases() (+16 more)

### Community 146 - "SandboxLimits"
Cohesion: 0.08
Nodes (18): sandbox_run_argv(), SandboxLimits, SandboxManager, sandbox(), test_a_bundled_plugin_runs_async_tests_in_validation_and_the_sandbox(), box(), docker_run(), normalise() (+10 more)

### Community 147 - "aws_local_test.py"
Cohesion: 0.11
Nodes (19): check(), check_instance(), check_resources(), check_sandbox(), check_webhook_to_worker(), post(), check_worker(), Instance (+11 more)

### Community 148 - "test_reference_hosts.py"
Cohesion: 0.10
Nodes (30): _hosts(), load_reference_sources(), ReferenceSources, hop(), _public(), site(), handler(), test_a_chain_of_listed_hosts_is_followed() (+22 more)

### Community 149 - "browser/runner.py"
Cohesion: 0.08
Nodes (20): _changes_state(), _fixed_point(), _host_of(), _key_names(), _line(), main(), _origin_of(), _origin_path() (+12 more)

### Community 150 - "unit/test_composition.py"
Cohesion: 0.09
Nodes (21): build_jira_reader(), test_composition_wires_one_auth_object_and_least_privilege(), describe(), floci_settings(), stub_tables(), test_a_failing_workspace_reaper_does_not_abort_worker_startup(), test_intake_builds_the_dynamodb_webhook_repository_and_no_sqs_or_s3_client(), test_startup_warns_when_automatic_mode_cannot_approve_final() (+13 more)

### Community 151 - "test_change_store_dynamo.py"
Cohesion: 0.12
Nodes (27): attempt_at_plan_approval(), calls(), collection(), seed_request(), service(), StepClock, test_a_base_commit_change_is_refused(), test_a_lost_race_on_the_attempt_is_a_concurrent_modification() (+19 more)

### Community 152 - "test_execution_image.py"
Cohesion: 0.10
Nodes (25): _dockerfile(), FakeDocker, LabelledDocker, launcher_protocol(), _run(), _settings(), test_an_image_built_before_the_result_protocol_is_outdated_and_rebuilt(), test_an_image_with_the_current_protocol_is_present_and_not_rebuilt() (+17 more)

### Community 153 - "test_makefile.py"
Cohesion: 0.13
Nodes (30): _cli(), _parsed(), _phony(), _recipe(), _repo_make(), _targets(), test_acceptance_cleans_up_on_any_exit(), test_approval_key_prints_a_new_key_and_writes_nothing() (+22 more)

### Community 154 - "safety.py"
Cohesion: 0.12
Nodes (25): AcceptanceError, GitInfo, credentials_are_dummy(), _git(), inspect_safety(), _load(), _place(), _primary() (+17 more)

### Community 155 - "GitHubAuthError"
Cohesion: 0.09
Nodes (13): _document(), run_github(), _text(), _verify(), GitHubAuthError, rate_limited(), valid_token(), GitHubAccessVerifier (+5 more)

### Community 156 - "ArtifactStore"
Cohesion: 0.13
Nodes (5): ArtifactStore, TestS3StoreContract, ArtifactBackdoor, ArtifactStoreContract, TestFilesystemStoreContract

### Community 157 - "test_delivery_eligibility.py"
Cohesion: 0.14
Nodes (28): CommandSpec, Indexing, Limits, _Strict, _evidence(), passed(), baseline(), refusals() (+20 more)

### Community 158 - "test_resolver_tls_docker.py"
Cohesion: 0.09
Nodes (17): _drain(), _feed(), EgressViaTestNetwork, Index, Pki, _preparer(), RecordingRunner, _request() (+9 more)

### Community 159 - "test_java_image_docker.py"
Cohesion: 0.09
Nodes (24): check_image_present(), _image_missing(), _docker(), docker_ready(), _exec(), sandbox(), test_a_python_image_is_never_taken_for_the_java_image(), test_the_container_environment_is_the_toolchain_environment() (+16 more)

### Community 160 - "test_delivery_evidence.py"
Cohesion: 0.13
Nodes (31): honest(), runs_tests(), on_run(), run(), automatic(), awaiting_final(), kinds(), _legacy() (+23 more)

### Community 161 - "test_artifact_service.py"
Cohesion: 0.08
Nodes (20): ArtifactError, ArtifactRedactionError, ArtifactTooLargeError, redact_text(), prepare_for_storage(), _Doc, service(), test_a_fine_grained_pat_is_redacted_from_artifact_text() (+12 more)

### Community 162 - "json_response"
Cohesion: 0.15
Nodes (30): comment_payload(), comments_page(), json_response(), user(), _reader(), test_bad_comment_page_shape(), test_comment_total_cap_marks_truncation(), handler() (+22 more)

### Community 163 - "test_model_fallback.py"
Cohesion: 0.11
Nodes (21): 6.5 Model providers, tool(), build_fallback_model(), anthropic_over_fake_http(), answer(), down(), note(), plan_answer() (+13 more)

### Community 164 - "test_validation_comment_lines.py"
Cohesion: 0.08
Nodes (23): blocked_by_validation(), blocked_notice(), branch_exists_line(), branch_rejected_line(), conflict_line(), pull_request_exists_line(), safe_line(), validation_detail() (+15 more)

### Community 165 - "CommandKind"
Cohesion: 0.09
Nodes (28): CommandKind, _command(), _command(), _pairs(), _stdin(), test_a_baseline_collect_only_request_is_marked_in_the_request(), test_a_captured_test_command_runs_through_the_launcher(), test_a_child_that_never_reads_stdin_does_not_hang_the_runner() (+20 more)

### Community 166 - "ManifestError"
Cohesion: 0.13
Nodes (24): load_release_manifest(), ManifestError, gone(), gone(), gone(), gone(), Docker, _load() (+16 more)

### Community 167 - "test_collector.py"
Cohesion: 0.15
Nodes (23): artifacts(), _att(), _collector(), _issue(), _Reader, scope(), test_a_missing_or_corrupt_stored_blob_is_fetched_again_not_failed_forever(), test_a_second_phase_reuses_the_stored_files_without_downloading() (+15 more)

### Community 168 - "Decision"
Cohesion: 0.16
Nodes (26): Decision, check(), compiled(), compiler(), manifest_of(), refusals(), test_a_body_over_the_size_limit_is_still_rejected(), test_a_changed_test_file_fails_before_anything_runs() (+18 more)

### Community 169 - "ResolverRoute"
Cohesion: 0.10
Nodes (19): ResolverEgressPort, ResolverRoute, entries(), recover(), root(), run_worker(), test_a_crash_after_publication_is_reused_after_verification(), test_a_crash_before_publication_leaves_nothing_usable() (+11 more)

### Community 170 - "test_java_checks_docker.py"
Cohesion: 0.19
Nodes (28): _aica(), aica_before(), _check(), _codes(), _command(), _docker(), docker_ready(), _exec() (+20 more)

### Community 171 - "fetcher.py"
Cohesion: 0.09
Nodes (14): host_allowed(), normalize_host(), url_refusal(), default_gateways(), decide(), global_addresses(), handle(), log() (+6 more)

### Community 172 - "aws/outputs.tf"
Cohesion: 0.10
Nodes (32): aws_cloudwatch_log_group.worker, aws_cloudwatch_metric_alarm.jobs_dlq, aws_dynamodb_table.this, aws_iam_role_policy.worker, aws_s3_bucket_lifecycle_configuration.this, aws_s3_bucket_public_access_block.this, aws_s3_bucket_server_side_encryption_configuration.this, aws_s3_bucket.this (+24 more)

### Community 173 - "test_checkpointer_dynamo.py"
Cohesion: 0.10
Nodes (11): _blob_graph(), BlobState, _config(), env(), Env, _payload(), test_checkpoints_expire_after_the_configured_retention(), test_floci_enforces_the_dynamodb_item_size_limit() (+3 more)

### Community 174 - "test_resolver_tls.py"
Cohesion: 0.13
Nodes (25): classify_resolver_failure(), ca_file(), _env(), FakeDocker, _mounts(), _pem_certificate(), _preparer(), _req() (+17 more)

### Community 175 - "test_image_identity.py"
Cohesion: 0.09
Nodes (20): _has_digest(), image_identity_state(), Docker, _settings(), test_a_different_image_id_is_a_mismatch(), test_a_digest_reference_must_be_among_the_local_image_repo_digests(), test_a_matching_image_id_is_verified_by_inspecting_the_id_itself(), test_a_null_repo_digest_list_is_an_empty_list_not_a_mismatch_for_an_id_pin() (+12 more)

### Community 176 - "test_settings.py"
Cohesion: 0.13
Nodes (28): s(), test_a_deployed_worker_or_cli_loads_without_the_webhook_keys(), test_a_shells_aws_variables_never_configure_the_application(), test_aws_defaults_name_the_local_resources(), test_aws_resource_names_are_validated(), test_configured_github_outside_development_and_test_requires_a_manual_final_gate(), test_cost_settings_are_read_from_the_environment(), test_cost_settings_default_to_the_documented_values() (+20 more)

### Community 177 - "ConfigurationError"
Cohesion: 0.10
Nodes (21): Branch names, Settings you set, 19. Browser image release identity (implemented; the manifest `release/browser-image.json` is committed), _browser_image(), browser_in_use(), _browser_manifest(), _image(), _release_enforced() (+13 more)

### Community 178 - "test_token.py"
Cohesion: 0.09
Nodes (19): build_github_auth(), s(), test_a_malformed_token_is_refused_without_echoing_it(), test_a_missing_or_empty_token_builds_no_github_client(), test_the_token_never_reaches_repr_logs_or_pickles(), settings(), test_a_classic_token_is_accepted(), test_the_credential_object_knows_which_kind_it_holds() (+11 more)

### Community 179 - "test_commit_subject.py"
Cohesion: 0.10
Nodes (22): commit_message(), commit_subject(), _described(), _fallback(), _one_line(), pull_request_title(), _message(), test_a_key_prefix_repeated_by_the_model_is_stripped() (+14 more)

### Community 180 - "test_browser_release.py"
Cohesion: 0.17
Nodes (23): load_browser_release_manifest(), _fresh_cache(), _image_of(), _manifest(), Probe, _settings(), _start(), test_a_local_image_that_is_not_the_approved_artifact_is_refused() (+15 more)

### Community 181 - "FakeContext"
Cohesion: 0.07
Nodes (7): FakeBrowser, FakeContext, FakeGuard, _Loc, __aenter__(), _targets(), test_a_second_submit_url_with_another_or_state_changing_query_is_refused()

### Community 182 - "test_blocked_validation.py"
Cohesion: 0.14
Nodes (20): assert_blocked_without_delivery(), bad(), FailingAfterImplementation, implement(), kinds(), on_test(), rig_with(), run() (+12 more)

### Community 183 - "test_graphify_hook.py"
Cohesion: 0.20
Nodes (22): repo(), Repo, runs(), test_added_renamed_and_deleted_files_are_reflected(), test_check_fails_when_graphify_fails(), test_check_passes_when_fresh_and_fails_when_stale(), test_commit_all_flag_includes_the_refreshed_graph(), test_commit_without_source_changes_does_not_rebuild() (+14 more)

### Community 184 - "find_secrets"
Cohesion: 0.11
Nodes (16): build_reference_tool(), build_search_tool(), find_secrets(), SecretFinding, ReferenceFetcher, ReferenceSearcher, SearchHit, SearchResult (+8 more)

### Community 185 - "CommentJira"
Cohesion: 0.15
Nodes (24): marker(), report_text(), CommentJira, Rig, test_a_200_posts_once_with_the_marker_and_settles_posted(), test_a_429_waits_retry_after_then_posts_after_checking_for_the_marker(), test_a_comment_by_someone_else_carrying_the_marker_does_not_suppress_the_report(), test_a_failed_lookup_never_posts_blindly() (+16 more)

### Community 186 - "webhook_repository.py"
Cohesion: 0.11
Nodes (10): DeliveryIdReused, ReceivedDelivery, _comment_taken(), _CommentTaken, _delivery_exists(), _DeliveryExists, _issue_taken(), _IssueTaken (+2 more)

### Community 187 - "_SafeRepoReader"
Cohesion: 0.09
Nodes (8): DirEntry, _dir_entry(), _SafeRepoReader, toml_keys_too_deep(), validate_manifest_relpath(), _directory_tree(), MappingRepoReader, test_the_toml_guard_accepts_normal_toml()

### Community 188 - "test_stored_target.py"
Cohesion: 0.12
Nodes (17): StoredArtifact, ArtifactIntegrityError, RefusingPublisher, run(), test_a_branch_pushed_by_an_earlier_delivery_run_is_still_named(), test_a_failure_after_the_branch_was_pushed_names_the_branch(), test_a_failure_before_any_branch_still_says_no_branch_exists(), test_a_grant_revoked_before_publishing_reaches_no_publisher() (+9 more)

### Community 189 - "ResolverEgress"
Cohesion: 0.12
Nodes (16): ResolverEgress, _index_reachable(), _ok(), _requirements(), test_a_proxy_left_by_a_sigkilled_worker_is_removed_by_the_next_route(), test_resolver_route_allows_only_the_index_through_the_proxy(), test_the_resolver_egress_proxy_is_bounded_in_cpu_swap_and_open_files(), Docker (+8 more)

### Community 190 - "execution_references.py"
Cohesion: 0.14
Nodes (17): _aliases(), _argument(), _checked(), _dotted(), _hides_failure(), _ignored(), _literal(), _may_not_pass() (+9 more)

### Community 191 - "test_env_scripts.py"
Cohesion: 0.23
Nodes (25): assert_no_values(), files(), run(), test_a_file_that_is_not_utf8_is_reported_by_path_only(), test_an_advanced_setting_is_known_and_survives_a_sync(), test_an_empty_required_key_counts_as_missing(), test_an_unclosed_quote_never_turns_value_lines_into_key_names(), test_apply_backs_up_and_rewrites_with_the_example_comments() (+17 more)

### Community 192 - "graphify-validation.yml"
Cohesion: 0.08
Nodes (30): concurrency, cancel-in-progress, group, if, runs-on, steps, timeout-minutes, jobs (+22 more)

### Community 193 - "test_local_status.py"
Cohesion: 0.16
Nodes (20): main(), _client(), _default_queue_name(), _missing(), _outbox_client(), _queue_stub(), _queue_with(), _Stub (+12 more)

### Community 194 - "test_release_enforcement.py"
Cohesion: 0.19
Nodes (19): ReleaseManifest, _fresh_manifest_cache(), _manifest(), _no_manifest(), Probe, _prod(), _start(), test_a_local_image_that_is_not_the_approved_artifact_is_refused() (+11 more)

### Community 195 - "._call"
Cohesion: 0.14
Nodes (7): resolve_failure(), deserialize_item(), expression_args(), _failure_args(), _single(), on_condition(), on_condition()

### Community 196 - "test_revision_webhook.py"
Cohesion: 0.17
Nodes (21): adf(), comment_payload(), policy(), send(), story_known(), test_a_comment_event_without_its_issue_or_comment_is_refused(), test_a_comment_in_another_project_is_out_of_scope(), test_a_comment_on_a_story_without_a_request_is_ignored() (+13 more)

### Community 197 - "make_runtime"
Cohesion: 0.13
Nodes (21): sha(), make_runtime(), work_tree_edited(), answer(), cmd(), _input(), baseline(), outcome_for() (+13 more)

### Community 198 - "Architecture decisions (owner-approved 2026-11-25)"
Cohesion: 0.07
Nodes (30): Amendments (2026-11-25, owner-approved), Architecture decisions (owner-approved 2026-11-25), Execution sandbox acceptance (2026-12-09), Java adapter (2026-12-15), Local AWS emulator (2026-11-27), Multi-repository, research and cost guards (2026-11-26), Persistence on DynamoDB, SQS and S3 (2026-11-27), Platform test result capture (2026-12-05) (+22 more)

### Community 199 - "AI Code Change Agent: Low-Level Design"
Cohesion: 0.08
Nodes (28): 7.1 Local (development and test), 7.2 Staging and production, 7. Infrastructure, 10. Artifact storage, 11.1 Request lifecycle, 11.2 Job lifecycle (`JobStatus`), 11.3 Attempt lifecycle (`AttemptStatus`), 11.4 Durable Jira report lifecycle (`ReportState`) (+20 more)

### Community 200 - "ResumeHandler"
Cohesion: 0.08
Nodes (7): 6.1 LangGraph workflow graph, intake_report_id(), _not_started(), ResumeHandler, CheckpointExpiredError, handler(), Paused

### Community 201 - "environment"
Cohesion: 0.07
Nodes (29): name, FLOCI_DEFAULT_REGION, FLOCI_SERVICES_DOCKER_NETWORK, FLOCI_SERVICES_UI_BIND_ADDRESS, FLOCI_SERVICES_UI_IMAGE, FLOCI_STORAGE_MODE, FLOCI_STORAGE_PERSISTENT_PATH, FLOCI_STORAGE_SERVICES_DYNAMODB_ITEM_LAYOUT (+21 more)

### Community 202 - "test_execution_release_candidate.py"
Cohesion: 0.16
Nodes (21): build_candidate(), main(), browser_docker(), docker(), run(), test_a_browser_image_with_another_playwright_version_is_refused(), test_a_hanging_browser_version_read_is_refused(), test_a_java_candidate_the_java_manifest_would_refuse_is_not_written() (+13 more)

### Community 203 - "acca_pytest_launcher.py"
Cohesion: 0.11
Nodes (11): encode_frame(), _fail(), id_hash(), id_key(), ids_digest(), _inside(), main(), node_hash() (+3 more)

### Community 204 - "lambda_handler"
Cohesion: 0.11
Nodes (16): 1.1 Package tree, 1.2 Entry points, 1. Repository and module architecture, WebhookResult, error_body(), result_body(), _event_parts(), _headers() (+8 more)

### Community 205 - "test_issue_targets.py"
Cohesion: 0.10
Nodes (18): 10. Local POC demo on Floci, StoryBrowserTarget, acceptance_criteria(), Story, story_of(), with_browser_targets(), story(), test_a_story_without_a_url_is_unchanged() (+10 more)

### Community 206 - "browser-image-release.yml"
Cohesion: 0.07
Nodes (28): concurrency, cancel-in-progress, group, defaults, run, BUILDX_NO_DEFAULT_ATTESTATIONS, REFERENCE, jobs (+20 more)

### Community 207 - "node-image-release.yml"
Cohesion: 0.07
Nodes (28): concurrency, cancel-in-progress, group, defaults, run, BUILDX_NO_DEFAULT_ATTESTATIONS, REFERENCE, jobs (+20 more)

### Community 208 - "HttpReferenceFetcher"
Cohesion: 0.09
Nodes (9): ReferenceDocument, address_is_public(), HttpReferenceFetcher, _resolve(), test_a_hostile_content_type_is_replaced_and_stays_inside_the_frame(), test_every_redirect_hop_is_checked_against_the_allow_list(), test_html_with_megabytes_of_head_scripts_still_yields_its_body_text(), public() (+1 more)

### Community 209 - "Path"
Cohesion: 0.11
Nodes (18): _sandbox(), _swap_on_open(), test_a_crash_mid_write_leaves_no_partial_file(), test_a_directory_replaced_by_a_file_mid_scan_is_skipped(), test_a_directory_swapped_for_a_symlink_mid_scan_is_never_followed(), test_a_post_command_breach_refuses_every_later_command(), test_a_sparse_file_counts_what_it_allocates_not_its_apparent_size(), test_a_validation_command_growing_past_the_limit_is_killed_by_name() (+10 more)

### Community 210 - "test_repair_cycles.py"
Cohesion: 0.19
Nodes (20): assert_not_delivered(), automatic(), bad(), kinds(), run(), test_a_change_that_passes_first_time_spends_no_repair_cycle(), test_a_failed_run_still_records_its_usage(), implement() (+12 more)

### Community 211 - "read_file"
Cohesion: 0.10
Nodes (13): UnsupportedEntryError, delete_file(), _disk_bytes(), exists_regular(), free_bytes(), manifest(), measure_tree(), scan() (+5 more)

### Community 212 - "local_status.py"
Cohesion: 0.13
Nodes (14): Deployment, ngrok_command(), app_table_name(), _depths(), floci(), idle(), infra(), job_queue_name() (+6 more)

### Community 213 - "HostAddresses"
Cohesion: 0.11
Nodes (11): host_name_addresses(), HostAddresses, HostLookupError, failing(), test_a_failing_lookup_keeps_the_proxy_refusing(), test_a_host_name_that_does_not_exist_is_skipped(), test_an_unanswered_host_name_lookup_is_a_failure_not_an_empty_answer(), test_main_reports_ready_only_after_the_host_lookup_completed() (+3 more)

### Community 214 - "test_pipeline.py"
Cohesion: 0.20
Nodes (16): checkbox_state(), h2_status(), test_a_marked_checkbox_is_still_not_granted_by_the_pipeline(), test_a_passing_report_does_not_authorize_anthropic_github_aws_or_h2(), FakeRunner, git_info(), settings(), test_a_changed_owner_document_blocks_the_run() (+8 more)

### Community 215 - "GateStatus"
Cohesion: 0.20
Nodes (21): decide(), GateStatus, _filled(), _gate(), _replace(), test_a_blocked_mandatory_gate_is_blocked(), test_a_complete_local_pass_is_approved(), test_a_duplicate_gate_is_incomplete() (+13 more)

### Community 216 - "Duplex"
Cohesion: 0.08
Nodes (5): Duplex, _ProcessDuplex, Spawner, SubprocessSpawner, test_subprocess_spawner_exchanges_lines_with_a_real_process()

### Community 217 - "s3.py"
Cohesion: 0.13
Nodes (11): _mapped(), _error_code(), list_keys(), put_if_absent(), read_bounded(), S3ObjectExists, S3ObjectMissing, S3ObjectTooLarge (+3 more)

### Community 218 - "JiraOutcomeReporter"
Cohesion: 0.11
Nodes (8): 9. Durable Jira reporting, _adf(), _adf_text(), _classify(), JiraOutcomeReporter, _retry_after(), jira_reporter(), test_adf_always_has_a_block_node_even_for_blank_text()

### Community 219 - "aws/variables.tf"
Cohesion: 0.16
Nodes (25): aws_instance.worker, data.aws_ssm_parameter.ubuntu, local.worker_environment, module.webhook, var.ami_id, var.app_env, var.associate_public_ip_address, var.aws_region (+17 more)

### Community 220 - "CliStores"
Cohesion: 0.15
Nodes (12): _changes(), _costs(), _jobs(), _line_buffered_output(), _report_row(), when(), _reports(), run() (+4 more)

### Community 221 - "release_manifest.py"
Cohesion: 0.11
Nodes (12): _java_release_manifest(), _node_release_manifest(), _ImageManifest, JavaReleaseManifest, _load(), load_java_release_manifest(), load_node_release_manifest(), _no_duplicates() (+4 more)

### Community 222 - "test_private_policy.py"
Cohesion: 0.14
Nodes (18): test_every_resolved_address_is_checked_so_a_mixed_answer_is_refused(), judged(), parse_policy(), policy_for(), test_a_named_host_cannot_move_to_other_private_addresses_during_the_session(), test_a_private_address_the_issue_does_not_name_is_refused(), test_a_target_of_the_issue_may_resolve_to_any_private_form(), test_a_target_that_also_resolves_publicly_may_not_reach_private_addresses() (+10 more)

### Community 223 - "Page"
Cohesion: 0.16
Nodes (18): fetch(), comment_page_items(), collect_pages(), Page, test_a_page_cannot_flood_the_model_with_a_giant_title_or_url(), test_a_popup_is_closed_but_the_main_page_is_not(), _fetcher(), fetch() (+10 more)

### Community 224 - "test_reference_search.py"
Cohesion: 0.18
Nodes (14): AnthropicDocumentSearch, FakeMessages, provider(), result_block(), test_a_billed_search_error_is_recorded_and_refused_to_the_agent(), test_a_search_error_object_is_refused(), test_official_documentation_ranks_before_registries_and_raw_sources(), test_only_https_urls_on_allowed_hosts_are_returned_with_a_timestamp() (+6 more)

### Community 225 - "test_browser_login_redirect_docker.py"
Cohesion: 0.14
Nodes (13): _requirements(), bodies(), login(), _requirements(), test_a_307_or_308_answer_to_the_login_post_never_repeats_the_password(), test_a_get_redirect_chain_to_a_state_changing_path_never_reaches_it(), test_a_redirect_of_the_login_post_to_a_state_changing_path_is_not_followed(), test_a_second_submit_button_with_a_state_changing_query_makes_it_no_login_form() (+5 more)

### Community 226 - "test_teardown_shield.py"
Cohesion: 0.15
Nodes (12): drain_teardowns(), tear_down(), _teardown_done(), Runtime, Sandboxes, test_a_second_cancellation_cannot_interrupt_the_teardown(), test_a_teardown_cut_off_by_cancellation_can_be_awaited_before_the_loop_closes(), test_both_steps_run_in_order() (+4 more)

### Community 227 - "_env.sh"
Cohesion: 0.15
Nodes (20): ensure_queue(), queue_attribute(), 10-sqs.sh script, 20-s3.sh script, create_table(), ensure_table(), gsi_layout(), 60-dynamodb.sh script (+12 more)

### Community 228 - "Result"
Cohesion: 0.17
Nodes (7): BrowserDriver, _dispatch(), _error(), _handle(), _send(), serve(), go()

### Community 229 - "jira_reports.py"
Cohesion: 0.12
Nodes (9): rig(), test_a_permanent_failure_is_recorded_once(), test_a_report_is_stored_before_the_post_and_settles_out_of_the_retry_index(), test_a_stale_claim_is_recovered_once_and_concurrent_claims_get_one_winner(), test_cancel_settles_only_a_pending_report(), test_requeue_refuses_a_cancelled_report(), test_requeue_sends_only_a_permanent_failure_back_to_the_retry_index(), test_transient_rounds_are_retried_from_the_index_and_bounded() (+1 more)

### Community 230 - "test_node_checks_docker.py"
Cohesion: 0.18
Nodes (15): _check(), baseline(), _docker(), docker_ready(), _pkg(), test_a_failing_lint_is_blamed_on_the_change_only_when_the_base_passes(), test_a_js_file_with_jsx_defers_to_the_repository_script(), test_a_jsx_change_is_judged_by_the_repository_lint_script_in_the_sandbox() (+7 more)

### Community 231 - "test_paths_fs_policy.py"
Cohesion: 0.13
Nodes (14): DirectoryBaseline, base(), test_a_fifo_in_a_tree_never_blocks_a_read_or_a_write(), test_create_never_overwrites_and_modify_needs_an_existing_file(), test_directory_baseline_refuses_symlinks_and_oversize_trees(), test_directory_baseline_streams_files_and_skips_git(), test_manifest_limits(), test_ordinary_paths_are_not_protected() (+6 more)

### Community 232 - "test_verify_cli.py"
Cohesion: 0.17
Nodes (12): hub(), run(), settings(), test_a_missing_or_invalid_pat_fails_without_echoing_it(), test_a_next_page_on_another_host_is_refused(), test_a_transport_failure_is_sanitised(), test_an_unparseable_next_link_is_a_typed_failure_without_a_traceback(), test_json_output_is_one_document_without_the_token() (+4 more)

### Community 233 - "jira_report_store.py"
Cohesion: 0.14
Nodes (6): ReportRecord, encode_epoch_seconds(), DynamoJiraReportStore, _record(), _Refused, _ts()

### Community 234 - "node_project.py"
Cohesion: 0.17
Nodes (14): _bound(), _check_engines(), has_check_script(), _json_object(), _lower(), _names(), _next(), node_range_allows() (+6 more)

### Community 235 - "Multi-repository issues"
Cohesion: 0.09
Nodes (23): Choosing repositories: Summary keywords, Create a multi-repository issue, Cross-repository contracts, Declaration format, Description annotations (optional), Design, Example 1: one repository, Example 2: two independent repositories (+15 more)

### Community 236 - "test_report_attachment_section.py"
Cohesion: 0.19
Nodes (11): AttachmentNote, attachment_report_section(), _shown_type(), _Attachments, _report(), _rig(), test_an_unreadable_manifest_does_not_block_the_report(), test_an_untrusted_mime_type_is_shown_only_as_a_plain_type() (+3 more)

### Community 237 - "doctor.py"
Cohesion: 0.18
Nodes (11): arch_label(), ca_status(), check_docker(), check_uv(), classify_error(), default_run(), find_python(), find_tool() (+3 more)

### Community 238 - "test_node_dependency_toolchain.py"
Cohesion: 0.19
Nodes (14): decode_inputs(), encode_inputs(), FakePreparer, project(), tarball(), test_a_bundle_without_a_preparer_is_unavailable_and_nothing_is_a_no_op(), test_an_unsupported_project_is_refused_with_a_fixed_code(), test_every_ecosystem_takes_the_same_discovery_and_bundle_path() (+6 more)

### Community 239 - "test_dependency_bundle_docker.py"
Cohesion: 0.15
Nodes (11): validate_requests(), dependency_args(), _ok(), preparer(), _requirements(), sandbox(), sandbox_without_bundle(), test_projects_with_very_large_index_pages_are_verified() (+3 more)

### Community 240 - "test_workspace_limits_docker.py"
Cohesion: 0.22
Nodes (13): assert_hardened(), Box, box(), _docker(), docker_ready(), inspect(), make(), sandbox() (+5 more)

### Community 241 - "test_agent_integration.py"
Cohesion: 0.15
Nodes (11): build(), captured(), _Session, settings(), test_a_disabled_browser_builds_nothing_and_there_is_no_website_allowlist(), test_browser_tools_are_added_to_the_same_agent_next_to_the_other_tools(), test_implementation_task_carries_the_browser_block_too(), test_invalid_browser_settings_are_refused() (+3 more)

### Community 242 - "test_execution_references.py"
Cohesion: 0.20
Nodes (18): check(), run(), test_a_deleted_module_still_loaded_by_name_is_blocked(), test_a_hidden_assertion_or_an_aliased_block_is_not_evidence(), test_a_launch_inside_a_test_that_cannot_pass_is_not_evidence(), test_a_literal_dynamic_reference_links_the_module(), test_a_load_whose_failure_is_expected_or_swallowed_is_not_evidence(), test_a_test_helper_that_runs_the_command_counts() (+10 more)

### Community 243 - "DockerSandbox"
Cohesion: 0.14
Nodes (5): Compatibility test, DockerSandbox, _run_capped(), start(), test_the_planning_sandbox_cannot_change_the_workspace()

### Community 244 - "Advanced: the default is fine"
Cohesion: 0.10
Nodes (18): 6.1 Approval gates, Advanced: the default is fine, Agent loop semantics, Budgets and limits, Common (all processes), Configuration (environment contract), GitHub, Jira REST (+10 more)

### Community 245 - "DynamoDB data model, job model and checkpointer"
Cohesion: 0.10
Nodes (21): 10.1 DynamoDB (`docs/services/dynamodb.md` at 2.5.0), 10.2 SQS and S3 (used by the job model and artifact store), 10.3 Bedrock Runtime (`docs/services/bedrock-runtime.md` at 2.5.0), 10.4 Gaps to design and test around, 10. Floci 2.5.0 verification, 11. LLM modes, 12. Where data lives, 13. Cost (+13 more)

### Community 246 - "Local end-to-end run: one real Jira issue, one command"
Cohesion: 0.10
Nodes (21): Approval signing key, Approvals, reports and failed jobs, Command reference, Dry run, then the real run, Duplicates, `.env` settings for a real run, Issue Summary, Jira issues, runs and results (+13 more)

### Community 247 - "test_checkpointer.py"
Cohesion: 0.16
Nodes (10): _build(), _plan(), RecordingSaver, test_a_checkpoint_with_an_implementation_plan_round_trips_without_a_warning(), test_the_built_saver_uses_the_allow_listed_serializer_everywhere(), test_the_checkpoint_ttl_follows_acca_checkpoint_ttl_days(), test_the_local_saver_uses_the_app_session_and_the_floci_endpoint_for_s3(), test_the_runner_builds_short_thread_ids() (+2 more)

### Community 248 - "RepositoryAccessError"
Cohesion: 0.12
Nodes (4): resolve_declared(), ProviderRepositoryState, RepositoryAccessError, _NoToken

### Community 249 - "acceptance/runner.py"
Cohesion: 0.14
Nodes (8): AcceptanceCommandError, guard_argv(), SubprocessRunner, test_a_timeout_is_exit_124(), test_apply_push_and_vendor_hosts_are_refused(), test_catalog_commands_are_allowed_and_do_not_apply(), test_child_processes_see_no_vendor_credentials(), test_terraform_gate_initialises_each_root_without_a_backend_before_validate()

### Community 250 - "test_workspace_reaper_dynamo.py"
Cohesion: 0.23
Nodes (10): claimed(), JobClaim, ServiceAttemptStatus, now(), test_a_completed_job_removes_and_an_unreadable_state_skips(), test_a_lease_held_by_another_worker_is_kept(), test_an_active_lease_keeps_and_an_expired_one_removes(), test_an_expired_lease_within_the_grace_is_kept() (+2 more)

### Community 251 - "test_jira_attachments.py"
Cohesion: 0.17
Nodes (11): _att(), _raw(), _reader(), test_attachment_metadata_is_kept_and_urls_are_dropped(), test_download_errors_map_to_jira_errors(), test_download_refuses_a_non_numeric_id_before_any_request(), test_download_timeouts_are_retried_then_raised_as_retryable(), test_download_uses_the_id_path_redirect_false_and_auth() (+3 more)

### Community 252 - "test_login_runner.py"
Cohesion: 0.18
Nodes (12): granted(), post(), PostRoute, test_a_route_decision_that_raises_is_a_refusal_never_a_hang(), test_a_valid_login_reaches_the_driver_with_the_default_timeout(), test_get_and_head_still_work_while_a_grant_is_open(), test_login_arguments_are_validated_and_errors_never_echo_values(), test_no_grant_expired_grant_and_used_grant_mean_read_only() (+4 more)

### Community 253 - "acceptance/report.py"
Cohesion: 0.19
Nodes (13): owner_authorization(), AcceptanceReport, _actual(), build_report(), _focus(), _gate(), _handoff(), _matrix() (+5 more)

### Community 254 - "test_score.py"
Cohesion: 0.24
Nodes (15): _file_of(), parse_junit(), score_suite(), _status(), test_a_failure_and_an_error_are_recorded(), test_a_nonzero_exit_without_a_coverage_explanation_fails_the_suite(), test_a_parse_error_fails_every_junit_gate(), test_a_skip_fails_the_gate() (+7 more)

### Community 255 - "test_browser_image_release_workflow.py"
Cohesion: 0.15
Nodes (14): _steps(), test_checkout_does_not_keep_the_token(), test_every_third_party_action_is_pinned_to_a_full_commit_sha(), test_exactly_one_published_digest_is_required(), test_it_deploys_nothing_approves_nothing_and_writes_to_no_repository(), test_it_runs_the_existing_harness_unchanged_and_requires_linux(), test_the_evidence_is_kept_even_when_a_step_fails(), test_the_image_is_built_once_and_only_in_the_publish_job() (+6 more)

### Community 256 - "test_execution_image_release_workflow.py"
Cohesion: 0.15
Nodes (14): _steps(), test_checkout_does_not_keep_the_token(), test_every_third_party_action_is_pinned_to_a_full_commit_sha(), test_exactly_one_published_digest_is_required(), test_it_deploys_nothing_approves_nothing_and_writes_to_no_repository(), test_it_runs_the_existing_harness_unchanged_and_requires_linux(), test_the_evidence_is_kept_even_when_a_step_fails(), test_the_image_is_built_once_and_only_in_the_publish_job() (+6 more)

### Community 257 - "build_cost_reporter"
Cohesion: 0.13
Nodes (8): Bedrock through Floci (local only): provider `bedrock-floci`, build_cost_reporter(), Proxy, read_file(), settings(), test_a_stream_is_translated_into_bedrock_events(), test_the_proxy_url_is_loopback_so_nothing_leaves_the_machine(), test_tool_call_and_tool_result_round_trip_are_recorded_as_bedrock_floci()

### Community 258 - "worker.tf"
Cohesion: 0.16
Nodes (18): aws_iam_instance_profile.worker, aws_iam_role_policy_attachment.worker_ssm, aws_iam_role.worker, aws_s3_object.source, aws_security_group.worker, aws_vpc_security_group_egress_rule.worker, data.aws_iam_policy_document.assume_ec2, data.aws_partition.current (+10 more)

### Community 259 - "check_execution_image.py"
Cohesion: 0.21
Nodes (9): build_argv(), ca_file(), _dotenv_value(), expected_protocol(), image_protocol(), inspect_image(), main(), resolve_image() (+1 more)

### Community 260 - "to_rich_text"
Cohesion: 0.29
Nodes (17): to_rich_text(), _doc(), _p(), _t(), test_depth_limit_does_not_recurse_forever(), test_injection_text_is_plain_data(), test_inline_nodes(), test_lists_code_rule_and_breaks() (+9 more)

### Community 261 - "is_test_path"
Cohesion: 0.18
Nodes (12): add(), changeset_violations(), is_test_path(), plan_violations(), TaskOptionViolation, test_java_test_place_has_one_definition(), test_java_non_test_paths(), test_java_test_paths() (+4 more)

### Community 262 - "2.2 Worker (`worker_app`, `composition.py:517-664`)"
Cohesion: 0.14
Nodes (6): 2.2 Worker (`worker_app`, `composition.py:517-664`), CostReporter, run(), status(), test_paused_attempts_are_not_reported_until_they_finish(), test_worker_restart_recovers_session_and_task_totals_from_persisted_records()

### Community 263 - "publish"
Cohesion: 0.12
Nodes (18): BUILDX_NO_DEFAULT_ATTESTATIONS, REFERENCE, jobs, publish, verify, reference, contents, packages (+10 more)

### Community 264 - "publish"
Cohesion: 0.12
Nodes (18): BUILDX_NO_DEFAULT_ATTESTATIONS, REFERENCE, jobs, publish, verify, reference, contents, packages (+10 more)

### Community 265 - "._serve"
Cohesion: 0.18
Nodes (5): _close(), close_response_head(), _Flow, log(), _pipe()

### Community 266 - "test_webhook_items.py"
Cohesion: 0.21
Nodes (10): accepted(), FixedClock, issue_taken(), _no_sleep(), stubbed(), test_a_missing_guard_after_a_cancellation_is_a_persistence_error(), test_duplicate_issue_uses_the_guard_image_without_a_read(), test_duplicate_issue_without_an_old_image_reads_the_guard() (+2 more)

### Community 267 - "_approver"
Cohesion: 0.15
Nodes (7): 6.3 Approvals, _actor(), _approver(), ApproverIdentityError, caller_arn(), CallerIdentityError, test_floci_sts_get_caller_identity()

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

### Community 273 - "parse_task_options"
Cohesion: 0.27
Nodes (10): parse_task_options(), TaskOptionError, checkboxes(), issue_with(), test_a_value_that_is_not_an_option_list_is_refused(), test_an_unknown_label_is_a_typed_refusal(), test_missing_null_or_empty_is_no_option_so_no_tests(), test_the_add_tests_checkbox_is_the_one_option() (+2 more)

### Community 274 - "main"
Cohesion: 0.18
Nodes (8): run_acceptance(), main(), run(), cli(), _report(), test_a_blocked_report_exits_1(), test_acceptance_without_a_command_exits_2(), test_local_exits_0_only_for_technical_approval()

### Community 275 - "MemoryReportStore"
Cohesion: 0.12
Nodes (3): MemoryReportStore, test_a_dead_intake_whose_request_got_an_attempt_meanwhile_cancels_its_report(), raced()

### Community 276 - "logged_in_driver"
Cohesion: 0.16
Nodes (7): Cdp, Context, logged_in_driver(), _new_page(), _noop(), test_a_failed_storage_clear_is_a_failed_login_and_replaces_the_context(), test_a_successful_login_clears_storage_of_every_other_origin_before_the_lock_lifts()

### Community 277 - "test_settings_docs.py"
Cohesion: 0.22
Nodes (13): configuration_rows(), documented_names(), env_name(), example_blocks(), secret_names(), setting_names(), test_env_example_assigns_a_short_list_of_settings_once_each(), test_env_example_offers_the_optional_settings_commented_out() (+5 more)

### Community 278 - "ADR-010: Dynamic dependency provisioning by trusted infrastructure"
Cohesion: 0.12
Nodes (16): ADR-010: Dynamic dependency provisioning by trusted infrastructure, Alternatives, Amendment: manifest discovery (2026-12-04), Context, Decision, Hardening and verified behaviour (2026-11-26), Implemented form, Interim change already made (within current C2) (+8 more)

### Community 279 - "Operations runbook: local commands and troubleshooting"
Cohesion: 0.12
Nodes (16): 1. Daily commands, 3. How to read a failed issue, 4. Issue attachments: skipped files and attachment failures, 5. Why the draft PR line can be empty in `run-issue`, 6. Workspace limits and the workspace reaper, 7. Agent loop: repair cycles, budgets and retries, 8. Review revisions (`/revise`, ADR-022), Commit identity (+8 more)

### Community 280 - "S2138: dynamic browser access (architecture)"
Cohesion: 0.12
Nodes (16): 10. Downloads and uploads, 11. Events, 12. Limitations (stated up front), 13. Official documentation checked (and what it changed), 16. Security close-out (read-only browsing and denied host addresses), 18. AWS deployment notes (browser), 1. Goal and non-goals, 20. Combined Python + browser boundary review (policy changes) (+8 more)

### Community 281 - "linux-sandbox-acceptance.yml"
Cohesion: 0.12
Nodes (15): runs-on, timeout-minutes, concurrency, cancel-in-progress, group, defaults, run, jobs (+7 more)

### Community 282 - "test_command_policy.py"
Cohesion: 0.26
Nodes (13): check(), test_allowed_commands(), test_bad_cwd(), test_cross_family_executables_are_rejected(), test_cwd_ok(), test_denied_commands(), test_empty_argv(), test_environment_is_allow_listed() (+5 more)

### Community 283 - "test_usage_items.py"
Cohesion: 0.20
Nodes (8): _call(), _key(), _no_sleep(), stubbed(), test_a_corrupt_item_names_the_attribute_only(), test_items_round_trip_with_sql_column_limits_and_rounding(), test_keys_still_unprocessed_after_the_retries_fail(), test_unprocessed_keys_are_sent_again()

### Community 284 - "steps"
Cohesion: 0.13
Nodes (15): steps, IMAGE_PIN_SOURCE, REQUIRE_DOCKER, env, if, name, run, uses (+7 more)

### Community 285 - "esm/package.json"
Cohesion: 0.15
Nodes (11): yocto-queue, ms, q, dependencies, ms@2.1.3, yocto-queue@1.1.1, ms, name (+3 more)

### Community 286 - "safe_prose"
Cohesion: 0.21
Nodes (10): clarification_detail(), safe_prose(), test_a_dot_inside_a_name_is_not_a_sentence_end(), test_a_long_text_ends_after_its_last_whole_sentence(), test_a_text_that_fits_is_unchanged_apart_from_its_whitespace(), test_one_unbroken_token_is_cut_where_it_must_be(), test_other_sentence_ends_count(), test_secret_looking_text_is_shown_as_written_the_comment_is_not_scanned() (+2 more)

### Community 287 - "test_node_lock.py"
Cohesion: 0.33
Nodes (11): entry(), lock(), refusal(), test_a_bundled_package_without_a_source_is_part_of_its_parent(), test_a_link_a_workspace_and_an_entry_without_a_source_are_refused(), test_a_lock_larger_than_the_limit_is_refused(), test_a_malformed_lock_is_refused(), test_a_missing_or_weak_integrity_is_refused() (+3 more)

### Community 289 - "Getting started: setup and run"
Cohesion: 0.15
Nodes (13): 1. Prerequisites, 2. Install and configure, 3. Local AWS (Floci), images and the webhook Lambda, 4. Jira webhook, 5. Choose repositories (no registration), 6. Run the worker, 7. Create an issue, 8. Operate (+5 more)

### Community 290 - "Code graph (Graphify)"
Cohesion: 0.15
Nodes (12): Changing the Graphify version, CI validation (opt-in), Code graph (Graphify), Commands, Limits, Merge conflicts, Normal use, Required check (administrators) (+4 more)

### Community 291 - "_pytest"
Cohesion: 0.17
Nodes (7): _explain(), _explained(), _first_party_names(), _plugin_missing(), _pytest(), _sections(), _summary()

### Community 292 - "test_dynamo_call_counts.py"
Cohesion: 0.27
Nodes (6): Calls, calls(), item_size(), _size(), test_idle_dispatcher_ticks_are_one_index_query_each(), test_webhook_intake_is_one_transaction()

### Community 293 - "test_node_command_policy.py"
Cohesion: 0.31
Nodes (10): check(), test_a_script_command_cannot_use_the_network(), test_brackets_stay_refused_where_a_rule_has_no_use_for_them(), test_everything_else_is_refused(), test_framework_route_paths_are_allowed_for_the_syntax_check(), test_route_path_characters_do_not_open_the_policy(), test_the_allowed_node_commands(), test_the_kind_must_match_the_rule() (+2 more)

### Community 294 - "local/main.tf"
Cohesion: 0.27
Nodes (9): aws_dynamodb_table.local, aws_s3_bucket.artifacts, aws_sqs_queue.jobs, aws_sqs_queue.jobs_dlq, Terraform module: infra/terraform/local, local.dynamodb_tables, local.prefix, provider.aws (+1 more)

### Community 295 - "ts/package.json"
Cohesion: 0.20
Nodes (11): @types/node, typescript, devDependencies, @types/node@22.9.0, typescript@5.6.3, name, private, scripts (+3 more)

### Community 296 - "pricing.py"
Cohesion: 0.21
Nodes (4): _from_doc(), ModelPricing, Rates, _rates()

### Community 297 - "PythonContainerToolchain"
Cohesion: 0.21
Nodes (4): container_env(), launcher_argv(), PythonContainerToolchain, runs_pytest()

### Community 298 - "adf.py"
Cohesion: 0.41
Nodes (7): _attr(), _blocks(), _children(), _inline(), _list(), _render(), _State

### Community 299 - "tests/conftest.py"
Cohesion: 0.24
Nodes (6): _isolated_cwd(), _no_real_github_or_jira(), guarded(), guarded_async(), _refuse_vendors(), settings()

### Community 301 - "test_mappings_cli.py"
Cohesion: 0.44
Nodes (8): listed(), run(), table(), test_a_second_add_fails_and_keeps_the_first(), test_add_list_update_disable_and_enable(), test_an_invalid_keyword_and_an_empty_update_are_refused(), test_an_invalid_repository_is_never_stored(), test_an_unknown_keyword_fails_and_creates_nothing()

### Community 302 - "test_manifest_generated_output.py"
Cohesion: 0.41
Nodes (9): test_a_symlinked_target_still_fails_closed(), test_a_target_the_baseline_tracks_is_walked(), test_a_target_without_a_pom_beside_it_and_other_families_are_walked(), test_build_output_alone_crosses_the_entry_cap_without_the_rule(), test_build_output_is_not_counted_toward_the_byte_cap(), test_build_output_is_not_counted_with_the_rule(), test_without_the_rule_the_manifest_is_unchanged(), _tree() (+1 more)

### Community 303 - "AI Code Change Agent: High-Level Design"
Cohesion: 0.18
Nodes (11): 10. Known limitations, 11. Deferred decisions (not implemented), 12. Last verified, 1. Purpose, 2. Scope, 3. System overview, 4. System context, 5. Container and runtime architecture (+3 more)

### Community 304 - "execution-image-release.yml"
Cohesion: 0.18
Nodes (10): concurrency, cancel-in-progress, group, defaults, run, name, on, workflow_dispatch (+2 more)

### Community 305 - "java-image-release.yml"
Cohesion: 0.18
Nodes (10): concurrency, cancel-in-progress, group, defaults, run, name, on, workflow_dispatch (+2 more)

### Community 306 - "AI Code Change Agent"
Cohesion: 0.18
Nodes (11): AI Code Change Agent, Documentation, End-to-end flow, Features, Not built yet, Opt-in and opt-out, Pending testing, Quick start (+3 more)

### Community 307 - "without_generated_output"
Cohesion: 0.36
Nodes (8): output_prefixes(), changed_paths(), without_generated_output(), test_a_deleted_poms_target_is_still_build_output(), test_a_package_named_target_is_a_source_not_build_output(), test_maven_build_output_never_enters_the_changeset(), test_tracked_target_files_and_other_families_are_left_alone(), _tree()

### Community 308 - "Browser"
Cohesion: 0.18
Nodes (3): Browser, test_a_closed_guard_session_marks_the_runner_crashed(), test_the_guard_is_enabled_for_every_request_before_any_page_opens()

### Community 309 - "test_task_options_snapshot.py"
Cohesion: 0.33
Nodes (7): attempt(), item_of(), test_a_damaged_snapshot_is_a_corrupt_item(), test_a_new_attempt_has_no_snapshot_yet(), test_the_item_round_trips_and_an_old_item_reads_as_not_recorded(), test_the_snapshot_is_recorded_once(), test_the_snapshot_refuses_unknown_values_and_terminal_attempts()

### Community 310 - "Docker debugging"
Cohesion: 0.20
Nodes (10): AWS CLI against Floci (read-only checks), Compose: status and logs, ctop (live resource use), dive (image layers), Docker debugging, Floci web console, lazydocker (terminal UI), Sandboxes and other worker containers: safe filters (+2 more)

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

### Community 318 - "test_opaque_entries.py"
Cohesion: 0.36
Nodes (5): _plan(), _run(), test_a_plan_test_path_under_an_opaque_entry_fails_before_any_agent_work(), test_a_plan_touching_an_opaque_path_fails_before_any_agent_work(), test_a_repository_with_opaque_entries_is_worked_on_and_reaches_final_approval()

### Community 319 - "test_plan_test_paths.py"
Cohesion: 0.42
Nodes (7): _plan(), _scope(), test_kan57_shape_passes_plan_scope_and_completion(), test_other_layouts(), test_plan_test_path(), test_unnamed_file_and_delete_still_rejected(), test_unusable_entries_allow_nothing()

### Community 320 - "Architecture"
Cohesion: 0.22
Nodes (9): Architecture, Attempt states, Components, Components, Flow, Issue attachments, Multi-repository issues and research, State and persistence (+1 more)

### Community 321 - "Automated Jira-to-draft-PR pipeline"
Cohesion: 0.22
Nodes (9): Automated Jira-to-draft-PR pipeline, Automatic policy gates, Configuration (production-like), Flow, Jira reporting, LLM cost, Onboarding a repository (no registration, no redeploy), Several repositories in one issue (+1 more)

### Community 322 - "Java execution (Maven only, JDK 21)"
Cohesion: 0.22
Nodes (9): Command selection (deterministic, nothing invented), Deferred and known limits, Dependencies: an offline repository bundle, no lockfile, Image (JDK 21, Maven 3.9.16), Java execution (Maven only, JDK 21), Release and acceptance, Scope, Security (+1 more)

### Community 323 - "Node.js execution (JavaScript and TypeScript, npm only)"
Cohesion: 0.22
Nodes (9): Acceptance, Command selection (deterministic, nothing invented), Deferred and known limits, Image (Node 24), Node.js execution (JavaScript and TypeScript, npm only), Scope, Security, Tests: always NOT RUN (+1 more)

### Community 324 - "Python execution and documentation research"
Cohesion: 0.22
Nodes (9): A repository that is already red (baseline attribution), Allowed commands, Dependency preparation (ADR-010), Documentation research (harness side), Execution image, Pytest plugins and validation outcomes, Python execution and documentation research, Sandbox (+1 more)

### Community 325 - "Jira webhook setup"
Cohesion: 0.22
Nodes (9): Jira webhook setup, Local POC demo on Floci, Reporting (optional), Repository declaration in the Summary, Request contract, Responses and duplicate behaviour, Review revisions (`/revise`), Task option: Add tests (optional) (+1 more)

### Community 326 - "_Text"
Cohesion: 0.22
Nodes (3): _Text, html_to_text(), test_html_is_reduced_to_text_without_scripts()

### Community 327 - "scripts/package.json"
Cohesion: 0.28
Nodes (8): bufferutil, esbuild, dependencies, bufferutil@4.0.8, esbuild@0.24.0, name, private, version

### Community 328 - "docker/__init__.py"
Cohesion: 0.28
Nodes (3): test_ordinary_paths_are_not_state_changing(), test_state_changing_paths_are_recognised_after_percent_decoding(), test_the_small_png_chunks_have_fixed_sizes_so_nothing_hides_in_them()

### Community 331 - "compilerOptions"
Cohesion: 0.22
Nodes (8): compilerOptions, module, noEmit, skipLibCheck, strict, target, types, include

### Community 332 - "Deploy ACCA"
Cohesion: 0.25
Nodes (8): 1. Test the whole stack locally on Floci, 2. What you need for AWS, 3. Apply, 4. Set the secrets, 5. Check, 6. Update and destroy, A real run on the local instance (optional; calls Jira, GitHub and a paid model), Deploy ACCA

### Community 333 - "Dynamic dependency provisioning"
Cohesion: 0.25
Nodes (8): Container lifecycle, Dynamic dependency provisioning, Failure codes, Flow, Opaque manifests, Packages that cannot be obtained, Supply chain, Workspace cleanup is a different mechanism

### Community 334 - "How the project works (end to end)"
Cohesion: 0.25
Nodes (8): Components, How the project works (end to end), Local run from a fresh clone, Multi-repository issue, Optional: investigate a website the issue names, Safety in one place, Single-repository issue, Where to go next

### Community 337 - "local_session"
Cohesion: 0.29
Nodes (3): local_session(), _build(), _floci_bedrock()

### Community 339 - "AGENTS.md"
Cohesion: 0.29
Nodes (5): Architecture (fixed), Browser targets, Code graph, Engineering, Security invariants

### Community 340 - "_policy"
Cohesion: 0.29
Nodes (4): _policy(), _ports(), split_authority(), test_default_gateways_come_from_the_route_table()

### Community 342 - "test_a_validation_command_over_the_entry_cap_fails_without_a_repair"
Cohesion: 0.33
Nodes (4): small(), test_a_breach_during_implementation_cancels_the_agent_and_fails_the_attempt(), test_a_validation_command_over_the_entry_cap_fails_without_a_repair(), flood()

### Community 344 - "AWS deployment readiness"
Cohesion: 0.33
Nodes (6): 1. What is proven locally, 2. Service-to-component map, 3. What a real deployment still needs (needs approval), 4. Floci gaps to remember, AWS deployment readiness, Cost (summary)

### Community 345 - "ADR-015: DynamoDB, SQS and S3 as the application's persistence"
Cohesion: 0.33
Nodes (6): ADR-015: DynamoDB, SQS and S3 as the application's persistence, Bedrock through Floci: canary (2026-11-27, owner-approved), Consequences, Context, Decision, Rejected alternatives

### Community 346 - "floci"
Cohesion: 0.33
Nodes (5): FLOCI_SERVICES_EC2_IMAGE_CATALOG_PATH, environment, volumes, services, floci

### Community 351 - "test_session_deny_args.py"
Cohesion: 0.47
Nodes (3): make(), test_a_hostile_value_stays_one_argument(), test_deny_additions_become_flag_value_pairs()

### Community 352 - "test_check_image_present_reads_the_result_protocol_label"
Cohesion: 0.40
Nodes (3): test_check_image_present_never_pulls(), fake_run(), test_check_image_present_reads_the_result_protocol_label()

### Community 353 - "ADR-012: LLM usage and cost ledger"
Cohesion: 0.40
Nodes (4): ADR-012: LLM usage and cost ledger, Consequences, Context, Decision

### Community 354 - "ADR-014: Floci as the local AWS emulator"
Cohesion: 0.40
Nodes (5): ADR-014: Floci as the local AWS emulator, Consequences, Context, Decision, Rejected alternatives

### Community 355 - "ADR-016: Native Lambda webhook ingress behind an API Gateway HTTP API"
Cohesion: 0.40
Nodes (5): ADR-016: Native Lambda webhook ingress behind an API Gateway HTTP API, Consequences, Context, Decision, Rejected alternatives

### Community 356 - "ADR-017: Jira Story attachments as multimodal agent input"
Cohesion: 0.40
Nodes (5): ADR-017: Jira Story attachments as multimodal agent input, Alternatives rejected, Consequences, Context, Decision

### Community 357 - "ADR-021: Owner-scoped credentials and Jira-field-authoritative repository selection"
Cohesion: 0.40
Nodes (5): ADR-021: Owner-scoped credentials and Jira-field-authoritative repository selection, Consequences, Context, Decision, GitHub App (future, out of scope)

### Community 358 - "ADR-023: The Jira Summary's keywords select repositories through a mapping table"
Cohesion: 0.40
Nodes (5): ADR-023: The Jira Summary's keywords select repositories through a mapping table, Consequences, Context, Decision, Relation to ADR-020

### Community 360 - "test_a_failed_refresh_never_shrinks_the_known_host_addresses"
Cohesion: 0.40
Nodes (3): test_a_failed_refresh_never_shrinks_the_known_host_addresses(), test_host_addresses_are_looked_up_once_per_refresh_and_kept(), fake()

### Community 361 - "reference_sources.yaml"
Cohesion: 0.50
Nodes (3): allowed_hosts, secondary_hosts, version

### Community 363 - "Architecture documentation"
Cohesion: 0.50
Nodes (4): Architecture documentation, Diagrams, Last verified, Regenerating the diagrams

### Community 364 - "ADR-019: Live PAT repository resolution"
Cohesion: 0.50
Nodes (4): ADR-019: Live PAT repository resolution, Consequences, Context, Decision

### Community 365 - "ADR-022: Same-PR review revisions triggered by a Jira comment"
Cohesion: 0.50
Nodes (4): ADR-022: Same-PR review revisions triggered by a Jira comment, Consequences, Context, Decision

### Community 366 - "ADR-024: Platform-owned test result capture"
Cohesion: 0.50
Nodes (4): ADR-024: Platform-owned test result capture, Consequences, Context, Threat model and what stays open

### Community 367 - "ADR-013: Multi-repository Stories by parent/child fan-out"
Cohesion: 0.67
Nodes (3): ADR-013: Multi-repository Stories by parent/child fan-out, Decision, Rejected alternatives

### Community 368 - "ADR-020: Repository registry removed"
Cohesion: 0.67
Nodes (3): ADR-020: Repository registry removed, Consequences, Context

## Knowledge Gaps
- **17 isolated node(s):** `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_DEFAULT_REGION`, `AWS_REGION`, `AWS_CONFIG_FILE` (+12 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 4481 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **98 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Settings` connect `Settings` to `typing`, `build_cost_reporter`, `test_portable_paths.py`, `test_llm_provider.py`, `LlmCallRecord`, `_approver`, `composition.py`, `test_slice4_config.py`, `orchestration/intake.py`, `test_publisher_revision.py`, `uuid`, `pipeline.py`, `RepositorySelectionError`, `test_coding_agent.py`, `test_reference_hosts.py`, `re`, `unit/test_composition.py`, `run`, `MemoryChanges`, `publish_rig`, `safety.py`, `test_pipeline_floci.py`, `test_lambda_handler.py`, `test_usage_items.py`, `changes/models.py`, `test_execution_image.py`, `Table`, `test_model_fallback.py`, `tests/conftest.py`, `test_checkpointer_dynamo.py`, `test_resolver_tls.py`, `test_image_identity.py`, `json`, `deploy_webhook_lambda_floci.py`, `ConfigurationError`, `test_token.py`, `test_browser_release.py`, `test_settings.py`, `GitHub setup (personal access token)`, `find_secrets`, `test_operations.py`, `build_attachment_collector`, `test_webhook_items.py`, `test_release_enforcement.py`, `AI Code Change Agent: Low-Level Design`, `worker_app`, `publisher.py`, `local_session`, `S3ArtifactStore`, `ChangeConflictError`, `PriceTable`, `test_run_issue.py`, `GateStatus`, `test_pipeline.py`, `test_jira_webhook_simulator.py`, `test_browser_e2e_offline.py`, `CliStores`, `test_checkpointer.py`, `test_private_policy.py`, `Any`, `test_execution_adapters.py`, `test_verify_cli.py`, `test_maven_dependency_preparer.py`, `test_java_image.py`, `test_receive_webhook.py`, `canonical_host`, `test_agent_integration.py`, `test_settings_docs.py`, `Advanced: the default is fine`, `test_node_image.py`, `Rejection`, `RepositoryAccessError`, `env_contract.py`?**
  _High betweenness centrality (0.029) - this node is a cross-community bridge._
- **Are the 206 inferred relationships involving `Settings` (e.g. with `2.3 Configuration loading` and `Configuration (environment contract)`) actually correct?**
  _`Settings` has 206 INFERRED edges - model-reasoned connections that need verification._
- **What connects `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_DEFAULT_REGION` to the rest of the system?**
  _17 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `steps.py` be split into smaller, more focused modules?**
  _Cohesion score 0.01758177570093458 - nodes in this community are weakly interconnected._
- **Why does `JiraCloudIssueReader` connect `jira/errors.py` to `json_response`, `test_pipeline_floci.py`, `composition.py`, `MemoryChanges`, `JiraIssue`, `make_client`, `unit/test_composition.py`, `build_attachment_collector`, `test_jira_attachments.py`, `Page`?**
  _High betweenness centrality (0.019) - this node is a cross-community bridge._
- **Are the 16 inferred relationships involving `Table` (e.g. with `DynamoChangeUnitOfWork` and `DynamoJiraReportStore`) actually correct?**
  _`Table` has 16 INFERRED edges - model-reasoned connections that need verification._
- **Should `typing` be split into smaller, more focused modules?**
  _Cohesion score 0.020841001104159 - nodes in this community are weakly interconnected._