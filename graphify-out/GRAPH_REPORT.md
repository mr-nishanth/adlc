# Graph Report - ai-code-change-agent

## Corpus Check
- 722 files · ~680,209 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 23 file(s) not represented in the graph (top: (none) 12, .tftpl 3, .example 2)

## Summary
- 15178 nodes · 51302 edges · 421 communities (333 shown, 88 thin omitted)
- Extraction: 84% EXTRACTED · 16% INFERRED · 0% AMBIGUOUS · INFERRED: 8339 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- workspaces/models.py
- CodeChangeAttempt
- uuid
- manifests.py
- test_multirepo.py
- CodeChangeSteps
- test_workspace_limits.py
- test_run_issue.py
- typing
- steps.py
- FileChange
- Coordinator
- deploy_webhook_lambda_floci.py
- CheckRecord
- DependencyRequest
- S3ArtifactStore
- test_outcome_classification.py
- DockerWorkspaceRuntime
- CheckStatus
- change_store.py
- CodingAgent
- pathlib
- Table
- test_lambda_handler.py
- GitHubTokenAuth
- Outcome
- receive.py
- test_agent_tools.py
- publish_rig
- BaselineError
- test_dependency_preparer.py
- test_token.py
- publisher.py
- DynamoSqsJobQueue
- test_linux_sandbox_acceptance_script.py
- ManifestDiscoveryResult
- re
- make_rig
- test_login_adapter.py
- PlaywrightDriver
- workflow.py
- DependencyFailureCode
- ArtifactScope
- test_workspace_reaper.py
- test_session.py
- targets.py
- keys.py
- test_browser_e2e_local.py
- run_launcher
- dynamodb/__init__.py
- worker_app
- test_baseline_reader.py
- config.py
- CommandRecord
- test_dependency_inventory.py
- ReviseHandler
- httpx
- test_operations.py
- Settings
- test_browser_e2e_offline.py
- dynamo.py
- MetadataVerifier
- test_coding_agent.py
- ImplementationPlan
- subprocess
- run_issue.py
- _Scanner
- json
- test_credentials.py
- browser/test_evidence.py
- Rejection
- BrowserSession
- ParentStatus
- jira/errors.py
- test_slice5_security_fixes.py
- attachments.py
- StepResult
- ProcessResult
- test_pipeline_floci.py
- AttemptStatus
- test_review_fixes.py
- test_source_coverage.py
- test_delivery_and_report_retry.py
- test_llm_provider.py
- DependencyPolicyError
- test_node_image.py
- delivered
- pytest
- test_lambda_package.py
- RepositoryProfile
- created
- collector.py
- release_manifest.py
- test_change_store_dynamo.py
- AwsClients
- operations.py
- mapper.py
- LocalFilesystemArtifactStore
- test_linux_sandbox_acceptance.py
- test_execution_adapters.py
- ConfigurationError
- test_preflight.py
- ArtifactService
- classification.py
- ArtifactKind
- test_receive_webhook.py
- test_result_capture.py
- argparse
- AI Code Change Agent: Low-Level Design
- test_browser_release.py
- pipeline.py
- test_portable_paths.py
- test_revision_slots.py
- orchestration/intake.py
- CommentJira
- Job
- make_client
- test_dependency_selection.py
- Rig
- test_architecture.py
- ListBaseline
- DestinationPolicy
- driver
- test_queue_stubbed.py
- .build
- StoryContext
- Decision
- cli/mappings.py
- test_result_capture_fix_wave2.py
- ChangeConflictError
- SandboxLimits
- source_coverage.py
- aws_lambda_function.webhook
- test_token_estimate.py
- test_jira_webhook_simulator.py
- test_stored_target.py
- test_intake_resolution.py
- test_delivery_evidence.py
- browser/runner.py
- ResumeHandler
- CodeChangeRequest
- FakeGitHub
- ._call
- FakeDriver
- test_pytest_env.py
- test_proxy_ready_gate.py
- DurableJiraReporter
- test_collector.py
- test_makefile.py
- test_reference_hosts.py
- 2.2 Worker (`worker_app`, `composition.py:517-664`)
- test_local_status.py
- PriceTable
- test_proxy.py
- test_workflow_browser.py
- test_reference_fetcher.py
- preflight.py
- BudgetGuard
- aws_local_test.py
- test_usage_dynamo.py
- test_release_enforcement.py
- revision_store.py
- JobQueue
- FakeContext
- BrowserEvidenceContext
- test_resolver_tls.py
- test_costs.py
- test_engine_fix_wave.py
- test_execution_release_candidate.py
- test_image_identity.py
- test_execution_image.py
- json_response
- test_settings.py
- score.py
- RepositorySelectionError
- test_blocked_validation.py
- test_graphify_hook.py
- build_browser_tools
- test_checkpointer_dynamo.py
- test_verify_cli.py
- execution_references.py
- acca_pytest_launcher.py
- test_env_scripts.py
- graphify-validation.yml
- aws/outputs.tf
- test_node_adapter_wiring.py
- test_publisher_revision.py
- CliStores
- test_paths_fs_policy.py
- test_revision_webhook.py
- ReferenceRefusedError
- to_rich_text
- usage_store.py
- frame
- test_scrubbing_variants.py
- test_delivery_eligibility.py
- build_search_tool
- environment
- test_dependency_bundle_docker.py
- test_resolver_tls_docker.py
- jira_report_store.py
- world.py
- test_repair_cycles.py
- test_errors.py
- browser-image-release.yml
- execution-image-release.yml
- node-image-release.yml
- GateStatus
- Worker
- test_agent_integration.py
- MemoryReportStore
- test_workspace_reaper_dynamo.py
- frame_untrusted
- RepositoryResolution
- test_reference_search.py
- test_aws_terraform.py
- test_safety.py
- test_story_selection.py
- Duplex
- test_browser_login_redirect_docker.py
- test_live_repository_check.py
- test_teardown_shield.py
- test_pipeline.py
- _env.sh
- test_story_and_reporting.py
- test_node_checks_docker.py
- search_docs
- aws_instance.worker
- JiraOutcomeReporter
- aws/variables.tf
- run
- build_delivery_publishers
- test_workspace_limits_docker.py
- test_execution_references.py
- test_checkpointer.py
- DynamoDB data model, job model and checkpointer
- UsageTracker
- Local end-to-end run: one real Jira issue, one command
- doctor.py
- ._serve
- Page
- test_workflow.py
- test_jira_attachments.py
- test_private_policy.py
- acceptance/report.py
- Ctx
- _approver
- check_execution_image.py
- CredentialError
- test_webhook_ingress_policy.py
- test_revision_dynamo.py
- test_node_dependency_preparer.py
- parse_task_options
- test_attachments_s3.py
- Any
- test_bedrock_proxy.py
- MemoryQueue
- DockerSandbox
- ADR-010: Dynamic dependency provisioning by trusted infrastructure
- with
- with
- with
- floci
- acceptance/test_runner.py
- JobRetryableError
- test_e2e_support.py
- test_settings_docs.py
- test_provider_payloads.py
- Operations runbook: local commands and troubleshooting
- S2138: dynamic browser access (architecture)
- linux-sandbox-acceptance.yml
- main
- support/__init__.py
- test_webhook_items.py
- test_command_policy.py
- steps
- esm/package.json
- .run_once
- branch.py
- test_cli_dynamo.py
- Multi-repository issues
- test_a_multi_repository_story_in_manual_mode_completes_its_parent_once
- Advanced: the default is fine
- Getting started: setup and run
- Code graph (Graphify)
- browser_app.py
- safe_prose
- BeatScriptQueue
- local/main.tf
- ts/package.json
- host_name_addresses
- tests/conftest.py
- Tally
- test_table_schema.py
- Architecture decisions (owner-approved 2026-11-25)
- Docker debugging
- JobClaim
- AI Code Change Agent
- MemoryRevisionStore
- test_attachment_context.py
- Browser
- HangingBeatQueue
- Node.js execution (JavaScript and TypeScript, npm only)
- GitHub setup (personal access token)
- images
- cjs/package.json
- TraceRecorder
- test_node_command_policy.py
- Architecture
- Automated Jira-to-draft-PR pipeline
- Jira webhook setup
- scripts/package.json
- docker/__init__.py
- compilerOptions
- test_a_validation_command_over_the_entry_cap_fails_without_a_repair
- test_usage_items.py
- Deploy ACCA
- How the project works (end to end)
- Python execution and documentation research
- execution/browser/__init__.py
- ._start
- NodeContainerToolchain
- sitecustomize.py
- Handler
- _Text
- floci
- .handle
- _size
- FakeSandboxes
- _crash_naming_the_attempt
- test_check_image_present_reads_the_result_protocol_label
- ADR-012: LLM usage and cost ledger
- ADR-014: Floci as the local AWS emulator
- ADR-017: Jira Story attachments as multimodal agent input
- ADR-021: Owner-scoped credentials and Jira-field-authoritative repository selection
- ADR-023: The Jira Summary's keywords select repositories through a mapping table
- ADR-024: Platform-owned test result capture
- retry_delay_seconds
- test_a_failed_refresh_never_shrinks_the_known_host_addresses
- test_an_overtaken_last_attempt_resumes_the_recorded_attempt
- reference_sources.yaml
- Architecture documentation
- ADR-013-multi-repository-fan-out.md
- ADR-018: Host-bound browser credentials, a single login POST, screenshots the model can see, browser evidence
- ADR-019: Live PAT repository resolution
- ADR-020: Repository registry removed
- ADR-022: Same-PR review revisions triggered by a Jira comment
- WheelVerifierPort
- provider_override.tf
- aws/.terraform.lock.hcl
- acca-prepare.sh
- webhook-ingress/.terraform.lock.hcl
- test_default_gateways_come_from_the_route_table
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
- `Optional: investigate a website the issue names` --references--> `browser_login()`  [INFERRED]
  docs/PROJECT-FLOW.md → src/ai_code_change_agent/agents/coding/browser_tools.py
- `20. Combined Python + browser boundary review (policy changes)` --references--> `browser_login()`  [INFERRED]
  docs/S2138-DYNAMIC-BROWSER-ARCHITECTURE.md → src/ai_code_change_agent/agents/coding/browser_tools.py
- `8. Security architecture` --references--> `search_docs()`  [INFERRED]
  docs/architecture/HLD.md → src/ai_code_change_agent/agents/coding/tools.py

## Import Cycles
- None detected.

## Communities (421 total, 88 thin omitted)

### Community 0 - "workspaces/models.py"
Cohesion: 0.02
Nodes (106): Future worker deployment (proposed, not implemented), 7.4.5 Platform test result capture, 7.8 Execution adapters, storable_text(), current_claim(), CommandBlockedError, ApprovedCommand, ChangeLimits (+98 more)

### Community 1 - "CodeChangeAttempt"
Cohesion: 0.03
Nodes (62): AttemptListing, CodeChangeService, retry_concurrent(), wrapper(), retry_delay(), RetryingService, actor_allowed(), _approval_payload() (+54 more)

### Community 2 - "uuid"
Cohesion: 0.03
Nodes (89): 5.6 Job kinds, 6.1 LangGraph workflow graph, JobFailedError, AttemptRecovery, _uuid(), intake_report_id(), IntakeHandler, CheckpointExpiredError (+81 more)

### Community 3 - "manifests.py"
Cohesion: 0.03
Nodes (79): inventory_summary(), compact_inventory(), head(), failed_inventory(), InventoryReader, _load_toml(), LockfileRecord, ManifestRecord (+71 more)

### Community 4 - "test_multirepo.py"
Cohesion: 0.05
Nodes (99): MultiRepoBlockedError, ChildStatus, ReportState, CommentResult, ChildHandler, declare(), retry(), artifact_service() (+91 more)

### Community 5 - "CodeChangeSteps"
Cohesion: 0.04
Nodes (24): Tests are opt-in (2026-12-11, replaces the 2026-12-09 task options), 6.2 Steps (`orchestration/steps.py`), When it runs, load_verified(), sha256_hex(), store_model(), StoredArtifact, WorkflowPreconditionError (+16 more)

### Community 6 - "test_workspace_limits.py"
Cohesion: 0.03
Nodes (63): 7.7 Workspace limits, meta.json and the reaper, WorkspaceDiskSpaceLowError, WorkspaceFileCountError, WorkspaceLimitError, ContainerLimits, evaluate(), _in_monitor_thread(), body() (+55 more)

### Community 7 - "test_run_issue.py"
Cohesion: 0.04
Nodes (75): attachment_preview(), check_environment(), issue_status(), main(), preflight(), ProviderRepositoryState, RepositoryAccessError, _NoToken (+67 more)

### Community 8 - "typing"
Cohesion: 0.03
Nodes (24): _part_size(), StoryAttachmentNote, StoryBrowserTarget, media_block(), _utc_now(), BrowserProvider, _from_doc(), Rates (+16 more)

### Community 9 - "steps.py"
Cohesion: 0.03
Nodes (62): 7.4.4 Jira wording, 7.4.7 Tests are opt-in, find_secrets(), SecretFinding, DeliveryManifest, build_pull_request(), _option_labels(), pull_request_title() (+54 more)

### Community 10 - "FileChange"
Cohesion: 0.05
Nodes (84): Platform test result capture (ADR-024), ChangeOp, FileChange, changed_paths(), changeset(), _changed(), ChangesetDocument, _docker() (+76 more)

### Community 11 - "Coordinator"
Cohesion: 0.04
Nodes (20): blocked_by_validation(), branch_exists_line(), clarification_detail(), _blocked_report(), ChildContext, Coordinator, parent_report_id(), ReportRetryableError (+12 more)

### Community 12 - "deploy_webhook_lambda_floci.py"
Cohesion: 0.04
Nodes (60): _code(), delete(), deploy(), DeployError, Deployment, _ensure_api(), _ensure_function(), _ensure_role() (+52 more)

### Community 13 - "CheckRecord"
Cohesion: 0.03
Nodes (59): 7.1 Image, 7.2 Agent sandbox (one per phase), 7.3 Workspace baseline (no git clone), 7.4 Validation, 7.6 Cleanup, 7. Docker execution, 2. Failure: `validation_failed` with `plan_scope: outside the approved plan: <test file>`, _as_list() (+51 more)

### Community 14 - "DependencyRequest"
Cohesion: 0.04
Nodes (26): Execution adapters (2026-12-09), DependencyBundle, DependencyPreparer, LockedPackage, NodeProjectFiles, PythonDependencyToolchain, DependencyToolchain, DependencyRequest (+18 more)

### Community 15 - "S3ArtifactStore"
Cohesion: 0.04
Nodes (44): ArtifactIntegrityError, ArtifactNotFoundError, decode_meta(), _mapped(), S3ArtifactStore, S3StorageError, _error_code(), list_keys() (+36 more)

### Community 16 - "test_outcome_classification.py"
Cohesion: 0.05
Nodes (82): ValidationEngine, test_a_test_command_that_is_not_pytest_is_blocked(), _artifacts(), classify_captured(), classify_run(), _input(), baseline(), _pytest_result() (+74 more)

### Community 17 - "DockerWorkspaceRuntime"
Cohesion: 0.05
Nodes (34): WorkspaceRuntimeError, OwnershipReader, ReapPolicy, DockerWorkspaceRuntime, finish(), kill(), kill(), _empty_directory() (+26 more)

### Community 18 - "CheckStatus"
Cohesion: 0.09
Nodes (80): CheckStatus, FakeRunner, _answer(), test_a_base_run_without_a_verdict_is_blocked_never_passed_or_failed(), test_a_base_tree_that_cannot_be_restored_is_blocked(), broken(), test_a_green_script_never_runs_on_the_base(), test_a_reset_that_leaves_the_tree_different_from_the_base_is_blocked_not_run() (+72 more)

### Community 19 - "change_store.py"
Cohesion: 0.05
Nodes (38): Decision, repository_uuid(), RepositoryTarget, _approval(), _attempt(), DynamoChangeStore, _encode_target(), _listing() (+30 more)

### Community 20 - "CodingAgent"
Cohesion: 0.05
Nodes (48): Revision slots (2026-12-08), Review revisions (ADR-022), main(), CodingAgent, _is_bad_request(), _is_request_too_large(), request_size(), _without() (+40 more)

### Community 21 - "pathlib"
Cohesion: 0.04
Nodes (25): BrowserLimits, _docker(), _labels(), reap_orphans(), dead(), _remove(), docker_client_env(), _feed() (+17 more)

### Community 22 - "Table"
Cohesion: 0.06
Nodes (64): JobStatus, Table, calls(), count_calls(), item(), test_100_items_commit_and_the_101st_is_refused_before_any_call(), test_a_token_replay_applies_once(), test_cancellation_at_index_2_of_3_writes_nothing() (+56 more)

### Community 23 - "test_lambda_handler.py"
Cohesion: 0.08
Nodes (68): reset(), WebhookHandler, http_api_event(), post(), body_bytes(), headers(), payload(), call() (+60 more)

### Community 24 - "GitHubTokenAuth"
Cohesion: 0.04
Nodes (30): 8. GitHub integration, build_baseline_provider(), build_live_repository_resolver(), GitHubTokenAuth, GitHubRequestBudgetError, GitHubRequestPolicy, http_date_epoch(), job_grants() (+22 more)

### Community 25 - "Outcome"
Cohesion: 0.07
Nodes (50): revision_id_for(), DeliveryIdReused, Outcome, PersistenceError, ProcessingStatus, ReceivedDelivery, _comment_taken(), _CommentTaken (+42 more)

### Community 26 - "receive.py"
Cohesion: 0.05
Nodes (52): 2.1 Webhook Lambda (`ingress`), 2.3 Configuration loading, 2. Composition, 3.1 Webhook verification (Lambda), 3.2 Dedupe and enqueue (one transaction), 3. Jira intake, adf_text(), _Comment (+44 more)

### Community 27 - "test_agent_tools.py"
Cohesion: 0.06
Nodes (70): FakePort, good_capture(), make(), make_open(), run(), test_a_click_that_leaves_the_story_site_blocks_reading_until_reopened(), test_a_failed_login_is_reported_and_attempts_are_limited(), test_a_failed_navigation_leaves_the_page_untrusted() (+62 more)

### Community 28 - "publish_rig"
Cohesion: 0.06
Nodes (66): BaselineEntry, DeliveryTarget, Fault, publish_rig(), name(), settings(), someone_elses_branch(), test_a_bad_format_stops_the_start_with_the_reason() (+58 more)

### Community 29 - "BaselineError"
Cohesion: 0.06
Nodes (26): BaselineReaders, ProviderRepository, RepositoryBaselineReader, VerifiedBaseline, BaselineError, BaselineFile, BaselineSource, TargetBaselineProvider (+18 more)

### Community 30 - "test_dependency_preparer.py"
Cohesion: 0.07
Nodes (56): WheelVerification, PublishedVerifier, StaticEgress, test_every_dependency_container_shares_the_limits_including_the_ca_reader(), test_resolver_and_installer_carry_cpu_nofile_and_fsize_limits(), test_the_dependency_containers_run_by_the_image_id_they_were_keyed_under(), test_the_installer_may_write_files_larger_than_the_wheel_download_cap(), value_after() (+48 more)

### Community 31 - "test_token.py"
Cohesion: 0.04
Nodes (35): add_github_parser(), _document(), run_github(), _text(), _verify(), build_github_auth(), valid_github_token(), GitHubAuthError (+27 more)

### Community 32 - "publisher.py"
Cohesion: 0.07
Nodes (29): DeliveryError, DeliveryPublisher, DeliveryPublishers, DeliveryReceipt, DeliveryRequest, DeliveryStep, PullRequestState, tree_hash() (+21 more)

### Community 33 - "DynamoSqsJobQueue"
Cohesion: 0.06
Nodes (24): decode_timestamp(), encode_epoch_seconds(), encode_timestamp(), new_job(), NewJob, _code(), _Duplicate, DynamoSqsJobQueue (+16 more)

### Community 34 - "test_linux_sandbox_acceptance_script.py"
Cohesion: 0.06
Nodes (58): 7.8.1 Sandbox acceptance and execution image identity, _docker(), engine_facts(), fingerprint(), genuineness_reasons(), image_identity(), main(), _options() (+50 more)

### Community 35 - "ManifestDiscoveryResult"
Cohesion: 0.05
Nodes (44): canonical_json(), decode_inputs(), encode_inputs(), _names(), NodeDependencyToolchain, NodePreparer, CategorizedDependencies, ManifestDiscoveryResult (+36 more)

### Community 36 - "re"
Cohesion: 0.04
Nodes (49): test_compose_pins_the_console_to_loopback(), _steps(), test_checkout_does_not_keep_the_token(), test_every_third_party_action_is_pinned_to_a_full_commit_sha(), test_exactly_one_published_digest_is_required(), test_it_deploys_nothing_approves_nothing_and_writes_to_no_repository(), test_it_runs_the_existing_harness_unchanged_and_requires_linux(), test_the_evidence_is_kept_even_when_a_step_fails() (+41 more)

### Community 37 - "make_rig"
Cohesion: 0.07
Nodes (53): complete_plan_scope(), make_rig(), _container(), durable(), FakePreparer, jira_reports(), kinds(), plan_with() (+45 more)

### Community 38 - "test_login_adapter.py"
Cohesion: 0.08
Nodes (64): BrowserToolError, b64(), BrokenArtifacts, corrupted(), FakeSession, new_scope(), opened(), Opened (+56 more)

### Community 39 - "PlaywrightDriver"
Cohesion: 0.05
Nodes (13): redact(), _host_of(), _line(), log(), _origin_of(), _origin_path(), PlaywrightDriver, _port_of() (+5 more)

### Community 40 - "workflow.py"
Cohesion: 0.05
Nodes (27): JiraAttachment, JiraComment, JiraCommentList, JiraCustomField, JiraIssue, JiraProject, JiraRichText, _Model (+19 more)

### Community 41 - "DependencyFailureCode"
Cohesion: 0.07
Nodes (61): Container lifecycle, Dynamic dependency provisioning, Failure codes, Flow, Packages that cannot be obtained, Supply chain, Workspace cleanup is a different mechanism, _bound() (+53 more)

### Community 42 - "ArtifactScope"
Cohesion: 0.06
Nodes (11): ArtifactMeta, ArtifactScope, ArtifactStore, ScopedArtifacts, _prefix(), S3Backdoor, ArtifactBackdoor, ArtifactStoreContract (+3 more)

### Community 43 - "test_workspace_reaper.py"
Cohesion: 0.06
Nodes (38): AttemptGetter, AttemptStatusReader, Clock, decide(), Evidence, LeaseState, OwnerState, quarantine_removable() (+30 more)

### Community 44 - "test_session.py"
Cohesion: 0.08
Nodes (56): words(), BrowserSessionError, test_a_network_listing_failure_fails_the_session_closed(), test_deeply_nested_runner_output_is_an_invalid_response_not_a_crash(), test_every_docker_network_gateway_and_the_owner_cidrs_reach_the_proxy(), test_more_than_the_inspect_chunk_of_networks_is_covered_and_a_huge_count_fails(), test_session_ids_are_96_bits_and_tmpfs_is_nodev(), test_the_session_passes_only_this_jobs_targets_to_the_proxy_container() (+48 more)

### Community 45 - "targets.py"
Cohesion: 0.06
Nodes (59): 10. Local POC demo on Floci, allowed_origins(), _origin(), acceptance_criteria(), Story, story_of(), BrowserTarget, extract_targets() (+51 more)

### Community 46 - "keys.py"
Cohesion: 0.07
Nodes (52): approval_delete_statements(), delete_item_permitted(), encode_uuid(), DynamoJiraReportStore, _Refused, active_attempt_guard(), agent_thread(), approval() (+44 more)

### Community 47 - "test_browser_e2e_local.py"
Cohesion: 0.09
Nodes (46): tools(), DockerBrowserProvider, evidence_context(), framed(), non_get(), _nothing_left_behind(), rig_with(), run_agent() (+38 more)

### Community 48 - "run_launcher"
Cohesion: 0.08
Nodes (59): LauncherRun, run_launcher(), frame_of(), test_a_collect_only_configuration_executes_nothing(), test_a_fabricated_summary_after_the_session_is_ignored(), test_a_hookwrapper_rewriting_reports_is_a_known_forgery(), test_a_large_output_cannot_push_the_frame_away(), test_a_test_error_is_recorded_as_error() (+51 more)

### Community 49 - "dynamodb/__init__.py"
Cohesion: 0.05
Nodes (20): 4.1 Tables, 4.2 Index usage, 4.4 Conditional writes, `row_version` and transactions, 4.5 Idempotency guards, 4.6 Transactional outbox, 4.8 TTL and retention, 4. Persistence, RetryPolicy (+12 more)

### Community 50 - "worker_app"
Cohesion: 0.04
Nodes (40): Node.js adapter (2026-12-12), 6.1 Approval gates, build_dependency_preparer(), build_github_policy(), build_sandbox_manager(), build_workspace_reaper(), build_workspace_runtime(), dependency_root() (+32 more)

### Community 51 - "test_baseline_reader.py"
Cohesion: 0.08
Nodes (56): blob_bytes(), git(), reader_rig(), ReaderRig, add_member(), run(), copy_all(), run() (+48 more)

### Community 52 - "config.py"
Cohesion: 0.04
Nodes (23): _host(), ReferenceDocument, url_refusal(), canonical_host(), _embedded_ipv4(), endpoint_denials(), is_private(), parse_ip() (+15 more)

### Community 53 - "CommandRecord"
Cohesion: 0.06
Nodes (45): 7.4.2 Outcomes and aggregation, 7.4.3 Repair eligibility and routing, 7.4.6 Source coverage, Decision, redact_text(), _check_detail(), error_head(), _failed_commands() (+37 more)

### Community 54 - "test_dependency_inventory.py"
Cohesion: 0.08
Nodes (61): _bytes(), _codes(), _config(), _dump(), _excluded(), inventory_dependency_files(), _lock(), _manifest() (+53 more)

### Community 55 - "ReviseHandler"
Cohesion: 0.07
Nodes (12): 6.2.1 Review revision job (`code_change.revise`, ADR-022), CommentReader, PullRequestReader, RevisionStore, can_transition(), Revision, RevisionRejection, RevisionStatus (+4 more)

### Community 56 - "httpx"
Cohesion: 0.07
Nodes (40): classify(), gate_key(), GitHubRateLimitedError, _int_header(), RateLimit, requests_left(), response_message(), body() (+32 more)

### Community 57 - "test_operations.py"
Cohesion: 0.06
Nodes (32): _ExecutorCostQuery, FakeChanges, FakeQueue, FakeStores, local(), run(), _Sts, test_a_decision_wakes_the_workflow_through_the_dynamodb_job_queue() (+24 more)

### Community 58 - "Settings"
Cohesion: 0.05
Nodes (15): 9. Durable Jira reporting, _configured(), _settings_for_run(), open_change_service(), _load_settings(), build_jira_reporter(), _jira_authenticator(), _create_checkout_storage_parent() (+7 more)

### Community 59 - "test_browser_e2e_offline.py"
Cohesion: 0.07
Nodes (38): FakeSession, image_sha(), OfflineProvider, passwords(), RealPlanner, scope_of(), status(), store() (+30 more)

### Community 60 - "dynamo.py"
Cohesion: 0.06
Nodes (35): _empty_bucket(), pytest_collection_modifyitems(), resources(), pytest_collection_modifyitems(), _count(), handler(), _items(), _settings() (+27 more)

### Community 61 - "MetadataVerifier"
Cohesion: 0.06
Nodes (34): 7.5 Dependency provisioning and egress proxy, attested_files(), _https_fetch(), _is_tls_failure(), MetadataVerifier, published_hashes(), trust_context(), fetcher() (+26 more)

### Community 62 - "test_coding_agent.py"
Cohesion: 0.07
Nodes (36): AgentRunError, AgentPhase, anthropic_over_fake_http(), ScriptedChatModel, test_guards_of_agents_built_but_never_run_are_bounded(), anthropic_model(), ledger(), model_calls() (+28 more)

### Community 63 - "ImplementationPlan"
Cohesion: 0.05
Nodes (29): 4.7 Checkpoints and S3 offload, 9.4 Configuration (approved), Compatibility test, AgentRunUsage, ImplementationPlan, ImplementationReport, PlannedChange, Agent (+21 more)

### Community 64 - "subprocess"
Cohesion: 0.05
Nodes (38): docker(), main(), default_run(), docker_ready(), _docker(), docker_ready(), runtime_image(), _requirements() (+30 more)

### Community 65 - "run_issue.py"
Cohesion: 0.06
Nodes (41): build_event(), check_story(), serialize(), signature(), draft_pr_lines(), final_lines(), monitor(), Plan (+33 more)

### Community 66 - "_Scanner"
Cohesion: 0.07
Nodes (15): ExcludedPath, _Facts, InventoryNotice, _join(), load_ini(), _load_json(), _manifest_root(), _manifest_type() (+7 more)

### Community 67 - "json"
Cohesion: 0.06
Nodes (36): 1. What is proven locally, 2. Service-to-component map, 3. What a real deployment still needs (needs approval), 4. Floci gaps to remember, AWS deployment readiness, Cost (summary), gh_check(), _delete_bucket() (+28 more)

### Community 68 - "test_credentials.py"
Cohesion: 0.11
Nodes (54): load_credentials(), code_of(), doc(), entry(), load_doc(), test_a_directory_instead_of_a_file_is_refused(), test_a_duplicate_host_inside_one_entry_is_refused(), test_a_fifo_is_not_a_regular_file() (+46 more)

### Community 69 - "browser/test_evidence.py"
Cohesion: 0.08
Nodes (48): _check_pixel_stream(), _check_png(), _chunk_length_ok(), EvidenceStoreError, safe_page_url(), ScreenshotInvalidError, validate_screenshot_b64(), jpeg() (+40 more)

### Community 70 - "Rejection"
Cohesion: 0.07
Nodes (50): Rejection, encrypted_pdf(), gif(), objstm_pdf(), pdf(), _stream_pdf(), test_a_hidden_101_page_pdf_is_refused_by_the_page_limit(), test_a_neighbouring_outline_count_is_not_read_as_pages() (+42 more)

### Community 71 - "BrowserSession"
Cohesion: 0.11
Nodes (43): BrowserCommandError, BrowserSession, _finish(), connect_via_proxy(), exec_in(), _hits(), _login(), proxy_log() (+35 more)

### Community 72 - "ParentStatus"
Cohesion: 0.10
Nodes (28): 11.5 Multi-repository parent and child, ParentStatus, _child_values(), DynamoMultiRepoStore, _in(), _Refused, all_items(), child() (+20 more)

### Community 73 - "jira/errors.py"
Cohesion: 0.07
Nodes (21): Flow, run(), JiraAuthenticationError, JiraIntegrationError, JiraInvalidIssueReferenceError, JiraIssueNotFoundError, JiraPermissionError, JiraRateLimitError (+13 more)

### Community 74 - "test_slice5_security_fixes.py"
Cohesion: 0.06
Nodes (42): 14. Slice 2: the browser runtime (implemented and verified on real Docker), code_of(), decide(), driver_with_context(), entry(), FakeGuard, hop(), nav() (+34 more)

### Community 75 - "attachments.py"
Cohesion: 0.07
Nodes (34): media_tokens(), _note(), Budget, Candidate, check_content(), check_metadata(), context_budget_reason(), _dictionary_top_level() (+26 more)

### Community 76 - "StepResult"
Cohesion: 0.09
Nodes (9): Nodes, _out(), GateState, StepResult, WorkflowSteps, after(), after_validate(), WorkflowState (+1 more)

### Community 77 - "ProcessResult"
Cohesion: 0.08
Nodes (39): _drain(), ProcessResult, RecordingRunner, answer(), honest_response(), _launcher(), launcher_module(), payload() (+31 more)

### Community 78 - "test_pipeline_floci.py"
Cohesion: 0.08
Nodes (31): build_change_service(), all_s3_objects(), assert_token_never_stored(), change_items(), child_implementation_script(), deliver_twice(), depth(), _fresh_cli_settings() (+23 more)

### Community 79 - "AttemptStatus"
Cohesion: 0.12
Nodes (41): AttemptStatus, StubReader, _patch_baseline_files(), _node_rig(), _plan(), _sandbox_commands(), test_a_check_already_red_before_the_change_ends_blocked_without_a_repair(), test_a_check_green_before_the_change_is_failed_and_repaired() (+33 more)

### Community 80 - "test_review_fixes.py"
Cohesion: 0.07
Nodes (37): _body_length(), parse_request(), big(), Captures, chunk(), crafted_png(), png_code(), post() (+29 more)

### Community 81 - "test_source_coverage.py"
Cohesion: 0.12
Nodes (42): coverage(), delete(), mod(), new(), passing(), run(), plan(), test_a_changed_module_imported_by_a_passing_test_passes() (+34 more)

### Community 82 - "test_delivery_and_report_retry.py"
Cohesion: 0.07
Nodes (25): 6.2 Refusal, retry and failure paths, 6. End-to-end workflow, 5.4 Retries and failure, Failure, retry and idempotency, DeliveryOutcomeUnknownError, FailureReportError, recovery_for(), RetryQueue (+17 more)

### Community 83 - "test_llm_provider.py"
Cohesion: 0.07
Nodes (35): Bedrock through Floci (local only): provider `bedrock-floci`, build_cost_reporter(), require_worker_environment(), _build(), build_chat_model(), _floci_bedrock(), bedrock(), floci_bedrock() (+27 more)

### Community 84 - "DependencyPolicyError"
Cohesion: 0.07
Nodes (19): build_node_dependency_toolchain(), DirEntry, _dir_entry(), _is_regular_file(), _SafeRepoReader, validate_manifest_relpath(), DependencyPolicyError, ResolverEgress (+11 more)

### Community 85 - "test_node_image.py"
Cohesion: 0.07
Nodes (38): _image(), _node_release_manifest(), load_node_release_manifest(), NodeReleaseManifest, _dockerfile(), _fresh_manifest_cache(), _inspect(), _manifests() (+30 more)

### Community 86 - "delivered"
Cohesion: 0.09
Nodes (43): delivered(), paused_at_final(), test_a_blocked_revision_leaves_the_pull_request_untouched_and_spends_no_repair(), test_a_closed_or_merged_pull_request_is_refused(), test_a_comment_whose_author_differs_from_the_signed_event_is_refused(), test_a_crash_after_the_attempt_started_resumes_it_and_never_starts_another(), test_a_dead_job_after_the_attempt_started_ends_and_reports_it(), test_a_deleted_or_invisible_comment_is_refused() (+35 more)

### Community 87 - "pytest"
Cohesion: 0.09
Nodes (44): discover_repository_dependencies(), discover_dependencies_from_files(), Colour, test_decimals_are_plain_strings(), test_json_documents_over_300_kb_are_refused_with_a_domain_error(), test_json_is_compact_and_keeps_key_order_and_unicode(), test_malformed_timestamps_are_corrupt(), test_naive_timestamps_are_refused() (+36 more)

### Community 88 - "test_lambda_package.py"
Cohesion: 0.08
Nodes (36): application_files(), archive_contents(), build_package(), check_no_secret_names(), collect_site_files(), _install_dependencies(), main(), module_closure() (+28 more)

### Community 89 - "RepositoryProfile"
Cohesion: 0.07
Nodes (33): ProfileReader, CommandSpec, Indexing, Limits, RepositoryProfile, _Strict, builtin_profile(), builtin_profile_document() (+25 more)

### Community 90 - "created"
Cohesion: 0.08
Nodes (40): created(), change(), test_a_command_that_fills_the_disk_is_reported(), test_a_container_that_dies_unexpectedly_is_a_failed_command_never_a_pass(), test_a_symlink_in_place_of_the_workspace_directory_is_unlinked_not_followed(), test_a_symlink_planted_in_the_work_tree_is_never_followed(), test_a_timeout_removes_the_container_by_name(), test_an_image_name_chosen_at_call_time_is_validated() (+32 more)

### Community 91 - "collector.py"
Cohesion: 0.07
Nodes (24): AttachmentBundle, AttachmentCollector, AttachmentInput, AttachmentNote, _list(), model_supports_attachments(), _records(), attachment_report_section() (+16 more)

### Community 92 - "release_manifest.py"
Cohesion: 0.08
Nodes (30): image_label(), _ImageManifest, _load(), load_release_manifest(), ManifestError, _no_duplicates(), release_image_state(), gone() (+22 more)

### Community 93 - "test_change_store_dynamo.py"
Cohesion: 0.08
Nodes (35): AttemptPointers, DynamoChangeUnitOfWork, attempt_at_plan_approval(), calls(), collection(), seed_request(), service(), StepClock (+27 more)

### Community 94 - "AwsClients"
Cohesion: 0.07
Nodes (27): 8.2 Flows, AWS services (DynamoDB, SQS, S3), ADR-015: DynamoDB, SQS and S3 as the application's persistence, Bedrock through Floci: canary (2026-11-27, owner-approved), Consequences, Context, Decision, Rejected alternatives (+19 more)

### Community 95 - "operations.py"
Cohesion: 0.05
Nodes (17): add_parsers(), _hard_exit(), _reason(), _Signals, bind_log_context(), bound_log_context(), configure_logging(), get_logger() (+9 more)

### Community 96 - "mapper.py"
Cohesion: 0.08
Nodes (37): JiraUser, _full_jitter(), _custom_field(), _internal_note(), _is_option(), map_attachments(), map_comment(), map_issue() (+29 more)

### Community 97 - "LocalFilesystemArtifactStore"
Cohesion: 0.07
Nodes (22): encode_meta(), LocalFilesystemArtifactStore, _private_dir(), _read_file(), _write_new(), artifacts(), artifacts(), artifacts() (+14 more)

### Community 98 - "test_linux_sandbox_acceptance.py"
Cohesion: 0.11
Nodes (37): SubprocessRunner, _docker_run(), inspect(), mounts(), networks(), _node_sandbox(), test_a_browser_failure_leaves_nothing_of_either_runtime_behind(), test_a_python_failure_leaves_no_browser_resources_behind() (+29 more)

### Community 99 - "test_execution_adapters.py"
Cohesion: 0.11
Nodes (32): blocking_reason(), bound_tests(), check(), Counting, engine_run(), FakeChecks, FakeDependencies, passed_test() (+24 more)

### Community 100 - "ConfigurationError"
Cohesion: 0.09
Nodes (36): Branch names, Configuration (environment contract), Local only: not settings, Repository mapping and the GitHub token, Settings you set, build_browser_provider(), _require_python_image_state(), ConfigurationError (+28 more)

### Community 101 - "test_preflight.py"
Cohesion: 0.07
Nodes (28): declarations_for(), test_the_owner_preflight_record_is_stored_without_any_token(), annotations(), mappings_of(), selected(), Changes, durable(), _never() (+20 more)

### Community 102 - "ArtifactService"
Cohesion: 0.14
Nodes (34): ArtifactService, png_of_size(), artifacts(), att(), collector(), issue(), limits(), manifest() (+26 more)

### Community 103 - "classification.py"
Cohesion: 0.06
Nodes (23): Classification, classify(), _code(), _explain(), _explained(), _first_party_names(), is_test_file(), _names_changed_file() (+15 more)

### Community 104 - "ArtifactKind"
Cohesion: 0.08
Nodes (20): recorded_prs(), ArtifactError, ArtifactRedactionError, ArtifactSecretError, ArtifactTooLargeError, ArtifactKind, prepare_for_storage(), test_a_fine_grained_pat_is_redacted_from_artifact_text() (+12 more)

### Community 105 - "test_receive_webhook.py"
Cohesion: 0.10
Nodes (35): RejectionCode, VerificationResult, JiraCloudSignatureVerifier, sign(), make(), reject_code(), test_content_type_must_be_json(), test_delivery_id_missing_or_malformed_rejected() (+27 more)

### Community 106 - "test_result_capture.py"
Cohesion: 0.10
Nodes (42): extract_frame(), output(), _remove_frames(), _strip_partial_header(), node_hash(), _base(), _focus(), _node() (+34 more)

### Community 107 - "argparse"
Cohesion: 0.09
Nodes (21): main(), DotenvFile, empty_is_unset_keys(), Entry, _env_name(), EnvFileError, forbidden_when_deployed(), _markers() (+13 more)

### Community 108 - "AI Code Change Agent: Low-Level Design"
Cohesion: 0.04
Nodes (46): 10. Known limitations, 11. Deferred decisions (not implemented), 12. Last verified, 1. Purpose, 2. Scope, 3. System overview, 4. System context, 5. Container and runtime architecture (+38 more)

### Community 109 - "test_browser_release.py"
Cohesion: 0.10
Nodes (31): 19. Browser image release identity (implemented; the manifest `release/browser-image.json` is committed), _browser_image(), browser_in_use(), _browser_manifest(), _release_enforced(), require_browser_image(), _require_browser_reference(), BrowserReleaseManifest (+23 more)

### Community 110 - "pipeline.py"
Cohesion: 0.10
Nodes (24): AcceptanceCommandError, AcceptanceError, CommandResult, GitInfo, checkbox_state(), document_hashes(), _cases(), CommandRunner (+16 more)

### Community 111 - "test_portable_paths.py"
Cohesion: 0.10
Nodes (34): ArtifactStorageError, find_repository_root(), ensure_private_root(), _refuse(), storage_root_diagnostic(), test_root_creation_needs_an_existing_parent_and_is_created_private(), checkout(), make_checkout() (+26 more)

### Community 112 - "test_revision_slots.py"
Cohesion: 0.10
Nodes (35): before_start(), _overlapped(), start_attempt(), _set(), test_a_change_before_the_agent_starts_runs_no_model_and_spends_no_slot(), test_a_crash_before_the_record_names_its_attempt_adopts_that_attempt(), test_a_dead_job_before_the_agent_releases_the_reservation_once(), test_a_duplicate_job_of_a_refused_revision_changes_nothing() (+27 more)

### Community 113 - "orchestration/intake.py"
Cohesion: 0.08
Nodes (16): RepositoryAccess, live_guidance(), _failed(), LiveRepositoryResolver, record(), selection_failure(), story_text(), RepositoryVerification (+8 more)

### Community 114 - "CommentJira"
Cohesion: 0.11
Nodes (33): marker(), report_text(), ReportState, rig(), test_a_permanent_failure_is_recorded_once(), test_a_report_is_stored_before_the_post_and_settles_out_of_the_retry_index(), test_a_stale_claim_is_recovered_once_and_concurrent_claims_get_one_winner(), test_cancel_settles_only_a_pending_report() (+25 more)

### Community 115 - "Job"
Cohesion: 0.10
Nodes (30): Job, _dead(), job(), _ok(), _retry(), _RetryAfter, _slow(), test_a_claimed_job_is_logged_with_its_attempt_and_never_its_payload() (+22 more)

### Community 116 - "make_client"
Cohesion: 0.09
Nodes (29): make_client(), _get(), test_backoff_is_capped(), test_connection_error_retried_then_unavailable(), test_logs_never_contain_secrets(), test_malformed_json(), test_non_json_content_type_rejected(), test_non_object_json_rejected() (+21 more)

### Community 117 - "test_dependency_selection.py"
Cohesion: 0.11
Nodes (42): discover(), _names(), _refused(), test_a_conflict_between_requirements_and_pyproject_groups_surfaces(), test_a_dependency_bearing_or_unparseable_setup_cfg_alone_blocks(), test_a_dev_only_requirements_file_keeps_the_pyproject_selection(), test_a_hostile_setup_cfg_line_is_parsed_in_linear_time(), test_a_huge_dotted_key_is_refused_quickly() (+34 more)

### Community 118 - "Rig"
Cohesion: 0.10
Nodes (33): TransientStepError, Rig, agent_error(), anthropic_status(), at_deliver_github_read(), at_implement_model(), at_implement_store(), at_plan_jira() (+25 more)

### Community 119 - "test_architecture.py"
Cohesion: 0.07
Nodes (30): _imports(), test_application_depends_only_inward(), test_domain_has_no_http_or_web_imports(), test_httpx_is_a_runtime_dependency(), test_no_http_route_exposes_jira_rest(), test_no_http_write_calls_in_jira_integration(), test_the_reporter_only_adds_a_comment(), files() (+22 more)

### Community 120 - "ListBaseline"
Cohesion: 0.10
Nodes (31): WorkspaceStatus, ListBaseline, make_runtime(), spec(), test_a_bundle_under_the_root_is_mounted_read_only_for_validation(), test_other_directories_are_refused(), test_the_agent_sandbox_mounts_the_bundle_read_only_and_stays_offline(), test_without_a_configured_root_no_bundle_can_be_mounted() (+23 more)

### Community 121 - "DestinationPolicy"
Cohesion: 0.08
Nodes (25): _browser_policy(), DestinationPolicy, decide(), _policy(), split_authority(), Verdict, test_an_owner_denied_host_also_denies_its_subdomains_and_cidrs_are_honoured(), test_the_host_addresses_the_runtime_gives_the_container_are_collected() (+17 more)

### Community 122 - "driver"
Cohesion: 0.07
Nodes (27): secret_variants(), granted(), post(), PostRoute, test_a_route_decision_that_raises_is_a_refusal_never_a_hang(), test_a_valid_login_reaches_the_driver_with_the_default_timeout(), test_credentials_are_scrubbed_from_every_output_the_page_can_influence(), test_get_and_head_still_work_while_a_grant_is_open() (+19 more)

### Community 123 - "test_queue_stubbed.py"
Cohesion: 0.14
Nodes (38): serialize_item(), claimed(), _client(), condition_failed(), FixedClock, job_item(), message(), receive() (+30 more)

### Community 124 - ".build"
Cohesion: 0.06
Nodes (18): 6.4 The Deep Agent, Failure policy, Known live-provider limits (not verified live), Multimodal Jira attachments (design), Not in scope, Provider representation, Reason codes (prompt and Jira report show the code as is), Security boundaries (unchanged or added) (+10 more)

### Community 125 - "StoryContext"
Cohesion: 0.09
Nodes (34): MultiRepoBrief, StoryContext, _attachments_text(), _browser_block(), implementation_system(), implementation_task(), _multi_repo_block(), planning_system() (+26 more)

### Community 126 - "Decision"
Cohesion: 0.11
Nodes (33): commit_message(), decide(), CheckKind, Decision, test_a_manifest_naming_a_report_that_did_not_pass_never_publishes(), _without_source_coverage(), check(), compiled() (+25 more)

### Community 127 - "cli/mappings.py"
Cohesion: 0.12
Nodes (23): _default_store(), _run(), run_mappings(), build_repository_mappings(), RepositoryMapping, DynamoRepositoryMappingStore, MappingExistsError, _MappingKey (+15 more)

### Community 128 - "test_result_capture_fix_wave2.py"
Cohesion: 0.12
Nodes (36): id_hashes(), _baseline(), _collect(), _extract(), _partial(), test_a_baseline_with_collection_errors_keeps_the_files_that_collected(), test_a_change_that_repairs_a_collection_error_passes(), test_a_changed_plugin_file_or_an_incomplete_plugin_list_forces_the_check() (+28 more)

### Community 129 - "ChangeConflictError"
Cohesion: 0.07
Nodes (21): 5.1 Unit of work, ChangeUnitOfWork, ChangeConflictError, ConcurrentModificationError, _attempt_refused(), failure(), duplicate(), MemoryChangeUow (+13 more)

### Community 130 - "SandboxLimits"
Cohesion: 0.08
Nodes (18): sandbox_run_argv(), SandboxLimits, SandboxManager, test_a_bundled_plugin_runs_async_tests_in_validation_and_the_sandbox(), box(), _docker(), docker_ready(), leftovers() (+10 more)

### Community 131 - "source_coverage.py"
Cohesion: 0.08
Nodes (24): _ancestors(), _beside(), classify(), _computed_import(), evaluate(), Evidence, import_targets(), _imports() (+16 more)

### Community 132 - "aws_lambda_function.webhook"
Cohesion: 0.09
Nodes (43): aws_apigatewayv2_api.webhook, aws_apigatewayv2_integration.webhook, aws_apigatewayv2_route.jira, aws_apigatewayv2_stage.default, aws_cloudwatch_log_group.function, aws_iam_role_policy.webhook, aws_iam_role_policy.webhook_secret, aws_iam_role.webhook (+35 more)

### Community 133 - "test_token_estimate.py"
Cohesion: 0.07
Nodes (23): task_message(), count_tokens(), summarization_token_counter(), _att(), test_a_pdf_block_counts_by_pages_not_by_its_base64_length(), test_an_image_counts_by_its_dimensions_never_by_its_byte_size(), test_anthropic_document_blocks_and_invalid_base64_are_never_counted_as_text(), test_each_distinct_document_is_decoded_once() (+15 more)

### Community 134 - "test_jira_webhook_simulator.py"
Cohesion: 0.10
Nodes (26): check_repositories(), describe_response(), fetch_issue(), main(), printable(), RefusedError, repository_mappings(), require_loopback() (+18 more)

### Community 135 - "test_stored_target.py"
Cohesion: 0.08
Nodes (21): ArtifactIntegrityError, WorkflowError, _transient(), is_transient_model_error(), RefusingPublisher, RevocableReader, run(), test_a_branch_pushed_by_an_earlier_delivery_run_is_still_named() (+13 more)

### Community 136 - "test_intake_resolution.py"
Cohesion: 0.11
Nodes (26): repo_state(), ScriptedAccess, mapping_item(), live_coordinator(), test_children_follow_dependencies_then_the_declared_order(), test_every_child_carries_the_target_the_live_check_authorised(), test_more_repositories_than_the_limit_are_refused_without_extra_requests(), test_the_child_job_stores_the_childs_target_on_its_attempt() (+18 more)

### Community 137 - "test_delivery_evidence.py"
Cohesion: 0.10
Nodes (34): captured(), honest(), runs_tests(), answer(), on_run(), run(), automatic(), awaiting_final() (+26 more)

### Community 138 - "browser/runner.py"
Cohesion: 0.08
Nodes (20): BrowserDriver, _changes_state(), _cookie_domain_matches(), _dispatch(), _error(), _fixed_point(), _handle(), _key_names() (+12 more)

### Community 139 - "ResumeHandler"
Cohesion: 0.10
Nodes (23): ResumeHandler, build_graph(), checked_thread_id(), _config(), WorkflowRunner, test_the_runner_starts_on_one_saver_and_resumes_on_another(), handler(), FakeGraph (+15 more)

### Community 140 - "CodeChangeRequest"
Cohesion: 0.07
Nodes (5): ChangeStore, CodeChangeRequest, MemoryChangeStore, _State, test_every_partition_intake_touches_matches_a_leading_key_prefix()

### Community 141 - "FakeGitHub"
Cohesion: 0.12
Nodes (3): Request, MultiHub, FakeGitHub

### Community 142 - "._call"
Cohesion: 0.08
Nodes (11): Classified, classify(), _classify_cancellation(), resolve_failure(), terminal_error(), transport_error(), deserialize_item(), _failure_args() (+3 more)

### Community 143 - "FakeDriver"
Cohesion: 0.14
Nodes (26): FakeDriver, one(), req(), run(), test_bad_arguments(), test_bad_ids_are_invalid_request_with_null_id(), test_close_ends_the_loop_and_later_requests_are_not_answered(), test_driver_errors_keep_their_code() (+18 more)

### Community 144 - "test_pytest_env.py"
Cohesion: 0.13
Nodes (31): 7.4.1 Pytest plugins, pytest_env(), _release(), install(), addopts(), async_project(), container_env(), dist() (+23 more)

### Community 145 - "test_proxy_ready_gate.py"
Cohesion: 0.11
Nodes (22): BrowserProxy, HostAddresses, main(), _policy_parser(), fake_dns(), make(), failing(), started() (+14 more)

### Community 146 - "DurableJiraReporter"
Cohesion: 0.07
Nodes (4): 5.7 Dead hooks and maintenance, DurableJiraReporter, JiraReportStore, _Missing

### Community 147 - "test_collector.py"
Cohesion: 0.12
Nodes (25): artifacts(), _att(), _Broken, _collector(), _issue(), _Reader, scope(), test_a_blob_that_cannot_be_fetched_again_is_reported_not_retried_forever() (+17 more)

### Community 148 - "test_makefile.py"
Cohesion: 0.12
Nodes (31): add_mappings_parser(), _cli(), _parsed(), _phony(), _recipe(), _repo_make(), _targets(), test_acceptance_cleans_up_on_any_exit() (+23 more)

### Community 149 - "test_reference_hosts.py"
Cohesion: 0.11
Nodes (33): host_allowed(), _hosts(), load_reference_sources(), normalize_host(), ReferenceSources, hop(), _public(), site() (+25 more)

### Community 150 - "2.2 Worker (`worker_app`, `composition.py:517-664`)"
Cohesion: 0.08
Nodes (20): 2.2 Worker (`worker_app`, `composition.py:517-664`), CostQuery, _line(), session_summary(), task_report(), Totals, totals(), CostReporter (+12 more)

### Community 151 - "test_local_status.py"
Cohesion: 0.10
Nodes (22): main(), _client(), _default_queue_name(), _missing(), _outbox_client(), _queue_stub(), _queue_with(), _Stub (+14 more)

### Community 152 - "PriceTable"
Cohesion: 0.09
Nodes (18): bedrock_base_model(), CallCost, ModelPricing, PriceTable, TokenUsage, build_fallback_model(), build_price_table(), settings() (+10 more)

### Community 153 - "test_proxy.py"
Cohesion: 0.13
Nodes (25): fetch(), get(), make_proxy(), ok(), start_server(), test_a_connect_timeout_is_a_502_not_a_hang(), test_a_long_one_way_download_is_not_cut_by_the_quiet_client_side(), test_a_redirect_is_a_new_request_and_is_judged_on_its_own() (+17 more)

### Community 154 - "test_workflow_browser.py"
Cohesion: 0.12
Nodes (25): FakeProvider, _Port, rig_for(), status(), test_a_browser_that_cannot_start_also_hides_the_credential_references(), test_a_browser_that_cannot_start_does_not_fail_the_attempt(), test_a_cleanup_failure_after_the_agent_finished_keeps_the_result(), test_a_labelled_target_gets_one_fresh_session_per_phase_run() (+17 more)

### Community 155 - "test_reference_fetcher.py"
Cohesion: 0.09
Nodes (27): fetcher(), html_to_text(), ok(), test_a_configured_redirect_limit_is_honoured(), once(), test_a_configured_url_cap_is_enforced_and_stated_in_the_tool_description(), handler(), test_a_host_resolving_to_public_and_private_addresses_is_refused() (+19 more)

### Community 156 - "preflight.py"
Cohesion: 0.09
Nodes (22): 3.3 Intake job (`code_change.intake`), resolve_declared(), named_reference(), plan_dependencies(), Preflight, preflight_repositories(), problem_line(), _safe_text() (+14 more)

### Community 158 - "BudgetGuard"
Cohesion: 0.09
Nodes (17): 6.5 Model providers, 6.6 Cost ledger and budget, 6.7 Tracing, 6. Agent orchestration, Capture, Persistence and idempotency, BudgetExceededError, BudgetGuard (+9 more)

### Community 159 - "aws_local_test.py"
Cohesion: 0.11
Nodes (17): check(), check_instance(), check_resources(), check_sandbox(), check_webhook_to_worker(), post(), check_worker(), Instance (+9 more)

### Community 160 - "test_usage_dynamo.py"
Cohesion: 0.10
Nodes (20): CostRow, LlmCallRecord, DynamoUsageStore, _Joins, _order(), MemoryStore, all_items(), call() (+12 more)

### Community 161 - "test_release_enforcement.py"
Cohesion: 0.14
Nodes (23): execution_adapters(), _release_manifest(), require_execution_image(), _require_release_identity(), ReleaseManifest, _fresh_manifest_cache(), _manifest(), _no_manifest() (+15 more)

### Community 162 - "revision_store.py"
Cohesion: 0.12
Nodes (17): 4.3 Entities and key patterns, RevisionConflictError, predecessors(), revision(), revision_slot(), DynamoRevisionStore, _opt_str(), _refused() (+9 more)

### Community 163 - "JobQueue"
Cohesion: 0.07
Nodes (9): 8.1 State machine, 8.3 Outbox evaluated, 8.4 Duplicate safety, 8.5 Dead jobs: every DEAD path runs the job kind's hook, 8.6 Jira reports (durable reporting), 8. Job model: DynamoDB state, SQS delivery, transactional outbox, JobQueue, _cancelled_by() (+1 more)

### Community 164 - "FakeContext"
Cohesion: 0.07
Nodes (9): FakeBrowser, FakeContext, _Loc, _LoginPage, __aenter__(), _targets(), test_a_second_submit_url_with_another_or_state_changing_query_is_refused(), test_an_http_error_page_without_a_password_field_is_not_signed_in() (+1 more)

### Community 165 - "BrowserEvidenceContext"
Cohesion: 0.10
Nodes (15): 17. Slice 4: credentials, screenshots the model can see, browser evidence (implemented), BrowserEvidenceContext, BrowserEvidenceSink, _one_line(), safe_title(), StoredEvidence, ValidatedScreenshot, LoginAttempts (+7 more)

### Community 166 - "test_resolver_tls.py"
Cohesion: 0.13
Nodes (26): classify_resolver_failure(), corporate_ca_certificates(), ca_file(), _env(), FakeDocker, _mounts(), _pem_certificate(), _preparer() (+18 more)

### Community 167 - "test_costs.py"
Cohesion: 0.13
Nodes (22): anthropic_message(), _error_response(), handler(), MemoryQuery, MemoryStore, result(), _scenario(), test_a_failed_call_without_streamed_usage_is_unknown_and_adds_nothing_known() (+14 more)

### Community 168 - "test_engine_fix_wave.py"
Cohesion: 0.15
Nodes (27): _hiding(), test_a_change_that_repairs_a_baseline_collection_error_passes(), answer(), test_a_hook_added_to_a_helper_module_is_compared_with_the_baseline(), test_a_module_named_in_pytest_plugins_is_compared_with_the_baseline(), test_a_plain_source_change_still_needs_no_baseline(), _cmd(), collect() (+19 more)

### Community 169 - "test_execution_release_candidate.py"
Cohesion: 0.12
Nodes (23): _browser_runtime(), build_candidate(), CandidateError, _inspect(), main(), _run_chrome(), browser_docker(), docker() (+15 more)

### Community 170 - "test_image_identity.py"
Cohesion: 0.09
Nodes (21): _has_digest(), image_identity_state(), _parse(), Docker, _settings(), test_a_different_image_id_is_a_mismatch(), test_a_digest_reference_must_be_among_the_local_image_repo_digests(), test_a_matching_image_id_is_verified_by_inspecting_the_id_itself() (+13 more)

### Community 171 - "test_execution_image.py"
Cohesion: 0.12
Nodes (25): _dockerfile(), FakeDocker, LabelledDocker, launcher_protocol(), _run(), _settings(), test_an_image_built_before_the_result_protocol_is_outdated_and_rebuilt(), test_an_image_with_the_current_protocol_is_present_and_not_rebuilt() (+17 more)

### Community 172 - "json_response"
Cohesion: 0.16
Nodes (30): comment_payload(), comments_page(), json_response(), handler(), _reader(), test_bad_comment_page_shape(), test_comment_total_cap_marks_truncation(), handler() (+22 more)

### Community 173 - "test_settings.py"
Cohesion: 0.13
Nodes (28): s(), test_a_deployed_worker_or_cli_loads_without_the_webhook_keys(), test_a_shells_aws_variables_never_configure_the_application(), test_aws_defaults_name_the_local_resources(), test_aws_resource_names_are_validated(), test_configured_github_outside_development_and_test_requires_a_manual_final_gate(), test_cost_settings_are_read_from_the_environment(), test_cost_settings_default_to_the_documented_values() (+20 more)

### Community 174 - "score.py"
Cohesion: 0.16
Nodes (26): GateResult, GateSpec, _block(), blocked(), Case, _file_of(), _junit_gate(), parse_junit() (+18 more)

### Community 175 - "RepositorySelectionError"
Cohesion: 0.11
Nodes (13): normalise_keyword(), parse_declaration(), _reference(), _text(), exact_reference(), RepositoryReference, RepositorySelectionError, valid_name() (+5 more)

### Community 176 - "test_blocked_validation.py"
Cohesion: 0.14
Nodes (20): assert_blocked_without_delivery(), bad(), FailingAfterImplementation, implement(), kinds(), on_test(), rig_with(), run() (+12 more)

### Community 177 - "test_graphify_hook.py"
Cohesion: 0.20
Nodes (22): repo(), Repo, runs(), test_added_renamed_and_deleted_files_are_reflected(), test_check_fails_when_graphify_fails(), test_check_passes_when_fresh_and_fails_when_stale(), test_commit_all_flag_includes_the_refreshed_graph(), test_commit_without_source_changes_does_not_rebuild() (+14 more)

### Community 178 - "build_browser_tools"
Cohesion: 0.13
Nodes (25): 15. Slice 3: agent tools, Story targets and worker wiring (implemented), 7. Agent tools (smallest surface), build_browser_tools(), browser_click(), browser_console(), browser_fill(), browser_login(), browser_open() (+17 more)

### Community 179 - "test_checkpointer_dynamo.py"
Cohesion: 0.12
Nodes (11): _blob_graph(), BlobState, _config(), env(), Env, _payload(), test_checkpoints_expire_after_the_configured_retention(), test_floci_enforces_the_dynamodb_item_size_limit() (+3 more)

### Community 180 - "test_verify_cli.py"
Cohesion: 0.12
Nodes (17): add_acceptance_parser(), build_parser(), commit(), hub(), run(), settings(), test_a_missing_or_invalid_pat_fails_without_echoing_it(), test_a_next_page_on_another_host_is_refused() (+9 more)

### Community 181 - "execution_references.py"
Cohesion: 0.14
Nodes (17): _aliases(), _argument(), _checked(), _dotted(), _hides_failure(), _ignored(), _literal(), _may_not_pass() (+9 more)

### Community 182 - "acca_pytest_launcher.py"
Cohesion: 0.10
Nodes (13): encode_frame(), _fail(), _final(), id_hash(), id_key(), ids_digest(), _inside(), main() (+5 more)

### Community 183 - "test_env_scripts.py"
Cohesion: 0.23
Nodes (25): assert_no_values(), files(), run(), test_a_file_that_is_not_utf8_is_reported_by_path_only(), test_an_advanced_setting_is_known_and_survives_a_sync(), test_an_empty_required_key_counts_as_missing(), test_an_unclosed_quote_never_turns_value_lines_into_key_names(), test_apply_backs_up_and_rewrites_with_the_example_comments() (+17 more)

### Community 184 - "graphify-validation.yml"
Cohesion: 0.08
Nodes (30): concurrency, cancel-in-progress, group, if, runs-on, steps, timeout-minutes, jobs (+22 more)

### Community 185 - "aws/outputs.tf"
Cohesion: 0.11
Nodes (30): aws_cloudwatch_log_group.worker, aws_cloudwatch_metric_alarm.jobs_dlq, aws_dynamodb_table.this, aws_iam_role_policy.worker, aws_s3_bucket_lifecycle_configuration.this, aws_s3_bucket_public_access_block.this, aws_s3_bucket_server_side_encryption_configuration.this, aws_s3_bucket.this (+22 more)

### Community 186 - "test_node_adapter_wiring.py"
Cohesion: 0.09
Nodes (15): _require_image_identity(), _require_node_image(), check_image_present(), _image_missing(), _docker(), docker_ready(), _exec(), sandbox() (+7 more)

### Community 187 - "test_publisher_revision.py"
Cohesion: 0.15
Nodes (19): DeliveryOutcome, PublishRig, test_a_branch_of_any_format_is_delivered_retried_and_revised(), commits(), test_first_delivery_and_revision_commit_as_the_configured_identity(), test_two_repositories_are_committed_as_the_same_identity(), who(), delivered() (+11 more)

### Community 188 - "CliStores"
Cohesion: 0.12
Nodes (13): ReportRecord, _changes(), _costs(), _jobs(), _line_buffered_output(), _report_row(), _reports(), run() (+5 more)

### Community 189 - "test_paths_fs_policy.py"
Cohesion: 0.11
Nodes (21): DirectoryBaseline, base(), cmd(), profile(), test_a_command_id_that_is_not_in_the_profile_is_blocked(), test_a_fifo_in_a_tree_never_blocks_a_read_or_a_write(), test_a_profile_command_becomes_an_approved_command(), test_create_never_overwrites_and_modify_needs_an_existing_file() (+13 more)

### Community 190 - "test_revision_webhook.py"
Cohesion: 0.17
Nodes (21): adf(), comment_payload(), policy(), send(), story_known(), test_a_comment_event_without_its_issue_or_comment_is_refused(), test_a_comment_in_another_project_is_out_of_scope(), test_a_comment_on_a_story_without_a_request_is_ignored() (+13 more)

### Community 191 - "ReferenceRefusedError"
Cohesion: 0.09
Nodes (10): ReferenceRefusedError, address_is_public(), HttpReferenceFetcher, _resolve(), test_a_refusal_code_with_a_newline_or_spaces_is_sanitised(), fetch(), test_every_redirect_hop_is_checked_against_the_allow_list(), test_html_with_megabytes_of_head_scripts_still_yields_its_body_text() (+2 more)

### Community 192 - "to_rich_text"
Cohesion: 0.17
Nodes (24): _attr(), _blocks(), _children(), _inline(), _list(), _render(), _State, to_rich_text() (+16 more)

### Community 193 - "usage_store.py"
Cohesion: 0.11
Nodes (14): decode_decimal(), encode_decimal(), _AlreadyRecorded, _AttemptInfo, _bool(), _cost_text(), _opt_str(), _record() (+6 more)

### Community 194 - "frame"
Cohesion: 0.19
Nodes (24): verify_run(), focus(), frame(), _baseline(), _extract(), test_1001_created_tests_and_a_600_character_id_pass(), test_a_baseline_frame_keeps_per_file_counts_ids_and_deselection(), test_a_config_change_that_deselects_more_is_blocked() (+16 more)

### Community 195 - "test_scrubbing_variants.py"
Cohesion: 0.11
Nodes (15): Cdp, Context, encoded_forms(), Log, logged_in_driver(), _new_page(), _noop(), test_a_cleanup_that_raises_is_logged_by_type_and_still_removes_the_network() (+7 more)

### Community 196 - "test_delivery_eligibility.py"
Cohesion: 0.21
Nodes (24): _evidence(), passed(), baseline(), refusals(), _runner(), test_a_blocked_source_coverage_check_is_refused_whatever_the_decision(), test_a_legacy_report_is_refused_first_as_missing_evidence(), test_a_legacy_report_without_evidence_is_never_deliverable() (+16 more)

### Community 197 - "build_search_tool"
Cohesion: 0.10
Nodes (14): Multi-repository, research and cost guards (2026-11-26), build_search_tool(), ReferenceSearcher, SearchHit, SearchResult, build_reference_tools(), FakeSearcher, test_a_billed_search_error_is_recorded_and_refused_to_the_agent() (+6 more)

### Community 198 - "environment"
Cohesion: 0.07
Nodes (29): name, FLOCI_DEFAULT_REGION, FLOCI_SERVICES_DOCKER_NETWORK, FLOCI_SERVICES_UI_BIND_ADDRESS, FLOCI_SERVICES_UI_IMAGE, FLOCI_STORAGE_MODE, FLOCI_STORAGE_PERSISTENT_PATH, FLOCI_STORAGE_SERVICES_DYNAMODB_ITEM_LAYOUT (+21 more)

### Community 199 - "test_dependency_bundle_docker.py"
Cohesion: 0.11
Nodes (11): dependency_args(), container_env(), launcher_argv(), PythonContainerToolchain, runs_pytest(), preparer(), sandbox(), sandbox_without_bundle() (+3 more)

### Community 200 - "test_resolver_tls_docker.py"
Cohesion: 0.13
Nodes (16): egress_hosts(), EgressViaTestNetwork, Index, Pki, _preparer(), _request(), _requirements(), _run() (+8 more)

### Community 201 - "jira_report_store.py"
Cohesion: 0.10
Nodes (8): Clock, SystemClock, _default_sleep(), _ts(), idle(), jobs(), test_an_empty_queue_with_a_pending_outbox_item_is_not_idle(), test_default_sleep_and_clock()

### Community 202 - "world.py"
Cohesion: 0.11
Nodes (15): docker(), Resources, KillOnFirstCall, main(), rig(), sandboxes_of(), dump(), implementation_script() (+7 more)

### Community 203 - "test_repair_cycles.py"
Cohesion: 0.19
Nodes (20): assert_not_delivered(), automatic(), bad(), kinds(), run(), test_a_change_that_passes_first_time_spends_no_repair_cycle(), test_a_failed_run_still_records_its_usage(), implement() (+12 more)

### Community 204 - "test_errors.py"
Cohesion: 0.17
Nodes (20): assert_clean(), _Broken, cancelled(), failed(), sleeps(), Sleeps, stubbed(), test_cancellation_for_other_reasons_names_the_reason_only() (+12 more)

### Community 205 - "browser-image-release.yml"
Cohesion: 0.07
Nodes (28): concurrency, cancel-in-progress, group, defaults, run, BUILDX_NO_DEFAULT_ATTESTATIONS, REFERENCE, jobs (+20 more)

### Community 206 - "execution-image-release.yml"
Cohesion: 0.07
Nodes (28): concurrency, cancel-in-progress, group, defaults, run, BUILDX_NO_DEFAULT_ATTESTATIONS, REFERENCE, jobs (+20 more)

### Community 207 - "node-image-release.yml"
Cohesion: 0.07
Nodes (28): concurrency, cancel-in-progress, group, defaults, run, BUILDX_NO_DEFAULT_ATTESTATIONS, REFERENCE, jobs (+20 more)

### Community 208 - "GateStatus"
Cohesion: 0.18
Nodes (21): decide(), GateStatus, _filled(), _gate(), _replace(), test_a_blocked_mandatory_gate_is_blocked(), test_a_complete_local_pass_is_approved(), test_a_duplicate_gate_is_incomplete() (+13 more)

### Community 209 - "Worker"
Cohesion: 0.13
Nodes (7): _code(), _correlation_ids(), Worker, test_a_dead_hook_cut_off_by_the_maintenance_budget_counts_as_a_failure(), test_shutdown_lets_a_short_job_finish(), test_the_dispatcher_relays_on_its_interval_and_sweeps_on_its_own(), test_the_relay_keeps_dispatching_while_jira_reporting_hangs()

### Community 210 - "test_agent_integration.py"
Cohesion: 0.11
Nodes (15): story(), test_a_multi_repository_run_is_told_what_the_other_repositories_are_for(), test_a_single_repository_run_is_told_what_its_repository_is_for(), test_nothing_is_added_without_a_mapping(), build(), captured(), _Session, settings() (+7 more)

### Community 211 - "MemoryReportStore"
Cohesion: 0.08
Nodes (3): ReportClaim, Clock, MemoryReportStore

### Community 212 - "test_workspace_reaper_dynamo.py"
Cohesion: 0.16
Nodes (13): JobLease, ServiceAttemptStatus, StoreOwnershipReader, now(), test_a_completed_job_removes_and_an_unreadable_state_skips(), test_a_lease_held_by_another_worker_is_kept(), test_an_active_lease_keeps_and_an_expired_one_removes(), test_an_expired_lease_within_the_grace_is_kept() (+5 more)

### Community 213 - "frame_untrusted"
Cohesion: 0.13
Nodes (13): render(), lines(), render(), build_reference_tool(), fetch_reference(), frame_untrusted(), one_line(), safe_code() (+5 more)

### Community 214 - "RepositoryResolution"
Cohesion: 0.13
Nodes (10): map_keywords(), MappedRepository, RepositoryResolution, _single_repository(), item(), test_an_unknown_keyword_refuses_the_whole_story(), test_one_unusable_mapping_refuses_the_whole_story(), test_repositories_follow_the_declared_order_not_the_stored_order() (+2 more)

### Community 215 - "test_reference_search.py"
Cohesion: 0.16
Nodes (14): AnthropicDocumentSearch, _secondary(), FakeMessages, provider(), result_block(), test_a_search_error_object_is_refused(), test_official_documentation_ranks_before_registries_and_raw_sources(), test_only_https_urls_on_allowed_hosts_are_returned_with_a_timestamp() (+6 more)

### Community 216 - "test_aws_terraform.py"
Cohesion: 0.12
Nodes (17): allowed(), run_prepare(), setting_names(), statements(), test_artifacts_are_write_once(), test_every_environment_variable_the_stack_sets_is_a_setting(), test_no_wildcard_action_resource_or_scan(), test_node_is_optional_and_off_by_default() (+9 more)

### Community 217 - "test_safety.py"
Cohesion: 0.19
Nodes (16): credentials_are_dummy(), inspect_safety(), _load(), _git(), _settings(), test_a_clean_loopback_checkout_may_run(), test_a_developer_profile_is_not_the_session_key(), test_a_dirty_tree_is_local_but_not_a_pass() (+8 more)

### Community 218 - "test_story_selection.py"
Cohesion: 0.11
Nodes (12): 3.4 Repository resolution (live, PAT-authorised; no model), declarations_of(), RepositoryMappingReader, resolve_summary(), test_a_malformed_value_is_invalid(), test_a_name_that_would_normalise_silently_is_invalid(), test_a_summary_without_a_declaration_never_falls_back_to_the_description(), test_annotations_and_the_dependency_section_annotate_selected_repositories() (+4 more)

### Community 219 - "Duplex"
Cohesion: 0.09
Nodes (5): Duplex, _ProcessDuplex, Spawner, SubprocessSpawner, test_subprocess_spawner_exchanges_lines_with_a_real_process()

### Community 220 - "test_browser_login_redirect_docker.py"
Cohesion: 0.14
Nodes (13): _requirements(), bodies(), login(), _requirements(), test_a_307_or_308_answer_to_the_login_post_never_repeats_the_password(), test_a_get_redirect_chain_to_a_state_changing_path_never_reaches_it(), test_a_redirect_of_the_login_post_to_a_state_changing_path_is_not_followed(), test_a_second_submit_button_with_a_state_changing_query_makes_it_no_login_form() (+5 more)

### Community 221 - "test_live_repository_check.py"
Cohesion: 0.15
Nodes (17): pat_auth(), body(), _connect(), _no_sleep(), no_wait_policy(), resolve(), rig(), test_a_granted_python_repository_resolves_to_its_canonical_target() (+9 more)

### Community 222 - "test_teardown_shield.py"
Cohesion: 0.15
Nodes (12): drain_teardowns(), tear_down(), _teardown_done(), Runtime, Sandboxes, test_a_second_cancellation_cannot_interrupt_the_teardown(), test_a_teardown_cut_off_by_cancellation_can_be_awaited_before_the_loop_closes(), test_both_steps_run_in_order() (+4 more)

### Community 223 - "test_pipeline.py"
Cohesion: 0.22
Nodes (15): h2_status(), test_a_marked_checkbox_is_still_not_granted_by_the_pipeline(), test_a_passing_report_does_not_authorize_anthropic_github_aws_or_h2(), FakeRunner, git_info(), settings(), test_a_changed_owner_document_blocks_the_run(), test_a_failing_suite_stays_blocked_and_owner_stays_unauthorized() (+7 more)

### Community 224 - "_env.sh"
Cohesion: 0.15
Nodes (20): ensure_queue(), queue_attribute(), 10-sqs.sh script, 20-s3.sh script, create_table(), ensure_table(), gsi_layout(), 60-dynamodb.sh script (+12 more)

### Community 225 - "test_story_and_reporting.py"
Cohesion: 0.16
Nodes (15): CommentStatus, ReportOutcome, reporter(), test_a_permanent_comment_failure_is_reported_as_permanent(), test_a_retryable_comment_failure_is_reported_as_failed_not_raised(), test_comment_post_failures_are_classified(), test_comment_post_returns_the_created_comment_id(), test_comment_post_timeout_is_retryable_and_never_retried_inside() (+7 more)

### Community 226 - "test_node_checks_docker.py"
Cohesion: 0.18
Nodes (15): _check(), baseline(), _docker(), docker_ready(), _pkg(), test_a_failing_lint_is_blamed_on_the_change_only_when_the_base_passes(), test_a_js_file_with_jsx_defers_to_the_repository_script(), test_a_jsx_change_is_judged_by_the_repository_lint_script_in_the_sandbox() (+7 more)

### Community 227 - "search_docs"
Cohesion: 0.09
Nodes (22): Architecture (fixed), Browser targets, Code graph, Engineering, Security invariants, Amendments (2026-11-25, owner-approved), ADR-011: Harness-side reference fetching for the coding agent, Alternatives (+14 more)

### Community 228 - "aws_instance.worker"
Cohesion: 0.15
Nodes (23): aws_iam_instance_profile.worker, aws_iam_role_policy_attachment.worker_ssm, aws_iam_role.worker, aws_instance.worker, aws_s3_object.source, aws_security_group.worker, aws_vpc_security_group_egress_rule.worker, data.aws_iam_policy_document.assume_ec2 (+15 more)

### Community 229 - "JiraOutcomeReporter"
Cohesion: 0.12
Nodes (7): _adf(), _adf_text(), _classify(), JiraOutcomeReporter, _retry_after(), jira_reporter(), test_adf_always_has_a_block_node_even_for_blank_text()

### Community 230 - "aws/variables.tf"
Cohesion: 0.16
Nodes (20): data.aws_vpc.worker, Terraform module: infra/terraform/aws, local.worker_environment, module.webhook, provider.aws, var.app_env, var.aws_region, var.browser_enabled (+12 more)

### Community 231 - "run"
Cohesion: 0.18
Nodes (13): tool(), answer(), down(), note(), plan_answer(), provider(), respond(), run() (+5 more)

### Community 232 - "build_delivery_publishers"
Cohesion: 0.13
Nodes (14): build_delivery_publishers(), build_jira_reader(), commit_identity(), settings(), test_an_invalid_identity_email_is_refused_without_echoing_it(), test_an_unusable_identity_name_is_refused(), test_pull_request_creation_without_a_whole_identity_fails_at_composition(), test_the_identity_is_read_and_trimmed() (+6 more)

### Community 233 - "test_workspace_limits_docker.py"
Cohesion: 0.22
Nodes (13): assert_hardened(), Box, box(), _docker(), docker_ready(), inspect(), make(), sandbox() (+5 more)

### Community 234 - "test_execution_references.py"
Cohesion: 0.20
Nodes (18): check(), run(), test_a_deleted_module_still_loaded_by_name_is_blocked(), test_a_hidden_assertion_or_an_aliased_block_is_not_evidence(), test_a_launch_inside_a_test_that_cannot_pass_is_not_evidence(), test_a_literal_dynamic_reference_links_the_module(), test_a_load_whose_failure_is_expected_or_swallowed_is_not_evidence(), test_a_test_helper_that_runs_the_command_counts() (+10 more)

### Community 235 - "test_checkpointer.py"
Cohesion: 0.15
Nodes (9): _build(), RecordingSaver, test_a_checkpoint_with_an_implementation_plan_round_trips_without_a_warning(), test_the_built_saver_uses_the_allow_listed_serializer_everywhere(), test_the_checkpoint_ttl_follows_acca_checkpoint_ttl_days(), test_the_local_saver_uses_the_app_session_and_the_floci_endpoint_for_s3(), test_the_runner_builds_short_thread_ids(), test_without_an_override_s3_offload_has_no_endpoint() (+1 more)

### Community 236 - "DynamoDB data model, job model and checkpointer"
Cohesion: 0.10
Nodes (21): 10.1 DynamoDB (`docs/services/dynamodb.md` at 2.5.0), 10.2 SQS and S3 (used by the job model and artifact store), 10.3 Bedrock Runtime (`docs/services/bedrock-runtime.md` at 2.5.0), 10.4 Gaps to design and test around, 10. Floci 2.5.0 verification, 11. LLM modes, 12. Where data lives, 13. Cost (+13 more)

### Community 237 - "UsageTracker"
Cohesion: 0.12
Nodes (13): Bedrock (staging and production), Limitations, LLM API usage and cost tracking, Pricing, Provider and model, Reports, Runaway-cost guards (any model), Verified run: KAN-7, 2026-11-25 (+5 more)

### Community 238 - "Local end-to-end run: one real Jira issue, one command"
Cohesion: 0.10
Nodes (21): Approval signing key, Approvals, reports and failed jobs, Command reference, Dry run, then the real run, Duplicates, `.env` settings for a real run, Issue Summary, Jira issues, runs and results (+13 more)

### Community 239 - "doctor.py"
Cohesion: 0.20
Nodes (10): arch_label(), ca_status(), check_docker(), check_uv(), classify_error(), find_python(), find_tool(), main() (+2 more)

### Community 240 - "._serve"
Cohesion: 0.15
Nodes (7): _close(), close_response_head(), _Flow, forward_head(), is_upgrade(), log(), _pipe()

### Community 241 - "Page"
Cohesion: 0.22
Nodes (16): fetch(), comment_page_items(), collect_pages(), Page, _fetcher(), fetch(), test_collects_all_pages(), test_empty_first_page() (+8 more)

### Community 242 - "test_workflow.py"
Cohesion: 0.20
Nodes (13): python_profile(), approve(), status(), test_a_profile_without_the_python_toolchain_blocks_the_attempt(), test_a_rejected_plan_ends_the_workflow(), test_a_thread_index_failure_never_fails_the_phase(), test_a_validation_failure_is_repaired_once_with_feedback(), test_an_operator_rejection_at_the_final_gate_names_that_gate() (+5 more)

### Community 243 - "test_jira_attachments.py"
Cohesion: 0.17
Nodes (11): _att(), _raw(), _reader(), test_attachment_metadata_is_kept_and_urls_are_dropped(), test_download_errors_map_to_jira_errors(), test_download_refuses_a_non_numeric_id_before_any_request(), test_download_timeouts_are_retried_then_raised_as_retryable(), test_download_uses_the_id_path_redirect_false_and_auth() (+3 more)

### Community 244 - "test_private_policy.py"
Cohesion: 0.19
Nodes (17): judged(), parse_policy(), policy_for(), test_a_named_host_cannot_move_to_other_private_addresses_during_the_session(), test_a_private_address_the_issue_does_not_name_is_refused(), test_a_target_of_the_issue_may_resolve_to_any_private_form(), test_a_target_that_also_resolves_publicly_may_not_reach_private_addresses(), test_an_http_target_may_upgrade_to_https_but_not_the_reverse() (+9 more)

### Community 245 - "acceptance/report.py"
Cohesion: 0.19
Nodes (13): owner_authorization(), AcceptanceReport, _actual(), build_report(), _focus(), _gate(), _handoff(), _matrix() (+5 more)

### Community 246 - "Ctx"
Cohesion: 0.13
Nodes (6): FakePullRequests, RecordingReporter, Ctx, _failing_release(), _refused_start(), test_a_refusal_after_the_claim_releases_the_slot()

### Community 247 - "_approver"
Cohesion: 0.13
Nodes (8): 6.3 Approvals, _actor(), _approver(), ApproverIdentityError, caller_arn(), CallerIdentityError, test_floci_sts_get_caller_identity(), test_sts_uses_the_configured_endpoint_and_only_an_arn_is_a_caller()

### Community 248 - "check_execution_image.py"
Cohesion: 0.21
Nodes (9): build_argv(), ca_file(), _dotenv_value(), expected_protocol(), image_protocol(), inspect_image(), main(), resolve_image() (+1 more)

### Community 249 - "CredentialError"
Cohesion: 0.18
Nodes (8): Credential, CredentialError, CredentialStore, _parse(), _ports(), _text(), test_an_empty_store_resolves_nothing(), test_the_port_argument_defaults_to_443_and_the_host_is_still_checked()

### Community 250 - "test_webhook_ingress_policy.py"
Cohesion: 0.18
Nodes (12): _actions(), _policy(), _statement(), test_dynamodb_grants_exactly_the_intake_actions_on_the_table_only(), test_dynamodb_is_limited_to_the_intake_partitions(), test_logs_are_limited_to_the_function_log_group(), test_no_other_service_is_granted(), test_policy_has_only_the_dynamodb_and_logs_statements() (+4 more)

### Community 251 - "test_revision_dynamo.py"
Cohesion: 0.22
Nodes (11): items(), record(), repo(), slot(), test_a_released_reservation_reclaimed_by_its_revision_starts(), test_a_reservation_is_released_once_and_cannot_start_after(), test_a_reserved_slot_is_started_once_and_then_never_released(), test_a_slot_without_state_is_never_released() (+3 more)

### Community 252 - "test_node_dependency_preparer.py"
Cohesion: 0.28
Nodes (12): project_request(), FakeDocker, preparer(), test_a_bundle_root_below_a_symlinked_directory_still_verifies(), test_a_failed_npm_ci_reports_a_fixed_code_never_its_output(), test_a_link_that_leaves_the_tree_is_still_refused(), test_a_modified_lockfile_is_never_published(), test_a_tampered_cached_tree_is_rebuilt() (+4 more)

### Community 253 - "parse_task_options"
Cohesion: 0.25
Nodes (11): parse_task_options(), TaskOptionError, checkboxes(), issue_with(), test_a_value_that_is_not_an_option_list_is_refused(), test_an_unknown_label_is_a_typed_refusal(), test_free_text_in_the_description_is_never_an_option(), test_missing_null_or_empty_is_no_option_so_no_tests() (+3 more)

### Community 254 - "test_attachments_s3.py"
Cohesion: 0.18
Nodes (10): artifacts(), aws(), _blob_key(), _blobs(), bucket(), _issue(), Reader, test_a_missing_or_wrong_blob_is_fetched_again_once() (+2 more)

### Community 255 - "Any"
Cohesion: 0.18
Nodes (8): _event_parts(), _headers(), _method(), _Refused, _request_id(), _response(), _unavailable(), _valid_id()

### Community 256 - "test_bedrock_proxy.py"
Cohesion: 0.20
Nodes (9): _docker(), _image(), Proxy, proxy(), read_file(), settings(), test_a_stream_is_translated_into_bedrock_events(), test_the_proxy_url_is_loopback_so_nothing_leaves_the_machine() (+1 more)

### Community 259 - "ADR-010: Dynamic dependency provisioning by trusted infrastructure"
Cohesion: 0.12
Nodes (17): ADR-010: Dynamic dependency provisioning by trusted infrastructure, Alternatives, Amendment: manifest discovery (2026-12-04), Behaviour before this ADR (C2), Context, Decision, Hardening and verified behaviour (2026-11-26), Implemented form (+9 more)

### Community 260 - "with"
Cohesion: 0.15
Nodes (17): GITHUB_TOKEN, IMAGE_PIN_SOURCE, steps, env, id, if, name, run (+9 more)

### Community 261 - "with"
Cohesion: 0.15
Nodes (17): GITHUB_TOKEN, IMAGE_PIN_SOURCE, steps, env, id, if, name, run (+9 more)

### Community 262 - "with"
Cohesion: 0.15
Nodes (17): GITHUB_TOKEN, IMAGE_PIN_SOURCE, steps, env, id, if, name, run (+9 more)

### Community 263 - "floci"
Cohesion: 0.12
Nodes (16): name, name, FLOCI_SERVICES_DOCKER_NETWORK, FLOCI_SERVICES_UI_ENABLED, container_name, environment, networks, ports (+8 more)

### Community 264 - "acceptance/test_runner.py"
Cohesion: 0.13
Nodes (7): _junit(), _terraform(), test_a_timeout_is_exit_124(), test_apply_push_and_vendor_hosts_are_refused(), test_catalog_commands_are_allowed_and_do_not_apply(), test_child_processes_see_no_vendor_credentials(), test_terraform_gate_initialises_each_root_without_a_backend_before_validate()

### Community 265 - "JobRetryableError"
Cohesion: 0.13
Nodes (9): JobRetryableError, test_a_job_claimed_after_stop_is_given_back_with_its_attempt(), claim(), test_each_job_runs_inside_its_own_job_context(), handler(), test_every_log_line_of_a_job_carries_its_correlation_ids_and_no_secret(), test_only_the_shutdown_cancel_path_bounds_its_refund(), claim() (+1 more)

### Community 266 - "test_e2e_support.py"
Cohesion: 0.18
Nodes (7): e2e_ready(), skip_reason(), _docker(), ready(), test_a_live_sandbox_is_a_skip_with_a_reason(), test_everything_ready_means_no_skip(), test_missing_prerequisites_are_skips_with_a_reason()

### Community 267 - "test_settings_docs.py"
Cohesion: 0.22
Nodes (13): configuration_rows(), documented_names(), env_name(), example_blocks(), secret_names(), setting_names(), test_env_example_assigns_a_short_list_of_settings_once_each(), test_env_example_offers_the_optional_settings_commented_out() (+5 more)

### Community 268 - "test_provider_payloads.py"
Cohesion: 0.19
Nodes (8): _att(), _bedrock(), test_anthropic_payload_parity_for_every_image_format_and_a_pdf(), test_bedrock_converse_request_with_every_image_format_and_a_pdf_passes_validation(), test_bedrock_receives_raw_bytes_not_base64_text(), test_bedrock_text_only_request_is_unchanged(), test_the_converse_validator_rejects_an_invalid_document_block(), _validate()

### Community 269 - "Operations runbook: local commands and troubleshooting"
Cohesion: 0.12
Nodes (16): 1. Daily commands, 3. How to read a failed issue, 4. Issue attachments: skipped files and attachment failures, 5. Why the draft PR line can be empty in `run-issue`, 6. Workspace limits and the workspace reaper, 7. Agent loop: repair cycles, budgets and retries, 8. Review revisions (`/revise`, ADR-022), Commit identity (+8 more)

### Community 270 - "S2138: dynamic browser access (architecture)"
Cohesion: 0.12
Nodes (16): 10. Downloads and uploads, 11. Events, 12. Limitations (stated up front), 13. Official documentation checked (and what it changed), 16. Security close-out (read-only browsing and denied host addresses), 18. AWS deployment notes (browser), 1. Goal and non-goals, 20. Combined Python + browser boundary review (policy changes) (+8 more)

### Community 271 - "linux-sandbox-acceptance.yml"
Cohesion: 0.12
Nodes (15): runs-on, timeout-minutes, concurrency, cancel-in-progress, group, defaults, run, jobs (+7 more)

### Community 272 - "main"
Cohesion: 0.19
Nodes (7): run_acceptance(), main(), run(), _report(), test_a_blocked_report_exits_1(), test_acceptance_without_a_command_exits_2(), test_local_exits_0_only_for_technical_approval()

### Community 273 - "support/__init__.py"
Cohesion: 0.28
Nodes (8): entries(), recover(), root(), run_worker(), test_a_crash_after_publication_is_reused_after_verification(), test_a_crash_before_publication_leaves_nothing_usable(), test_a_crashed_partial_bundle_never_verifies_as_a_cache_entry(), test_two_worker_processes_prepare_the_same_set_concurrently()

### Community 274 - "test_webhook_items.py"
Cohesion: 0.25
Nodes (9): accepted(), FixedClock, issue_taken(), _no_sleep(), stubbed(), test_a_missing_guard_after_a_cancellation_is_a_persistence_error(), test_duplicate_issue_uses_the_guard_image_without_a_read(), test_duplicate_issue_without_an_old_image_reads_the_guard() (+1 more)

### Community 275 - "test_command_policy.py"
Cohesion: 0.26
Nodes (13): check(), test_allowed_commands(), test_bad_cwd(), test_cross_family_executables_are_rejected(), test_cwd_ok(), test_denied_commands(), test_empty_argv(), test_environment_is_allow_listed() (+5 more)

### Community 276 - "steps"
Cohesion: 0.13
Nodes (15): steps, IMAGE_PIN_SOURCE, REQUIRE_DOCKER, env, if, name, run, uses (+7 more)

### Community 277 - "esm/package.json"
Cohesion: 0.15
Nodes (11): yocto-queue, ms, q, dependencies, ms@2.1.3, yocto-queue@1.1.1, ms, name (+3 more)

### Community 278 - ".run_once"
Cohesion: 0.19
Nodes (7): test_a_dead_hook_gets_the_code_and_a_failing_one_is_listed_again(), test_a_failing_on_dead_hook_never_escapes(), test_a_job_that_ends_dead_runs_its_kind_on_dead_hook_once(), on_dead(), refused(), test_a_refusal_the_store_did_not_record_as_dead_runs_no_hook(), test_the_dispatcher_runs_the_hook_of_a_job_another_path_recorded_dead()

### Community 279 - "branch.py"
Cohesion: 0.22
Nodes (8): branch_name(), checked_branch_format(), _fill(), is_delivery_branch(), _valid_ref(), valid_default_branch(), test_a_key_too_long_for_the_limit_is_refused(), test_jira_text_that_is_not_an_issue_key_is_never_put_into_a_name()

### Community 280 - "test_cli_dynamo.py"
Cohesion: 0.25
Nodes (9): acli(), cli(), cli_env(), _env(), _job(), test_changes_approve_is_hash_bound_and_sends_the_resume_job(), test_costs_by_attempt_and_issue_from_the_dynamodb_ledger(), test_reports_and_the_dlq_are_observable_from_the_cli() (+1 more)

### Community 281 - "Multi-repository issues"
Cohesion: 0.14
Nodes (14): Choosing repositories: Summary keywords, Cross-repository contracts, Declaration format, Description annotations (optional), Failure codes, Failures, retries and idempotency, Jira reporting (parent issue), Lifecycle (+6 more)

### Community 282 - "test_a_multi_repository_story_in_manual_mode_completes_its_parent_once"
Cohesion: 0.21
Nodes (8): cli(), test_a_multi_repository_story_in_manual_mode_completes_its_parent_once(), at_final(), b_ended(), both_at_plan(), parent_reported(), status_of(), tree()

### Community 283 - "Advanced: the default is fine"
Cohesion: 0.15
Nodes (13): Advanced: the default is fine, Agent loop semantics, Budgets and limits, Common (all processes), GitHub, Jira REST, Lambda webhook intake, Model provider and Deep Agent (+5 more)

### Community 284 - "Getting started: setup and run"
Cohesion: 0.15
Nodes (13): 1. Prerequisites, 2. Install and configure, 3. Local AWS (Floci), images and the webhook Lambda, 4. Jira webhook, 5. Choose repositories (no registration), 6. Run the worker, 7. Create an issue, 8. Operate (+5 more)

### Community 285 - "Code graph (Graphify)"
Cohesion: 0.15
Nodes (12): Changing the Graphify version, CI validation (opt-in), Code graph (Graphify), Commands, Limits, Merge conflicts, Normal use, Required check (administrators) (+4 more)

### Community 287 - "safe_prose"
Cohesion: 0.26
Nodes (9): safe_prose(), test_a_dot_inside_a_name_is_not_a_sentence_end(), test_a_long_text_ends_after_its_last_whole_sentence(), test_a_secret_beyond_the_cut_still_withholds_the_whole_text(), test_a_text_that_fits_is_unchanged_apart_from_its_whitespace(), test_one_unbroken_token_is_cut_where_it_must_be(), test_other_sentence_ends_count(), test_the_limit_is_never_exceeded() (+1 more)

### Community 288 - "BeatScriptQueue"
Cohesion: 0.17
Nodes (6): BeatScriptQueue, test_a_hung_heartbeat_times_out_before_the_lease_runs_out_and_records_nothing(), slow(), test_heartbeat_failures_never_escape_into_the_completion_path(), test_inner_timeouts_that_persist_give_up_before_the_lease_expires(), test_persistent_heartbeat_failure_gives_up_before_the_lease_expires()

### Community 289 - "local/main.tf"
Cohesion: 0.27
Nodes (9): aws_dynamodb_table.local, aws_s3_bucket.artifacts, aws_sqs_queue.jobs, aws_sqs_queue.jobs_dlq, Terraform module: infra/terraform/local, local.dynamodb_tables, local.prefix, provider.aws (+1 more)

### Community 290 - "ts/package.json"
Cohesion: 0.20
Nodes (11): @types/node, typescript, devDependencies, @types/node@22.9.0, typescript@5.6.3, name, private, scripts (+3 more)

### Community 291 - "host_name_addresses"
Cohesion: 0.18
Nodes (5): host_name_addresses(), HostLookupError, test_a_host_name_that_does_not_exist_is_skipped(), test_an_unanswered_host_name_lookup_is_a_failure_not_an_empty_answer(), lookup()

### Community 292 - "tests/conftest.py"
Cohesion: 0.24
Nodes (6): _isolated_cwd(), _no_real_github_or_jira(), guarded(), guarded_async(), _refuse_vendors(), settings()

### Community 294 - "test_table_schema.py"
Cohesion: 0.24
Nodes (7): _index_keys(), projections(), schema(), test_both_tables_are_on_demand_standard_class(), test_no_index_projects_all_attributes(), test_terraform_and_bootstrap_enable_the_same_ttl_attributes(), test_terraform_decodes_the_same_schema_files()

### Community 295 - "Architecture decisions (owner-approved 2026-11-25)"
Cohesion: 0.18
Nodes (11): Architecture decisions (owner-approved 2026-11-25), Execution sandbox acceptance (2026-12-09), Local AWS emulator (2026-11-27), Persistence on DynamoDB, SQS and S3 (2026-11-27), Platform test result capture (2026-12-05), Review feedback (2026-12-04), SDK finding recorded during implementation, Simplified repository resolution (2026-12-02) (+3 more)

### Community 296 - "Docker debugging"
Cohesion: 0.18
Nodes (10): AWS CLI against Floci (read-only checks), Compose: status and logs, ctop (live resource use), dive (image layers), Docker debugging, Floci web console, lazydocker (terminal UI), Sandboxes and other worker containers: safe filters (+2 more)

### Community 297 - "JobClaim"
Cohesion: 0.22
Nodes (3): claimed(), JobClaim, one()

### Community 298 - "AI Code Change Agent"
Cohesion: 0.18
Nodes (11): AI Code Change Agent, Documentation, End-to-end flow, Features, Not built yet, Opt-in and opt-out, Pending testing, Quick start (+3 more)

### Community 300 - "test_attachment_context.py"
Cohesion: 0.31
Nodes (5): _attachment(), _blocks(), _model(), test_a_pdf_reaches_the_model_unsummarised_on_every_turn(), test_images_and_a_pdf_together_reach_every_turn()

### Community 301 - "Browser"
Cohesion: 0.18
Nodes (3): Browser, test_a_closed_guard_session_marks_the_runner_crashed(), test_the_guard_is_enabled_for_every_request_before_any_page_opens()

### Community 302 - "HangingBeatQueue"
Cohesion: 0.20
Nodes (6): HangingBeatQueue, test_a_handler_that_finishes_after_a_heartbeat_timeout_is_not_completed(), test_a_hung_heartbeat_does_not_delay_a_job_that_finishes_in_time(), quick(), stubborn(), test_worker_shutdown_with_a_hung_heartbeat_stops_cleanly()

### Community 304 - "Node.js execution (JavaScript and TypeScript, npm only)"
Cohesion: 0.20
Nodes (10): Acceptance, Command selection (deterministic, nothing invented), Deferred and known limits, Dependencies: `npm ci --ignore-scripts`, never in the sandbox, Image (Node 24), Node.js execution (JavaScript and TypeScript, npm only), Scope, Security (+2 more)

### Community 305 - "GitHub setup (personal access token)"
Cohesion: 0.20
Nodes (10): Classic tokens, Create the token, Diagnosing GitHub permission errors, GitHub setup (personal access token), Give it to the worker, How the platform uses the token, Limitations, Live authorisation (how a repository becomes allowed) (+2 more)

### Community 306 - "images"
Cohesion: 0.20
Nodes (9): defaultDockerImage, images, architecture, creationDate, description, dockerImage, guestRuntime, imageId (+1 more)

### Community 307 - "cjs/package.json"
Cohesion: 0.22
Nodes (9): dependencies, ms@2.1.3, ms, main, name, private, scripts, lint (+1 more)

### Community 309 - "test_node_command_policy.py"
Cohesion: 0.36
Nodes (7): check(), test_a_script_command_cannot_use_the_network(), test_everything_else_is_refused(), test_the_allowed_node_commands(), test_the_kind_must_match_the_rule(), test_the_node_toolchain_does_not_allow_python_commands(), test_the_python_toolchain_does_not_allow_node_commands()

### Community 310 - "Architecture"
Cohesion: 0.22
Nodes (9): Architecture, Attempt states, Components, Components, Flow, Issue attachments, Multi-repository issues and research, State and persistence (+1 more)

### Community 311 - "Automated Jira-to-draft-PR pipeline"
Cohesion: 0.22
Nodes (9): Automated Jira-to-draft-PR pipeline, Automatic policy gates, Configuration (production-like), Flow, Jira reporting, LLM cost, Onboarding a repository (no registration, no redeploy), Several repositories in one issue (+1 more)

### Community 312 - "Jira webhook setup"
Cohesion: 0.22
Nodes (9): Jira webhook setup, Local POC demo on Floci, Reporting (optional), Repository declaration in the Summary, Request contract, Responses and duplicate behaviour, Review revisions (`/revise`), Task option: Add tests (optional) (+1 more)

### Community 313 - "scripts/package.json"
Cohesion: 0.28
Nodes (8): bufferutil, esbuild, dependencies, bufferutil@4.0.8, esbuild@0.24.0, name, private, version

### Community 314 - "docker/__init__.py"
Cohesion: 0.28
Nodes (3): test_ordinary_paths_are_not_state_changing(), test_state_changing_paths_are_recognised_after_percent_decoding(), test_the_small_png_chunks_have_fixed_sizes_so_nothing_hides_in_them()

### Community 315 - "compilerOptions"
Cohesion: 0.22
Nodes (8): compilerOptions, module, noEmit, skipLibCheck, strict, target, types, include

### Community 316 - "test_a_validation_command_over_the_entry_cap_fails_without_a_repair"
Cohesion: 0.25
Nodes (6): small(), test_a_breach_during_implementation_cancels_the_agent_and_fails_the_attempt(), test_a_breach_reported_as_the_plan_finishes_never_yields_a_plan(), plan_then_breach(), test_a_validation_command_over_the_entry_cap_fails_without_a_repair(), flood()

### Community 317 - "test_usage_items.py"
Cohesion: 0.36
Nodes (5): _key(), _no_sleep(), stubbed(), test_keys_still_unprocessed_after_the_retries_fail(), test_unprocessed_keys_are_sent_again()

### Community 318 - "Deploy ACCA"
Cohesion: 0.25
Nodes (8): 1. Test the whole stack locally on Floci, 2. What you need for AWS, 3. Apply, 4. Set the secrets, 5. Check, 6. Update and destroy, A real run on the local instance (optional; calls Jira, GitHub and a paid model), Deploy ACCA

### Community 319 - "How the project works (end to end)"
Cohesion: 0.25
Nodes (8): Components, How the project works (end to end), Local run from a fresh clone, Multi-repository issue, Optional: investigate a website the issue names, Safety in one place, Single-repository issue, Where to go next

### Community 320 - "Python execution and documentation research"
Cohesion: 0.25
Nodes (8): Allowed commands, Dependency preparation (ADR-010), Documentation research (harness side), Execution image, Pytest plugins and validation outcomes, Python execution and documentation research, Sandbox, TODO: other languages

### Community 321 - "execution/browser/__init__.py"
Cohesion: 0.32
Nodes (3): make(), test_a_hostile_value_stays_one_argument(), test_deny_additions_become_flag_value_pairs()

### Community 324 - "sitecustomize.py"
Cohesion: 0.33
Nodes (3): _exact(), wrapper(), _has_exact_case()

### Community 327 - "floci"
Cohesion: 0.33
Nodes (5): FLOCI_SERVICES_EC2_IMAGE_CATALOG_PATH, environment, volumes, services, floci

### Community 332 - "_crash_naming_the_attempt"
Cohesion: 0.33
Nodes (4): start(), _crash_naming_the_attempt(), crash(), test_adopting_an_attempt_the_record_names_never_moves_it_back()

### Community 333 - "test_check_image_present_reads_the_result_protocol_label"
Cohesion: 0.40
Nodes (3): test_check_image_present_never_pulls(), fake_run(), test_check_image_present_reads_the_result_protocol_label()

### Community 334 - "ADR-012: LLM usage and cost ledger"
Cohesion: 0.40
Nodes (4): ADR-012: LLM usage and cost ledger, Consequences, Context, Decision

### Community 335 - "ADR-014: Floci as the local AWS emulator"
Cohesion: 0.40
Nodes (5): ADR-014: Floci as the local AWS emulator, Consequences, Context, Decision, Rejected alternatives

### Community 336 - "ADR-017: Jira Story attachments as multimodal agent input"
Cohesion: 0.40
Nodes (5): ADR-017: Jira Story attachments as multimodal agent input, Alternatives rejected, Consequences, Context, Decision

### Community 337 - "ADR-021: Owner-scoped credentials and Jira-field-authoritative repository selection"
Cohesion: 0.40
Nodes (5): ADR-021: Owner-scoped credentials and Jira-field-authoritative repository selection, Consequences, Context, Decision, GitHub App (future, out of scope)

### Community 338 - "ADR-023: The Jira Summary's keywords select repositories through a mapping table"
Cohesion: 0.40
Nodes (5): ADR-023: The Jira Summary's keywords select repositories through a mapping table, Consequences, Context, Decision, Relation to ADR-020

### Community 339 - "ADR-024: Platform-owned test result capture"
Cohesion: 0.40
Nodes (4): ADR-024: Platform-owned test result capture, Consequences, Context, Threat model and what stays open

### Community 340 - "retry_delay_seconds"
Cohesion: 0.40
Nodes (3): backoff_seconds(), retry_delay_seconds(), test_backoff_is_exponential_and_capped()

### Community 341 - "test_a_failed_refresh_never_shrinks_the_known_host_addresses"
Cohesion: 0.40
Nodes (3): test_a_failed_refresh_never_shrinks_the_known_host_addresses(), test_host_addresses_are_looked_up_once_per_refresh_and_kept(), fake()

### Community 343 - "reference_sources.yaml"
Cohesion: 0.50
Nodes (3): allowed_hosts, secondary_hosts, version

### Community 344 - "Architecture documentation"
Cohesion: 0.50
Nodes (4): Architecture documentation, Diagrams, Last verified, Regenerating the diagrams

### Community 345 - "ADR-013-multi-repository-fan-out.md"
Cohesion: 0.50
Nodes (3): ADR-013: Multi-repository Stories by parent/child fan-out, Decision, Rejected alternatives

### Community 346 - "ADR-018: Host-bound browser credentials, a single login POST, screenshots the model can see, browser evidence"
Cohesion: 0.50
Nodes (4): ADR-018: Host-bound browser credentials, a single login POST, screenshots the model can see, browser evidence, Consequences, Context, Decision

### Community 347 - "ADR-019: Live PAT repository resolution"
Cohesion: 0.50
Nodes (4): ADR-019: Live PAT repository resolution, Consequences, Context, Decision

### Community 348 - "ADR-020: Repository registry removed"
Cohesion: 0.50
Nodes (3): ADR-020: Repository registry removed, Consequences, Context

### Community 349 - "ADR-022: Same-PR review revisions triggered by a Jira comment"
Cohesion: 0.50
Nodes (4): ADR-022: Same-PR review revisions triggered by a Jira comment, Consequences, Context, Decision

## Knowledge Gaps
- **8 isolated node(s):** `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_DEFAULT_REGION`, `AWS_REGION`, `AWS_CONFIG_FILE` (+3 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 4216 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **88 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DockerWorkspaceRuntime` connect `DockerWorkspaceRuntime` to `workspaces/models.py`, `SandboxLimits`, `source_coverage.py`, `test_workspace_limits.py`, `typing`, `FileChange`, `CheckRecord`, `CheckStatus`, `CodingAgent`, `pathlib`, `2.2 Worker (`worker_app`, `composition.py:517-664`)`, `BaselineError`, `DependencyFailureCode`, `test_workspace_reaper.py`, `worker_app`, `AttemptStatus`, `test_workspace_reaper_dynamo.py`, `created`, `test_linux_sandbox_acceptance.py`, `test_node_checks_docker.py`, `test_workspace_limits_docker.py`, `test_portable_paths.py`, `ListBaseline`?**
  _High betweenness centrality (0.021) - this node is a cross-community bridge._
- **Are the 196 inferred relationships involving `Settings` (e.g. with `2.3 Configuration loading` and `Configuration (environment contract)`) actually correct?**
  _`Settings` has 196 INFERRED edges - model-reasoned connections that need verification._
- **What connects `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_DEFAULT_REGION` to the rest of the system?**
  _8 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `workspaces/models.py` be split into smaller, more focused modules?**
  _Cohesion score 0.018692092221503986 - nodes in this community are weakly interconnected._
- **Why does `Settings` connect `Settings` to `test_bedrock_proxy.py`, `CodeChangeAttempt`, `test_jira_webhook_simulator.py`, `test_run_issue.py`, `typing`, `test_settings_docs.py`, `deploy_webhook_lambda_floci.py`, `S3ArtifactStore`, `test_webhook_items.py`, `test_reference_hosts.py`, `2.2 Worker (`worker_app`, `composition.py:517-664`)`, `test_lambda_handler.py`, `PriceTable`, `receive.py`, `test_agent_tools.py`, `preflight.py`, `publish_rig`, `test_token.py`, `test_release_enforcement.py`, `tests/conftest.py`, `test_resolver_tls.py`, `test_image_identity.py`, `test_execution_image.py`, `test_settings.py`, `GitHub setup (personal access token)`, `worker_app`, `test_checkpointer_dynamo.py`, `config.py`, `test_verify_cli.py`, `test_operations.py`, `test_node_adapter_wiring.py`, `test_browser_e2e_offline.py`, `CliStores`, `dynamo.py`, `test_coding_agent.py`, `test_usage_items.py`, `run_issue.py`, `build_search_tool`, `Rejection`, `world.py`, `test_errors.py`, `test_pipeline_floci.py`, `GateStatus`, `test_agent_integration.py`, `test_llm_provider.py`, `DependencyPolicyError`, `test_node_image.py`, `test_aws_terraform.py`, `test_safety.py`, `collector.py`, `AwsClients`, `operations.py`, `test_pipeline.py`, `test_execution_adapters.py`, `ConfigurationError`, `build_delivery_publishers`, `argparse`, `AI Code Change Agent: Low-Level Design`, `test_browser_release.py`, `pipeline.py`, `test_checkpointer.py`, `test_portable_paths.py`, `test_private_policy.py`, `_approver`, `ListBaseline`, `DestinationPolicy`, `test_webhook_ingress_policy.py`, `test_attachments_s3.py`, `cli/mappings.py`?**
  _High betweenness centrality (0.019) - this node is a cross-community bridge._
- **Are the 16 inferred relationships involving `Table` (e.g. with `DynamoChangeUnitOfWork` and `DynamoJiraReportStore`) actually correct?**
  _`Table` has 16 INFERRED edges - model-reasoned connections that need verification._
- **Should `CodeChangeAttempt` be split into smaller, more focused modules?**
  _Cohesion score 0.029806100101490304 - nodes in this community are weakly interconnected._