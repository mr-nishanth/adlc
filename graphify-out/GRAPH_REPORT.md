# Graph Report - ai-code-change-agent

## Corpus Check
- 783 files · ~723,628 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 25 file(s) not represented in the graph (top: (none) 14, .tftpl 3, .example 2)

## Summary
- 16127 nodes · 54757 edges · 444 communities (339 shown, 105 thin omitted)
- Extraction: 84% EXTRACTED · 16% INFERRED · 0% AMBIGUOUS · INFERRED: 8900 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- workspaces/models.py
- typing
- DependencyPolicyError
- CodeChangeAttempt
- test_multirepo.py
- CheckKind
- change_store.py
- CodeChangeService
- orchestration/intake.py
- MemoryChanges
- test_lambda_handler.py
- ArtifactScope
- Table
- docker/dependencies.py
- test_workspace_limits.py
- test_coding_agent.py
- FileChange
- attachments.py
- subprocess
- json
- CheckStatus
- Decision
- receive.py
- test_login_adapter.py
- RepositorySelectionError
- Outcome
- pytest
- ProcessResult
- DockerWorkspaceRuntime
- DynamoUnitOfWork
- httpx
- BaselineError
- test_slice5_security_fixes.py
- Coordinator
- test_change_store_dynamo.py
- ListBaseline
- test_session.py
- Rig
- test_linux_sandbox_acceptance_script.py
- deploy_webhook_lambda_floci.py
- DynamoSqsJobQueue
- publisher.py
- DependencyFailureCode
- make_rig
- test_outcome_classification.py
- worker_app
- ArtifactKind
- time
- test_engine_evidence.py
- run
- config.py
- browser/test_evidence.py
- PlaywrightDriver
- Settings
- AttemptStatus
- .build
- DockerSandbox
- ValidationReport
- test_browser_e2e_offline.py
- test_dependency_inventory.py
- test_baseline_reader.py
- test_operations.py
- test_source_coverage.py
- Any
- test_workspace_reaper.py
- keys.py
- test_token_estimate.py
- MetadataVerifier
- DestinationPolicy
- test_dead_jobs.py
- StoryContext
- _Scanner
- test_browser_e2e_local.py
- test_credentials.py
- ManifestError
- BrowserSession
- ReviseHandler
- workspaces/errors.py
- Worker
- ArtifactMeta
- require_execution_image
- validation/test_evidence.py
- test_run_issue.py
- StepResult
- DynamoMultiRepoStore
- SubprocessRunner
- ApprovalGate
- publish_rig
- test_execution_image.py
- GitHubTokenAuth
- test_node_profile.py
- RepositoryAccessError
- uuid
- test_java_image.py
- targets.py
- test_lambda_package.py
- test_revision_slots.py
- test_proxy_ready_gate.py
- delivered
- test_execution_adapters.py
- ImplementationPlan
- test_pytest_env.py
- test_maven_dependency_preparer.py
- test_node_image.py
- ConfigurationError
- LlmCallRecord
- test_jira_webhook_simulator.py
- test_llm_provider.py
- test_reference_hosts.py
- test_collector_hardening.py
- test_branch_format.py
- test_result_capture_fix_wave2.py
- test_dependency_selection.py
- env_contract.py
- test_queue_stubbed.py
- LocalFilesystemArtifactStore
- browser_proxy.py
- test_browser_release.py
- pipeline.py
- Job
- ReferenceRefusedError
- test_pipeline_floci.py
- FakeGitHub
- test_workflow_browser.py
- make_client
- aws_lambda_function.webhook
- test_result_capture.py
- test_intake_resolution.py
- test_reference_search.py
- jira/errors.py
- with
- with
- with
- with
- source_coverage.py
- recorded_prs
- test_review_fixes.py
- org.junit.jupiter.api.Test
- JobRetryableError
- build_browser_tools
- test_slice4_config.py
- test_portable_paths.py
- run_launcher
- FakeDriver
- test_cli_dynamo.py
- test_proxy.py
- jira/models.py
- test_usage_dynamo.py
- test_costs.py
- ChangeStore
- PriceTable
- dynamo.py
- test_node_image_release_workflow.py
- test_makefile.py
- DurableJiraReporter
- aws_local_test.py
- test_node_dependency_bundle_docker.py
- execution_adapters
- test_java_image_docker.py
- Architecture decisions (owner-approved 2026-11-25)
- AttachmentCollector
- test_execution_release_candidate.py
- test_resolver_tls.py
- test_java_checks_docker.py
- json_response
- ResolverEgress
- test_delivery_without_tests.py
- test_java_dependency_bundle_docker.py
- frame
- aws/outputs.tf
- test_delivery_evidence.py
- test_blocked_validation.py
- test_model_fallback.py
- test_graphify_hook.py
- acca_pytest_launcher.py
- UsageTracker
- browser/runner.py
- test_checkpointer_dynamo.py
- CommentJira
- test_errors.py
- FakeContext
- execution_references.py
- DynamoRevisionStore
- StoryAttachment
- test_env_scripts.py
- graphify-validation.yml
- test_local_status.py
- test_agent_integration.py
- test_change_retry.py
- JiraIssue
- CliStores
- to_rich_text
- linux-sandbox-acceptance.yml
- map_issue
- test_resolver_tls_docker.py
- test_delivery_eligibility.py
- environment
- test_publisher_revision.py
- floci_settings
- test_webhook_signature.py
- HttpReferenceFetcher
- GateStatus
- test_report_attachment_section.py
- Duplex
- test_the_whole_pipeline_survives_a_crash_a_lost_message_and_a_large_checkpoint
- test_repair_cycles.py
- test_command_policy.py
- base64
- test_pipeline.py
- test_closeout_regressions.py
- test_java_coverage.py
- test_jira_architecture.py
- rig
- test_launcher_v2.py
- test_safety.py
- lambda_handler
- DynamoDB data model, job model and checkpointer
- aws/variables.tf
- .run_once
- JiraOutcomeReporter
- test_browser_login_redirect_docker.py
- test_stored_target.py
- test_teardown_shield.py
- _env.sh
- launcher_module
- test_story_and_reporting.py
- test_node_checks_docker.py
- MemoryQueue
- test_tool_trace.py
- MemoryReportStore
- AI Code Change Agent: Low-Level Design
- Multi-repository issues
- test_boundaries.py
- ProcessRunner
- test_verify_cli.py
- acceptance/report.py
- test_architecture.py
- test_java_image_release_workflow.py
- test_execution_references.py
- Local end-to-end run: one real Jira issue, one command
- doctor.py
- test_node_dependency_toolchain.py
- test_workspace_reaper_dynamo.py
- test_jira_attachments.py
- test_login_runner.py
- local_status.py
- score.py
- test_node_lock.py
- test_workspace_limits_docker.py
- test_private_policy.py
- test_browser_image_release_workflow.py
- build_cost_reporter
- worker.tf
- test_maven_dependency_toolchain.py
- test_score.py
- test_checkpointer.py
- parse_task_options
- ._serve
- Page
- is_test_path
- ADR-010: Dynamic dependency provisioning by trusted infrastructure
- floci
- execution/browser/__init__.py
- safe_prose
- Ctx
- logged_in_driver
- test_settings_docs.py
- Operations runbook: local commands and troubleshooting
- build_reference_tool
- CredentialError
- test_an_agent_created_link_or_special_file_fails_the_attempt_closed
- Architecture
- S2138: dynamic browser access (architecture)
- support/models.py
- esm/package.json
- Result
- ReportState
- ._generate
- Getting started: setup and run
- .from_file
- dependency_args
- AI Code Change Agent: High-Level Design
- Advanced: the default is fine
- Code graph (Graphify)
- run_local
- RevisionStatus
- Upstream
- test_a_failing_on_dead_hook_never_escapes
- local/main.tf
- ts/package.json
- main
- tests/conftest.py
- Tally
- test_e2e_support.py
- Clock
- test_issue_targets.py
- AI Code Change Agent
- Browser
- Automated Jira-to-draft-PR pipeline
- Docker debugging
- GitHub setup (personal access token)
- images
- DeliveryPublishers
- cjs/package.json
- TraceRecorder
- MemoryRevisionStore
- test_java_command_policy.py
- test_plan_test_paths.py
- Dynamic dependency provisioning
- Java execution (Maven only, JDK 21)
- Node.js execution (JavaScript and TypeScript, npm only)
- Python execution and documentation research
- Jira webhook setup
- scripts/package.json
- MultiHub
- compilerOptions
- _snap
- Deploy ACCA
- How the project works (end to end)
- AttemptGetter
- build_attachment_collector
- JavaContainerToolchain
- NodeContainerToolchain
- _Port
- _run
- sitecustomize.py
- ._storable_detail
- Handler
- test_both_phases_receive_the_validated_attachments_downloaded_once
- test_shutdown_cancels_a_long_job_after_the_grace_and_gives_its_lease_back
- AWS deployment readiness
- floci
- .handle
- test_a_job_claimed_after_stop_is_given_back_with_its_attempt
- 11. State machines
- ADR-012: LLM usage and cost ledger
- ADR-014: Floci as the local AWS emulator
- ADR-016: Native Lambda webhook ingress behind an API Gateway HTTP API
- ADR-017: Jira Story attachments as multimodal agent input
- ADR-021: Owner-scoped credentials and Jira-field-authoritative repository selection
- ADR-023: The Jira Summary's keywords select repositories through a mapping table
- ADR-024: Platform-owned test result capture
- retry_delay_seconds
- test_a_handler_that_swallows_the_shutdown_cancel_is_never_completed
- test_an_attempt_started_by_the_other_run_meanwhile_is_adopted
- reference_sources.yaml
- Architecture documentation
- ADR-013-multi-repository-fan-out.md
- ADR-018: Host-bound browser credentials, a single login POST, screenshots the model can see, browser evidence
- ADR-019: Live PAT repository resolution
- ADR-022: Same-PR review revisions triggered by a Jira comment
- Tracker
- test_an_overtaken_last_attempt_resumes_the_recorded_attempt
- ADR-020: Repository registry removed
- provider_override.tf
- aws/.terraform.lock.hcl
- acca-prepare.sh
- webhook-ingress/.terraform.lock.hcl
- _LeaseLost
- bound_log_context
- _feed
- Calculator
- AccaProbeTest.java
- local/.terraform.lock.hcl
- load-secret.sh
- acca.fixture:module-a
- install-uv-macos.sh
- RetryingService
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
7. `Decision` - 167 edges
8. `ChangeOp` - 164 edges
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
- `8. Security architecture` --references--> `search_docs()`  [INFERRED]
  docs/architecture/HLD.md → src/ai_code_change_agent/agents/coding/tools.py

## Import Cycles
- None detected.

## Communities (444 total, 105 thin omitted)

### Community 0 - "workspaces/models.py"
Cohesion: 0.01
Nodes (168): 7.1 Image, 7.2 Agent sandbox (one per phase), 7.4.2 Outcomes and aggregation, 7.4.5 Platform test result capture, 7.6 Cleanup, 7.8 Execution adapters, 7. Docker execution, Decision (+160 more)

### Community 1 - "typing"
Cohesion: 0.02
Nodes (35): Execution adapters (2026-12-09), StoryBrowserTarget, model_supports_attachments(), _utc_now(), BrowserProvider, DependencyPreparer, DependencyToolchain, WorkflowError (+27 more)

### Community 2 - "DependencyPolicyError"
Cohesion: 0.03
Nodes (97): canonical_json(), inventory_summary(), PythonDependencyToolchain, compact_inventory(), DirEntry, failed_inventory(), InventoryNotice, InventoryReader (+89 more)

### Community 3 - "CodeChangeAttempt"
Cohesion: 0.03
Nodes (47): 6.2 Steps (`orchestration/steps.py`), monitor(), MultiRepoBrief, StoryAttachmentNote, load_verified(), sha256_hex(), store_model(), StoredArtifact (+39 more)

### Community 4 - "test_multirepo.py"
Cohesion: 0.04
Nodes (105): 11.5 Multi-repository parent and child, ChildStatus, ParentStatus, ReportState, CommentResult, test_children_resumed_after_their_gates_finish_the_parent_once(), declare(), artifact_service() (+97 more)

### Community 5 - "CheckKind"
Cohesion: 0.03
Nodes (88): 7.4.1 Pytest plugins, 7.4.3 Repair eligibility and routing, 7.4.4 Jira wording, 7.4.6 Source coverage, 7.4 Validation, 2. Failure: `validation_failed` with `plan_scope: outside the approved plan: <test file>`, blocked_notice(), validation_detail() (+80 more)

### Community 6 - "change_store.py"
Cohesion: 0.03
Nodes (65): _approval(), _attempt(), _encode_target(), _opt_int(), _opt_str(), _opt_uuid(), _plain(), _request() (+57 more)

### Community 7 - "CodeChangeService"
Cohesion: 0.04
Nodes (52): ChangeUnitOfWork, CodeChangeService, retry_concurrent(), actor_allowed(), _approval_payload(), ApprovalAuthority, format_timestamp(), _mac() (+44 more)

### Community 8 - "orchestration/intake.py"
Cohesion: 0.03
Nodes (53): 3.4 Repository resolution (live, PAT-authorised; no model), Decision, check_repositories(), repository_mappings(), resolve_declared(), RepositoryAccess, JiraAttachmentReader, JiraIssueReader (+45 more)

### Community 9 - "MemoryChanges"
Cohesion: 0.04
Nodes (64): JobFailedError, RepositoryMappingReader, resolve_summary(), IntakeHandler, MemoryChanges, annotations(), live_resolver(), mappings_of() (+56 more)

### Community 10 - "test_lambda_handler.py"
Cohesion: 0.06
Nodes (96): RejectionCode, reset(), WebhookHandler, _count(), _items(), test_a_signed_webhook_is_one_dynamodb_transaction(), http_api_event(), post() (+88 more)

### Community 11 - "ArtifactScope"
Cohesion: 0.04
Nodes (50): ArtifactError, ArtifactIntegrityError, ArtifactNotFoundError, ArtifactRedactionError, ArtifactStorageError, ArtifactTooLargeError, ArtifactScope, decode_meta() (+42 more)

### Community 12 - "Table"
Cohesion: 0.04
Nodes (77): Clock, SystemClock, Table, _empty_bucket(), resources(), calls(), count_calls(), item() (+69 more)

### Community 13 - "docker/dependencies.py"
Cohesion: 0.04
Nodes (22): project_digest(), DependencyBundle, LockedPackage, MavenProjectFiles, NodeProjectFiles, DockerDependencyPreparer, _freeze(), _remove() (+14 more)

### Community 14 - "test_workspace_limits.py"
Cohesion: 0.03
Nodes (52): evaluate(), _in_monitor_thread(), body(), settle(), _key(), LimitBreach, measure(), _SpaceArbiter (+44 more)

### Community 15 - "test_coding_agent.py"
Cohesion: 0.06
Nodes (67): main(), AgentRunError, CodingAgent, AgentPhase, CodingAgentConfig, transient_cause(), test_the_deep_agent_plans_and_implements_inside_the_real_sandbox(), png() (+59 more)

### Community 16 - "FileChange"
Cohesion: 0.05
Nodes (85): Platform test result capture (ADR-024), ChangeOp, FileChange, _changed(), _docker(), _left(), new_test_file(), outcome() (+77 more)

### Community 17 - "attachments.py"
Cohesion: 0.04
Nodes (79): media_tokens(), Budget, Candidate, check_content(), check_metadata(), context_budget_reason(), _dictionary_top_level(), document_name() (+71 more)

### Community 18 - "subprocess"
Cohesion: 0.03
Nodes (64): docker_ready(), validate_requests(), _docker(), docker_ready(), pytest_collection_modifyitems(), runtime_image(), entries(), recover() (+56 more)

### Community 19 - "json"
Cohesion: 0.03
Nodes (60): _as_list(), _requirements(), _parse(), docker_client_env(), image_label(), response_message(), approval_delete_statements(), delete_item_permitted() (+52 more)

### Community 20 - "CheckStatus"
Cohesion: 0.08
Nodes (82): CheckStatus, FakeRunner, _answer(), test_a_base_run_without_a_verdict_is_blocked_never_passed_or_failed(), test_a_base_tree_that_cannot_be_restored_is_blocked(), broken(), test_a_green_script_never_runs_on_the_base(), test_a_reset_that_leaves_the_tree_different_from_the_base_is_blocked_not_run() (+74 more)

### Community 21 - "Decision"
Cohesion: 0.07
Nodes (82): Dependencies: `npm ci --ignore-scripts`, never in the sandbox, Decision, class_source_path(), ClassCounts, _count(), _invalid(), limit_exceeded(), _read_suite() (+74 more)

### Community 22 - "receive.py"
Cohesion: 0.05
Nodes (67): 3.1 Webhook verification (Lambda), signature(), adf_text(), _Comment, comment_content_sha256(), comment_event(), _CommentAuthor, CommentEvent (+59 more)

### Community 23 - "test_login_adapter.py"
Cohesion: 0.05
Nodes (69): 17. Slice 4: credentials, screenshots the model can see, browser evidence (implemented), Credential, CredentialStore, BrowserEvidenceContext, BrowserEvidenceSink, BrowserToolError, LoginAttempts, _origin() (+61 more)

### Community 24 - "RepositorySelectionError"
Cohesion: 0.04
Nodes (47): add_acceptance_parser(), add_github_parser(), build_parser(), add_mappings_parser(), _default_store(), _run(), run_mappings(), build_repository_mappings() (+39 more)

### Community 25 - "Outcome"
Cohesion: 0.05
Nodes (58): 3.2 Dedupe and enqueue (one transaction), revision_id_for(), DeliveryIdReused, Outcome, PersistenceError, ReceivedDelivery, WebhookRepository, WebhookVerifier (+50 more)

### Community 26 - "pytest"
Cohesion: 0.05
Nodes (79): discover_repository_dependencies(), discover_dependencies_from_files(), DirectoryBaseline, base(), test_a_fifo_in_a_tree_never_blocks_a_read_or_a_write(), test_create_never_overwrites_and_modify_needs_an_existing_file(), test_directory_baseline_refuses_symlinks_and_oversize_trees(), test_directory_baseline_streams_files_and_skips_git() (+71 more)

### Community 27 - "ProcessResult"
Cohesion: 0.05
Nodes (63): WheelVerification, ProcessResult, StdinProcessRunner, PublishedVerifier, StaticEgress, test_every_dependency_container_shares_the_limits_including_the_ca_reader(), test_resolver_and_installer_carry_cpu_nofile_and_fsize_limits(), test_the_dependency_containers_run_by_the_image_id_they_were_keyed_under() (+55 more)

### Community 28 - "DockerWorkspaceRuntime"
Cohesion: 0.05
Nodes (33): OwnershipReader, ReapPolicy, DockerWorkspaceRuntime, finish(), kill(), kill(), _empty_directory(), _ids() (+25 more)

### Community 29 - "DynamoUnitOfWork"
Cohesion: 0.04
Nodes (25): 4.1 Tables, 4.2 Index usage, 4.4 Conditional writes, `row_version` and transactions, 4.5 Idempotency guards, 4.6 Transactional outbox, 4.8 TTL and retention, 4. Persistence, resolve_failure() (+17 more)

### Community 30 - "httpx"
Cohesion: 0.05
Nodes (55): classify(), GitHubRateLimitedError, GitHubRequestBudgetError, GitHubRequestPolicy, _int_header(), RateLimit, requests_left(), retry_after_seconds() (+47 more)

### Community 31 - "BaselineError"
Cohesion: 0.05
Nodes (31): BaselineReaders, OpaqueEntry, ProviderRepository, RepositoryBaselineReader, VerifiedBaseline, BaselineError, BaselineFile, BaselineSource (+23 more)

### Community 32 - "test_slice5_security_fixes.py"
Cohesion: 0.04
Nodes (60): 14. Slice 2: the browser runtime (implemented and verified on real Docker), secret_variants(), test_get_and_head_still_work_while_a_grant_is_open(), driver(), _PlaywrightError, Route, test_a_page_cannot_flood_the_model_with_a_giant_title_or_url(), test_a_popup_is_closed_but_the_main_page_is_not() (+52 more)

### Community 33 - "Coordinator"
Cohesion: 0.05
Nodes (17): 8.5 Dead jobs: every DEAD path runs the job kind's hook, _blocked_report(), ChildContext, Coordinator, parent_report_id(), UpstreamContract, Child, ContractDoc (+9 more)

### Community 34 - "test_change_store_dynamo.py"
Cohesion: 0.05
Nodes (44): 5.1 Unit of work, ChangeConflictError, ConcurrentModificationError, CodeChangeRequest, _attempt_refused(), failure(), DynamoChangeStore, DynamoChangeUnitOfWork (+36 more)

### Community 35 - "ListBaseline"
Cohesion: 0.05
Nodes (69): WorkspaceStatus, ContainerLimits, baseline(), baseline(), created(), ListBaseline, make_runtime(), spec() (+61 more)

### Community 36 - "test_session.py"
Cohesion: 0.06
Nodes (64): BrowserLimits, BrowserSessionError, test_a_network_listing_failure_fails_the_session_closed(), test_deeply_nested_runner_output_is_an_invalid_response_not_a_crash(), test_every_docker_network_gateway_and_the_owner_cidrs_reach_the_proxy(), test_more_than_the_inspect_chunk_of_networks_is_covered_and_a_huge_count_fails(), test_session_ids_are_96_bits_and_tmpfs_is_nodev(), test_the_session_passes_only_this_jobs_targets_to_the_proxy_container() (+56 more)

### Community 37 - "Rig"
Cohesion: 0.05
Nodes (51): recovery_for(), RetryQueue, worker_for(), Rig, automatic_rig(), failing_validation(), FailingReporter, status() (+43 more)

### Community 38 - "test_linux_sandbox_acceptance_script.py"
Cohesion: 0.06
Nodes (62): 7.8.1 Sandbox acceptance and execution image identity, _docker(), engine_facts(), fingerprint(), genuineness_reasons(), image_identity(), main(), _options() (+54 more)

### Community 39 - "deploy_webhook_lambda_floci.py"
Cohesion: 0.05
Nodes (47): _code(), delete(), deploy(), DeployError, Deployment, _ensure_api(), _ensure_function(), _ensure_role() (+39 more)

### Community 40 - "DynamoSqsJobQueue"
Cohesion: 0.05
Nodes (25): JobStatus, encode_timestamp(), new_job(), NewJob, _code(), _Duplicate, DynamoSqsJobQueue, _ids() (+17 more)

### Community 41 - "publisher.py"
Cohesion: 0.06
Nodes (32): 7.3 Workspace baseline (no git clone), 8. GitHub integration, DeliveryError, opaque_conflict(), opaque_reason(), DeliveryReceipt, DeliveryRequest, DeliveryStep (+24 more)

### Community 42 - "DependencyFailureCode"
Cohesion: 0.07
Nodes (66): _check_well_formed(), detect_maven_project(), MavenProject, _pom_paths(), _refuse(), _too_large(), _bound(), _check_engines() (+58 more)

### Community 43 - "make_rig"
Cohesion: 0.07
Nodes (53): FakeReporter, FakeSandbox, FakeSandboxes, make_rig(), _container(), durable(), FakePreparer, jira_reports() (+45 more)

### Community 44 - "test_outcome_classification.py"
Cohesion: 0.07
Nodes (71): classify(), _code(), _artifacts(), classify_captured(), classify_run(), _input(), _pytest_result(), rec() (+63 more)

### Community 45 - "worker_app"
Cohesion: 0.04
Nodes (39): 2.2 Worker (`worker_app`, `composition.py:517-664`), 8.2 Flows, AWS services (DynamoDB, SQS, S3), build_artifact_service(), build_delivery_publishers(), build_github_policy(), build_job_queue(), build_usage_store() (+31 more)

### Community 46 - "ArtifactKind"
Cohesion: 0.07
Nodes (51): ArtifactKind, ArtifactService, prepare_for_storage(), artifacts(), _att(), _Broken, _collector(), _issue() (+43 more)

### Community 47 - "time"
Cohesion: 0.05
Nodes (37): _labels(), _docker(), _image(), proxy(), _delete_bucket(), _delete_queues(), _delete_tables(), _describe() (+29 more)

### Community 48 - "test_engine_evidence.py"
Cohesion: 0.07
Nodes (60): honest_response(), plan(), test_a_change_without_test_files_needs_no_baseline_run(), test_a_failing_run_keeps_the_exit_code_classifier_and_records_counts(), failing(), test_a_modified_test_file_is_collected_on_the_baseline_tree_first(), answer(), test_a_stale_frame_replayed_from_an_earlier_run_is_invalid() (+52 more)

### Community 49 - "run"
Cohesion: 0.07
Nodes (67): FakePort, good_capture(), make(), make_open(), run(), test_a_click_that_leaves_the_story_site_blocks_reading_until_reopened(), test_a_failed_login_is_reported_and_attempts_are_limited(), test_a_failed_navigation_leaves_the_page_untrusted() (+59 more)

### Community 50 - "config.py"
Cohesion: 0.04
Nodes (28): docker(), main(), build_github_auth(), valid_github_token(), configure_logging(), redact_sensitive(), _scrub(), s() (+20 more)

### Community 51 - "browser/test_evidence.py"
Cohesion: 0.06
Nodes (56): _check_pixel_stream(), _check_png(), _chunk_length_ok(), EvidenceStoreError, _one_line(), safe_page_url(), safe_title(), ScreenshotInvalidError (+48 more)

### Community 52 - "PlaywrightDriver"
Cohesion: 0.05
Nodes (12): redact(), _changes_state(), _host_of(), _origin_of(), _origin_path(), _parse_args(), PlaywrightDriver, _port_of() (+4 more)

### Community 53 - "Settings"
Cohesion: 0.04
Nodes (16): _configured(), _settings_for_run(), open_change_service(), build_jira_reporter(), _jira_authenticator(), note_manual_final_approval(), _create_checkout_storage_parent(), _local_endpoint() (+8 more)

### Community 54 - "AttemptStatus"
Cohesion: 0.08
Nodes (52): AttemptStatus, _patch_baseline_files(), _java_rig(), test_a_maven_project_discovers_and_prepares_its_bundle_without_any_task_option(), test_an_unsupported_java_project_is_blocked_before_any_agent_work(), FakeNodePreparer, _node_rig(), _plan() (+44 more)

### Community 55 - ".build"
Cohesion: 0.04
Nodes (30): 6.4 The Deep Agent, 6.5 Model providers, 6.7 Tracing, 6. Agent orchestration, Failure policy, Known live-provider limits (not verified live), Multimodal Jira attachments (design), Not in scope (+22 more)

### Community 56 - "DockerSandbox"
Cohesion: 0.05
Nodes (21): WorkspaceRuntimeError, _mkdir_or_disk(), DockerSandbox, _run_capped(), sandbox_run_argv(), SandboxLimits, SandboxManager, test_a_bundled_plugin_runs_async_tests_in_validation_and_the_sandbox() (+13 more)

### Community 57 - "ValidationReport"
Cohesion: 0.06
Nodes (41): build_pull_request(), _option_labels(), pull_request_title(), _result(), safe(), safe_path(), tests_not_run_line(), PullRequestSpec (+33 more)

### Community 58 - "test_browser_e2e_offline.py"
Cohesion: 0.06
Nodes (39): credentials_file(), FakeSession, image_sha(), OfflineProvider, passwords(), RealPlanner, scope_of(), status() (+31 more)

### Community 59 - "test_dependency_inventory.py"
Cohesion: 0.08
Nodes (62): LockfileRecord, _bytes(), _codes(), _config(), _dump(), _excluded(), inventory_dependency_files(), _lock() (+54 more)

### Community 60 - "test_baseline_reader.py"
Cohesion: 0.08
Nodes (59): blob_bytes(), git(), reader_rig(), ReaderRig, add_member(), run(), copy_all(), run() (+51 more)

### Community 61 - "test_operations.py"
Cohesion: 0.06
Nodes (32): _ExecutorCostQuery, FakeChanges, FakeQueue, FakeStores, local(), run(), _Sts, test_a_decision_wakes_the_workflow_through_the_dynamodb_job_queue() (+24 more)

### Community 62 - "test_source_coverage.py"
Cohesion: 0.09
Nodes (51): runs_tests(), work_tree_edited(), answer(), on_run(), outcome_for(), answer(), coverage(), delete() (+43 more)

### Community 63 - "Any"
Cohesion: 0.04
Nodes (35): gh_check(), issue_status(), main(), send(), _adf(), _Artifacts, healthy(), test_dry_run_prints_the_summary_and_sends_nothing() (+27 more)

### Community 64 - "test_workspace_reaper.py"
Cohesion: 0.07
Nodes (42): claimed(), JobClaim, JobLease, decide(), Evidence, LeaseState, OwnerState, quarantine_removable() (+34 more)

### Community 65 - "keys.py"
Cohesion: 0.08
Nodes (48): DynamoJiraReportStore, _Refused, active_attempt_guard(), agent_thread(), approval(), approval_prefix(), approval_revocation(), approval_revocation_pk() (+40 more)

### Community 66 - "test_token_estimate.py"
Cohesion: 0.05
Nodes (33): task_message(), count_tokens(), summarization_token_counter(), pdf(), _att(), test_a_pdf_block_counts_by_pages_not_by_its_base64_length(), test_an_image_counts_by_its_dimensions_never_by_its_byte_size(), test_anthropic_document_blocks_and_invalid_base64_are_never_counted_as_text() (+25 more)

### Community 67 - "MetadataVerifier"
Cohesion: 0.06
Nodes (34): 7.5 Dependency provisioning and egress proxy, attested_files(), _https_fetch(), _is_tls_failure(), MetadataVerifier, published_hashes(), trust_context(), fetcher() (+26 more)

### Community 68 - "DestinationPolicy"
Cohesion: 0.05
Nodes (34): 13. Official documentation checked (and what it changed), _browser_policy(), canonical_host(), DestinationPolicy, endpoint_denials(), is_private(), parse_ip(), parse_legacy_ipv4() (+26 more)

### Community 69 - "test_dead_jobs.py"
Cohesion: 0.07
Nodes (31): 5.6 Job kinds, ReportRetryableError, AttemptRecovery, _uuid(), ParentReportHandler, attempt_in(), dead(), durable_intake() (+23 more)

### Community 70 - "StoryContext"
Cohesion: 0.07
Nodes (46): 7.4.7 Tests are opt-in, Do the role and description reach the agent?, StoryContext, _attachments_text(), _browser_block(), implementation_system(), implementation_task(), _known() (+38 more)

### Community 71 - "_Scanner"
Cohesion: 0.07
Nodes (14): ExcludedPath, _Facts, _join(), _load_json(), _manifest_root(), _manifest_type(), _parent(), _requirement_names() (+6 more)

### Community 72 - "test_browser_e2e_local.py"
Cohesion: 0.10
Nodes (42): tools(), evidence_context(), framed(), non_get(), _nothing_left_behind(), rig_with(), run_agent(), session_tools() (+34 more)

### Community 73 - "test_credentials.py"
Cohesion: 0.12
Nodes (53): load_credentials(), code_of(), doc(), entry(), load_doc(), test_a_directory_instead_of_a_file_is_refused(), test_a_duplicate_host_inside_one_entry_is_refused(), test_a_fifo_is_not_a_regular_file() (+45 more)

### Community 74 - "ManifestError"
Cohesion: 0.06
Nodes (37): _java_release_manifest(), _node_release_manifest(), _ImageManifest, JavaReleaseManifest, _load(), load_java_release_manifest(), load_node_release_manifest(), load_release_manifest() (+29 more)

### Community 75 - "BrowserSession"
Cohesion: 0.11
Nodes (42): BrowserCommandError, BrowserSession, _finish(), connect_via_proxy(), exec_in(), _hits(), _login(), proxy_log() (+34 more)

### Community 76 - "ReviseHandler"
Cohesion: 0.07
Nodes (9): 6.2.1 Review revision job (`code_change.revise`, ADR-022), CommentReader, RevisionStore, Revision, RevisionLink, RevisionRejection, _Refuse, ReviseHandler (+1 more)

### Community 77 - "workspaces/errors.py"
Cohesion: 0.05
Nodes (30): 7.7 Workspace limits, meta.json and the reaper, InvalidChangeError, ProtectedPathError, UnsafePathError, UnsupportedEntryError, WorkspaceDiskSpaceLowError, WorkspaceExistsError, WorkspaceFileCountError (+22 more)

### Community 78 - "Worker"
Cohesion: 0.06
Nodes (9): JobQueue, _cancelled_by(), _code(), _correlation_ids(), _lost(), Worker, test_a_dead_hook_cut_off_by_the_maintenance_budget_counts_as_a_failure(), test_the_dispatcher_relays_on_its_interval_and_sweeps_on_its_own() (+1 more)

### Community 79 - "ArtifactMeta"
Cohesion: 0.07
Nodes (8): ArtifactMeta, ArtifactStore, ScopedArtifacts, S3Backdoor, TestS3StoreContract, ArtifactBackdoor, ArtifactStoreContract, FailingArtifacts

### Community 80 - "require_execution_image"
Cohesion: 0.05
Nodes (35): build_workspace_reaper(), parent_report_dead(), require_execution_image(), _require_family_image(), _require_image_identity(), _require_java_image(), _require_node_image(), _require_python_image_state() (+27 more)

### Community 81 - "validation/test_evidence.py"
Cohesion: 0.05
Nodes (27): is_test_harness_control(), _explain(), _explained(), _first_party_names(), is_test_file(), _names_changed_file(), _plugin_missing(), _pytest() (+19 more)

### Community 82 - "test_run_issue.py"
Cohesion: 0.10
Nodes (41): attachment_preview(), check_environment(), preflight(), test_run_issue_preflight_prints_the_live_fix_without_registering(), _denied(), _failed(), _Fleet, _fleet_stores() (+33 more)

### Community 83 - "StepResult"
Cohesion: 0.09
Nodes (11): 6.1 LangGraph workflow graph, Nodes, _out(), GateState, StepResult, WorkflowSteps, after(), after_validate() (+3 more)

### Community 84 - "DynamoMultiRepoStore"
Cohesion: 0.10
Nodes (28): snapshot(), ReportClaim, _child_values(), DynamoMultiRepoStore, _in(), _Refused, all_items(), child() (+20 more)

### Community 85 - "SubprocessRunner"
Cohesion: 0.10
Nodes (39): _drain(), SubprocessRunner, _docker_run(), inspect(), _java_sandbox(), mounts(), networks(), _node_sandbox() (+31 more)

### Community 86 - "ApprovalGate"
Cohesion: 0.08
Nodes (34): ApprovalGate, build_graph(), checked_thread_id(), _config(), WorkflowRunner, test_the_runner_starts_on_one_saver_and_resumes_on_another(), FakeGraph, paused_rig() (+26 more)

### Community 87 - "publish_rig"
Cohesion: 0.10
Nodes (45): Fault, publish_rig(), test_an_open_pull_request_at_another_commit_is_never_taken_over(), posts(), test_a_branch_that_exists_with_another_commit_is_never_overwritten(), test_a_change_touching_an_opaque_path_is_refused_before_any_write(), test_a_changed_file_whose_remote_bytes_differ_is_refused(), test_a_closed_or_merged_pull_request_for_the_branch_is_a_conflict() (+37 more)

### Community 88 - "test_execution_image.py"
Cohesion: 0.07
Nodes (33): build_argv(), ca_file(), _dotenv_value(), expected_protocol(), image_protocol(), inspect_image(), main(), resolve_image() (+25 more)

### Community 89 - "GitHubTokenAuth"
Cohesion: 0.06
Nodes (17): _document(), _load_settings(), run_github(), _text(), _verify(), GitHubAuthError, GitHubTokenAuth, rate_limited() (+9 more)

### Community 90 - "test_node_profile.py"
Cohesion: 0.06
Nodes (39): WorkflowPreconditionError, ProfileReader, builtin_profile(), builtin_profile_document(), java_profile(), java_profile_document(), node_profile(), node_profile_document() (+31 more)

### Community 91 - "RepositoryAccessError"
Cohesion: 0.06
Nodes (23): ProviderRepositoryState, RepositoryAccessError, _NoToken, _body(), _error(), _forbidden(), GitHubRepositoryClient, _grant_page() (+15 more)

### Community 92 - "uuid"
Cohesion: 0.07
Nodes (30): MultiRepoBlockedError, declarations_for(), safe_detail(), _Budget, request_budget(), Hub, repo(), retry() (+22 more)

### Community 93 - "test_java_image.py"
Cohesion: 0.08
Nodes (40): _image(), _dockerfile(), _inspect(), _manifests(), Probe, _prod(), _s(), _start() (+32 more)

### Community 94 - "targets.py"
Cohesion: 0.08
Nodes (43): valid_host_name(), BrowserTarget, _canonical_target_host(), extract_targets(), _label_before(), normalize_url(), NormalizedUrl, Outcome (+35 more)

### Community 95 - "test_lambda_package.py"
Cohesion: 0.07
Nodes (36): application_files(), archive_contents(), build_package(), check_no_secret_names(), collect_site_files(), _install_dependencies(), main(), module_closure() (+28 more)

### Community 96 - "test_revision_slots.py"
Cohesion: 0.09
Nodes (37): before_start(), start(), _crash_naming_the_attempt(), _failing_release(), _overlapped(), _set(), test_a_change_before_the_agent_starts_runs_no_model_and_spends_no_slot(), test_a_crash_before_the_record_names_its_attempt_adopts_that_attempt() (+29 more)

### Community 97 - "test_proxy_ready_gate.py"
Cohesion: 0.08
Nodes (26): BrowserProxy, host_name_addresses(), HostAddresses, HostLookupError, main(), fake_dns(), make(), failing() (+18 more)

### Community 98 - "delivered"
Cohesion: 0.09
Nodes (41): delivered(), paused_at_final(), test_a_blocked_revision_leaves_the_pull_request_untouched_and_spends_no_repair(), test_a_closed_or_merged_pull_request_is_refused(), test_a_comment_whose_author_differs_from_the_signed_event_is_refused(), test_a_crash_after_the_attempt_started_resumes_it_and_never_starts_another(), test_a_dead_job_after_the_attempt_started_ends_and_reports_it(), test_a_deleted_or_invisible_comment_is_refused() (+33 more)

### Community 99 - "test_execution_adapters.py"
Cohesion: 0.10
Nodes (30): single_toolchain(), dependency_preparation(), python_profile(), test_dependencies_that_need_network_are_reported_not_enabled(), bound_tests(), check(), Counting, engine_run() (+22 more)

### Community 100 - "ImplementationPlan"
Cohesion: 0.06
Nodes (27): 4.7 Checkpoints and S3 offload, 9.4 Configuration (approved), Bedrock (staging and production), Compatibility test, Limitations, LLM API usage and cost tracking, Pricing, Provider and model (+19 more)

### Community 101 - "test_pytest_env.py"
Cohesion: 0.10
Nodes (34): _bundled_plugins(), _pytest11(), pytest_env(), _release(), _repository_mentions(), install(), addopts(), async_project() (+26 more)

### Community 102 - "test_maven_dependency_preparer.py"
Cohesion: 0.10
Nodes (37): project_request(), project_request(), classify_maven_failure(), maven_settings_xml(), mounts(), FakeDocker, preparer(), test_a_cached_bundle_is_reused() (+29 more)

### Community 103 - "test_node_image.py"
Cohesion: 0.08
Nodes (35): _dockerfile(), _fresh_manifest_cache(), _inspect(), _manifests(), Probe, _prod(), _s(), _start() (+27 more)

### Community 104 - "ConfigurationError"
Cohesion: 0.09
Nodes (34): Branch names, Configuration (environment contract), Local only: not settings, Repository mapping and the GitHub token, Settings you set, ADR-015: DynamoDB, SQS and S3 as the application's persistence, Bedrock through Floci: canary (2026-11-27, owner-approved), Consequences (+26 more)

### Community 105 - "LlmCallRecord"
Cohesion: 0.08
Nodes (22): CostQuery, CostRow, _line(), session_summary(), task_report(), Totals, totals(), CostReporter (+14 more)

### Community 106 - "test_jira_webhook_simulator.py"
Cohesion: 0.09
Nodes (27): build_event(), check_story(), describe_response(), fetch_issue(), main(), printable(), RefusedError, require_loopback() (+19 more)

### Community 107 - "test_llm_provider.py"
Cohesion: 0.09
Nodes (33): require_worker_environment(), _build(), build_chat_model(), _floci_bedrock(), bedrock(), floci_bedrock(), s(), test_an_empty_bedrock_endpoint_means_real_bedrock() (+25 more)

### Community 108 - "test_reference_hosts.py"
Cohesion: 0.08
Nodes (34): host_allowed(), _hosts(), load_reference_sources(), normalize_host(), ReferenceSources, _secondary(), hop(), _public() (+26 more)

### Community 109 - "test_collector_hardening.py"
Cohesion: 0.13
Nodes (33): png_of_size(), artifacts(), att(), collector(), issue(), limits(), manifest(), Reader (+25 more)

### Community 110 - "test_branch_format.py"
Cohesion: 0.09
Nodes (33): DeliveryTarget, branch_name(), checked_branch_format(), _fill(), is_delivery_branch(), _valid_ref(), valid_default_branch(), name() (+25 more)

### Community 111 - "test_result_capture_fix_wave2.py"
Cohesion: 0.11
Nodes (38): id_hashes(), _baseline(), _collect(), _extract(), _partial(), test_a_baseline_with_collection_errors_keeps_the_files_that_collected(), test_a_change_that_repairs_a_collection_error_passes(), test_a_changed_plugin_file_or_an_incomplete_plugin_list_forces_the_check() (+30 more)

### Community 112 - "test_dependency_selection.py"
Cohesion: 0.11
Nodes (42): discover(), _names(), _refused(), test_a_conflict_between_requirements_and_pyproject_groups_surfaces(), test_a_dependency_bearing_or_unparseable_setup_cfg_alone_blocks(), test_a_dev_only_requirements_file_keeps_the_pyproject_selection(), test_a_hostile_setup_cfg_line_is_parsed_in_linear_time(), test_a_huge_dotted_key_is_refused_quickly() (+34 more)

### Community 113 - "env_contract.py"
Cohesion: 0.09
Nodes (21): main(), DotenvFile, empty_is_unset_keys(), Entry, _env_name(), EnvFileError, forbidden_when_deployed(), _markers() (+13 more)

### Community 114 - "test_queue_stubbed.py"
Cohesion: 0.14
Nodes (38): serialize_item(), claimed(), _client(), condition_failed(), FixedClock, job_item(), message(), receive() (+30 more)

### Community 115 - "LocalFilesystemArtifactStore"
Cohesion: 0.08
Nodes (18): LocalFilesystemArtifactStore, _write_new(), artifacts(), artifacts(), backdoor(), files_of(), FilesystemBackdoor, root() (+10 more)

### Community 116 - "browser_proxy.py"
Cohesion: 0.06
Nodes (17): find_secrets(), redact_text(), SecretFinding, ReferenceDocument, add_parsers(), _reason(), url_refusal(), _embedded_ipv4() (+9 more)

### Community 117 - "test_browser_release.py"
Cohesion: 0.11
Nodes (31): 19. Browser image release identity (implemented; the manifest `release/browser-image.json` is committed), _browser_image(), browser_in_use(), _browser_manifest(), _release_enforced(), require_browser_image(), _require_browser_reference(), BrowserReleaseManifest (+23 more)

### Community 118 - "pipeline.py"
Cohesion: 0.08
Nodes (19): AcceptanceCommandError, AcceptanceError, GitInfo, document_hashes(), _safety_gate(), guard_argv(), SubprocessRunner, _git() (+11 more)

### Community 119 - "Job"
Cohesion: 0.10
Nodes (33): Job, _dead(), job(), _ok(), _retry(), _RetryAfter, _slow(), test_a_claimed_job_is_logged_with_its_attempt_and_never_its_payload() (+25 more)

### Community 120 - "ReferenceRefusedError"
Cohesion: 0.09
Nodes (30): ReferenceRefusedError, fetcher(), html_to_text(), ok(), test_a_configured_redirect_limit_is_honoured(), once(), test_a_configured_url_cap_is_enforced_and_stated_in_the_tool_description(), handler() (+22 more)

### Community 121 - "test_pipeline_floci.py"
Cohesion: 0.08
Nodes (27): build_change_service(), child_implementation_script(), cli(), deliver_twice(), _fresh_cli_settings(), running_worker(), small_planning_script(), test_a_crashed_last_attempt_ends_dead_terminal_and_reported_once_despite_jira_failures() (+19 more)

### Community 122 - "FakeGitHub"
Cohesion: 0.11
Nodes (6): forward_head(), is_upgrade(), Request, FakeGitHub, _connect(), _timeout()

### Community 123 - "test_workflow_browser.py"
Cohesion: 0.11
Nodes (32): browser_for_phase(), _target_hosts(), _events(), test_a_cleanup_failure_after_the_agent_finished_is_still_closed_and_finished(), test_a_finished_run_logs_started_with_sorted_hosts_then_closed(), test_a_session_that_cannot_start_logs_neither_started_nor_closed(), test_an_agent_failure_is_logged_as_not_finished_and_still_propagates(), test_nothing_is_logged_without_a_provider_or_targets() (+24 more)

### Community 124 - "make_client"
Cohesion: 0.10
Nodes (29): make_client(), _get(), test_backoff_is_capped(), test_connection_error_retried_then_unavailable(), test_logs_never_contain_secrets(), test_malformed_json(), test_non_json_content_type_rejected(), test_non_object_json_rejected() (+21 more)

### Community 125 - "aws_lambda_function.webhook"
Cohesion: 0.09
Nodes (43): aws_apigatewayv2_api.webhook, aws_apigatewayv2_integration.webhook, aws_apigatewayv2_route.jira, aws_apigatewayv2_stage.default, aws_cloudwatch_log_group.function, aws_iam_role_policy.webhook, aws_iam_role_policy.webhook_secret, aws_iam_role.webhook (+35 more)

### Community 126 - "test_result_capture.py"
Cohesion: 0.11
Nodes (38): extract_frame(), output(), _remove_frames(), _strip_partial_header(), _base(), _focus(), _node(), _raw() (+30 more)

### Community 127 - "test_intake_resolution.py"
Cohesion: 0.11
Nodes (27): repo_state(), ScriptedAccess, mapping_item(), live_coordinator(), test_children_follow_dependencies_then_the_declared_order(), test_every_child_carries_the_target_the_live_check_authorised(), test_more_repositories_than_the_limit_are_refused_without_extra_requests(), test_one_bad_reference_fails_the_whole_story_before_any_child() (+19 more)

### Community 128 - "test_reference_search.py"
Cohesion: 0.10
Nodes (26): Multi-repository, research and cost guards (2026-11-26), build_search_tool(), ReferenceSearcher, SearchHit, SearchResult, AnthropicDocumentSearch, FakeMessages, FakeSearcher (+18 more)

### Community 129 - "jira/errors.py"
Cohesion: 0.10
Nodes (17): Flow, run(), JiraAuthenticationError, JiraIntegrationError, JiraInvalidIssueReferenceError, JiraIssueNotFoundError, JiraPermissionError, JiraRateLimitError (+9 more)

### Community 130 - "with"
Cohesion: 0.05
Nodes (45): concurrency, cancel-in-progress, group, defaults, run, BUILDX_NO_DEFAULT_ATTESTATIONS, GITHUB_TOKEN, IMAGE_PIN_SOURCE (+37 more)

### Community 131 - "with"
Cohesion: 0.05
Nodes (45): concurrency, cancel-in-progress, group, defaults, run, BUILDX_NO_DEFAULT_ATTESTATIONS, GITHUB_TOKEN, IMAGE_PIN_SOURCE (+37 more)

### Community 132 - "with"
Cohesion: 0.05
Nodes (45): concurrency, cancel-in-progress, group, defaults, run, BUILDX_NO_DEFAULT_ATTESTATIONS, GITHUB_TOKEN, IMAGE_PIN_SOURCE (+37 more)

### Community 133 - "with"
Cohesion: 0.05
Nodes (45): concurrency, cancel-in-progress, group, defaults, run, BUILDX_NO_DEFAULT_ATTESTATIONS, GITHUB_TOKEN, IMAGE_PIN_SOURCE (+37 more)

### Community 134 - "source_coverage.py"
Cohesion: 0.08
Nodes (24): _ancestors(), _beside(), classify(), _computed_import(), evaluate(), Evidence, import_targets(), _imports() (+16 more)

### Community 135 - "recorded_prs"
Cohesion: 0.09
Nodes (28): draft_pr_lines(), final_lines(), Plan, recorded_prs(), RecordedPr, run(), _run(), Snapshot (+20 more)

### Community 136 - "test_review_fixes.py"
Cohesion: 0.10
Nodes (32): _body_length(), parse_request(), artifacts(), big(), Captures, chunk(), crafted_png(), png_code() (+24 more)

### Community 137 - "org.junit.jupiter.api.Test"
Cohesion: 0.06
Nodes (14): Calculator, CalculatorTest, Calculator, CalculatorTest, Calculator, CalculatorTest, Calculator, CalculatorTest (+6 more)

### Community 138 - "JobRetryableError"
Cohesion: 0.06
Nodes (17): 6.2 Refusal, retry and failure paths, 3.3 Intake job (`code_change.intake`), 5.1 Queue and message format, 5.2 Relay, 5.3 Claim, lease and heartbeat, 5.4 Retries and failure, 5.5 DLQ, 5.8 Graceful shutdown (+9 more)

### Community 139 - "build_browser_tools"
Cohesion: 0.09
Nodes (35): 15. Slice 3: agent tools, Story targets and worker wiring (implemented), 7. Agent tools (smallest surface), allowed_origins(), build_browser_tools(), browser_click(), browser_console(), render(), lines() (+27 more)

### Community 140 - "test_slice4_config.py"
Cohesion: 0.11
Nodes (29): build_browser_provider(), settings(), test_a_deployment_that_configured_no_browser_image_starts_without_a_browser(), test_an_issue_without_a_website_never_needs_the_browser_image(), test_the_browser_is_on_by_default(), clean_environment(), settings(), test_a_credentials_file_with_wrong_permissions_stops_start_up() (+21 more)

### Community 141 - "test_portable_paths.py"
Cohesion: 0.11
Nodes (32): find_repository_root(), ensure_private_root(), _refuse(), storage_root_diagnostic(), checkout(), make_checkout(), notes(), settings() (+24 more)

### Community 142 - "run_launcher"
Cohesion: 0.15
Nodes (37): LauncherRun, run_launcher(), frame_of(), test_a_collect_only_configuration_executes_nothing(), test_a_fabricated_summary_after_the_session_is_ignored(), test_a_hookwrapper_rewriting_reports_is_a_known_forgery(), test_a_large_output_cannot_push_the_frame_away(), test_a_test_error_is_recorded_as_error() (+29 more)

### Community 143 - "FakeDriver"
Cohesion: 0.14
Nodes (26): FakeDriver, one(), req(), run(), test_bad_arguments(), test_bad_ids_are_invalid_request_with_null_id(), test_close_ends_the_loop_and_later_requests_are_not_answered(), test_driver_errors_keep_their_code() (+18 more)

### Community 144 - "test_cli_dynamo.py"
Cohesion: 0.07
Nodes (21): 6.3 Approvals, _actor(), _approver(), ApproverIdentityError, caller_arn(), CallerIdentityError, acli(), cli() (+13 more)

### Community 145 - "test_proxy.py"
Cohesion: 0.12
Nodes (27): fetch(), get(), make_proxy(), ok(), start_server(), test_a_connect_timeout_is_a_502_not_a_hang(), test_a_long_one_way_download_is_not_cut_by_the_quiet_client_side(), test_a_name_that_resolves_to_infrastructure_is_refused() (+19 more)

### Community 147 - "jira/models.py"
Cohesion: 0.09
Nodes (21): JiraAttachment, JiraComment, JiraCommentList, JiraCustomField, JiraProject, JiraUser, _Model, fetch() (+13 more)

### Community 148 - "test_usage_dynamo.py"
Cohesion: 0.09
Nodes (20): AttemptPointers, _AlreadyRecorded, DynamoUsageStore, _order(), test_the_pointer_cache_is_bounded(), all_items(), call(), count_calls() (+12 more)

### Community 149 - "test_costs.py"
Cohesion: 0.11
Nodes (24): AcceptingStore, anthropic_message(), _error_response(), handler(), MemoryQuery, MemoryStore, result(), _scenario() (+16 more)

### Community 150 - "ChangeStore"
Cohesion: 0.07
Nodes (4): AttemptListing, ChangeStore, _listing(), MemoryChangeStore

### Community 151 - "PriceTable"
Cohesion: 0.10
Nodes (17): bedrock_base_model(), CallCost, PriceTable, TokenUsage, extract_usage(), _int(), ReportedUsage, test_budget_guard_never_treats_an_unpriced_model_as_free() (+9 more)

### Community 152 - "dynamo.py"
Cohesion: 0.09
Nodes (21): e2e_ready(), pytest_collection_modifyitems(), skip_reason(), handler(), _settings(), test_the_worker_app_enters_and_exits_cleanly_against_floci(), test_the_worker_refuses_to_start_on_a_missing_checkpoint_table(), worker_settings() (+13 more)

### Community 153 - "test_node_image_release_workflow.py"
Cohesion: 0.07
Nodes (30): _steps(), test_checkout_does_not_keep_the_token(), test_every_third_party_action_is_pinned_to_a_full_commit_sha(), test_exactly_one_published_digest_is_required(), test_it_deploys_nothing_approves_nothing_and_writes_to_no_repository(), test_it_runs_the_existing_harness_unchanged_and_requires_linux(), test_the_evidence_is_kept_even_when_a_step_fails(), test_the_image_is_built_once_and_only_in_the_publish_job() (+22 more)

### Community 154 - "test_makefile.py"
Cohesion: 0.13
Nodes (30): _cli(), _parsed(), _phony(), _recipe(), _repo_make(), _targets(), test_acceptance_cleans_up_on_any_exit(), test_approval_key_prints_a_new_key_and_writes_nothing() (+22 more)

### Community 155 - "DurableJiraReporter"
Cohesion: 0.08
Nodes (4): 5.7 Dead hooks and maintenance, DurableJiraReporter, JiraReportStore, _Missing

### Community 156 - "aws_local_test.py"
Cohesion: 0.11
Nodes (18): check(), check_instance(), check_resources(), check_sandbox(), check_webhook_to_worker(), post(), check_worker(), Instance (+10 more)

### Community 157 - "test_node_dependency_bundle_docker.py"
Cohesion: 0.10
Nodes (17): _names(), NodeDependencyToolchain, NodePreparer, NodeLock, _ok(), prepared(), preparer(), recording() (+9 more)

### Community 158 - "execution_adapters"
Cohesion: 0.09
Nodes (25): build_dependency_preparer(), build_jira_reader(), build_node_dependency_toolchain(), build_sandbox_manager(), build_workspace_runtime(), dependency_root(), execution_adapters(), execution_families() (+17 more)

### Community 159 - "test_java_image_docker.py"
Cohesion: 0.09
Nodes (24): check_image_present(), _image_missing(), _docker(), docker_ready(), _exec(), sandbox(), test_a_python_image_is_never_taken_for_the_java_image(), test_the_container_environment_is_the_toolchain_environment() (+16 more)

### Community 160 - "Architecture decisions (owner-approved 2026-11-25)"
Cohesion: 0.05
Nodes (37): Architecture (fixed), Browser targets, Code graph, Engineering, Security invariants, Amendments (2026-11-25, owner-approved), Architecture decisions (owner-approved 2026-11-25), Execution sandbox acceptance (2026-12-09) (+29 more)

### Community 161 - "AttachmentCollector"
Cohesion: 0.09
Nodes (16): AttachmentBundle, AttachmentCollector, AttachmentInput, _list(), _note(), _records(), safe_name(), sha256() (+8 more)

### Community 162 - "test_execution_release_candidate.py"
Cohesion: 0.12
Nodes (26): _browser_runtime(), build_candidate(), CandidateError, _inspect(), main(), _run_chrome(), NodeReleaseManifest, browser_docker() (+18 more)

### Community 163 - "test_resolver_tls.py"
Cohesion: 0.12
Nodes (26): classify_resolver_failure(), corporate_ca_certificates(), ca_file(), _env(), FakeDocker, _mounts(), _pem_certificate(), _preparer() (+18 more)

### Community 164 - "test_java_checks_docker.py"
Cohesion: 0.18
Nodes (29): _aica(), aica_before(), _check(), _codes(), _command(), _docker(), docker_ready(), _exec() (+21 more)

### Community 165 - "json_response"
Cohesion: 0.15
Nodes (30): comment_payload(), comments_page(), json_response(), user(), _reader(), test_bad_comment_page_shape(), test_comment_total_cap_marks_truncation(), handler() (+22 more)

### Community 166 - "ResolverEgress"
Cohesion: 0.10
Nodes (18): egress_hosts(), ResolverEgress, _index_reachable(), _ok(), _requirements(), test_a_proxy_left_by_a_sigkilled_worker_is_removed_by_the_next_route(), test_resolver_route_allows_only_the_index_through_the_proxy(), main() (+10 more)

### Community 167 - "test_delivery_without_tests.py"
Cohesion: 0.15
Nodes (27): commit_message(), check(), compiled(), compiler(), manifest_of(), refusals(), test_a_body_over_the_size_limit_is_still_rejected(), test_a_changed_test_file_fails_before_anything_runs() (+19 more)

### Community 168 - "test_java_dependency_bundle_docker.py"
Cohesion: 0.11
Nodes (16): MavenDependencyToolchain, MavenPreparer, _listing(), _ok(), prepared(), Prepared, preparer(), recording() (+8 more)

### Community 169 - "frame"
Cohesion: 0.15
Nodes (26): ChangeFocus, verify_run(), frame(), _baseline(), _extract(), test_1001_created_tests_and_a_600_character_id_pass(), test_a_baseline_frame_keeps_per_file_counts_ids_and_deselection(), test_a_config_change_that_deselects_more_is_blocked() (+18 more)

### Community 170 - "aws/outputs.tf"
Cohesion: 0.10
Nodes (32): aws_cloudwatch_log_group.worker, aws_cloudwatch_metric_alarm.jobs_dlq, aws_dynamodb_table.this, aws_iam_role_policy.worker, aws_s3_bucket_lifecycle_configuration.this, aws_s3_bucket_public_access_block.this, aws_s3_bucket_server_side_encryption_configuration.this, aws_s3_bucket.this (+24 more)

### Community 171 - "test_delivery_evidence.py"
Cohesion: 0.14
Nodes (27): honest(), automatic(), awaiting_final(), kinds(), _legacy(), on_test(), run(), _other_attempt() (+19 more)

### Community 172 - "test_blocked_validation.py"
Cohesion: 0.13
Nodes (21): assert_blocked_without_delivery(), bad(), FailingAfterImplementation, implement(), kinds(), on_test(), run(), rig_with() (+13 more)

### Community 173 - "test_model_fallback.py"
Cohesion: 0.13
Nodes (18): build_fallback_model(), anthropic_over_fake_http(), answer(), down(), note(), plan_answer(), provider(), respond() (+10 more)

### Community 174 - "test_graphify_hook.py"
Cohesion: 0.20
Nodes (22): repo(), Repo, runs(), test_added_renamed_and_deleted_files_are_reflected(), test_check_fails_when_graphify_fails(), test_check_passes_when_fresh_and_fails_when_stale(), test_commit_all_flag_includes_the_refreshed_graph(), test_commit_without_source_changes_does_not_rebuild() (+14 more)

### Community 175 - "acca_pytest_launcher.py"
Cohesion: 0.09
Nodes (14): encode_frame(), _fail(), _final(), id_hash(), id_key(), ids_digest(), _inside(), main() (+6 more)

### Community 176 - "UsageTracker"
Cohesion: 0.09
Nodes (12): 6.6 Cost ledger and budget, Capture, Persistence and idempotency, Runaway-cost guards (any model), BudgetExceededError, BudgetGuard, stage_of(), UsageCallbackHandler (+4 more)

### Community 177 - "browser/runner.py"
Cohesion: 0.09
Nodes (19): _cookie_domain_matches(), _error(), _fixed_point(), _handle(), _key_names(), _line(), log(), _LoginGrant (+11 more)

### Community 178 - "test_checkpointer_dynamo.py"
Cohesion: 0.11
Nodes (11): _blob_graph(), BlobState, _config(), env(), Env, _payload(), test_checkpoints_expire_after_the_configured_retention(), test_floci_enforces_the_dynamodb_item_size_limit() (+3 more)

### Community 179 - "CommentJira"
Cohesion: 0.15
Nodes (24): marker(), report_text(), CommentJira, Rig, test_a_200_posts_once_with_the_marker_and_settles_posted(), test_a_429_waits_retry_after_then_posts_after_checking_for_the_marker(), test_a_comment_by_someone_else_carrying_the_marker_does_not_suppress_the_report(), test_a_failed_lookup_never_posts_blindly() (+16 more)

### Community 180 - "test_errors.py"
Cohesion: 0.14
Nodes (24): _default_sleep(), assert_clean(), _Broken, cancelled(), failed(), sleeps(), Sleeps, stubbed() (+16 more)

### Community 181 - "FakeContext"
Cohesion: 0.08
Nodes (6): FakeBrowser, FakeContext, _Loc, __aenter__(), _targets(), test_a_second_submit_url_with_another_or_state_changing_query_is_refused()

### Community 182 - "execution_references.py"
Cohesion: 0.14
Nodes (17): _aliases(), _argument(), _checked(), _dotted(), _hides_failure(), _ignored(), _literal(), _may_not_pass() (+9 more)

### Community 183 - "DynamoRevisionStore"
Cohesion: 0.14
Nodes (18): 4.3 Entities and key patterns, revision(), revision_slot(), DynamoRevisionStore, _SlotRefused, items(), record(), slot() (+10 more)

### Community 184 - "StoryAttachment"
Cohesion: 0.08
Nodes (8): Revision slots (2026-12-08), Review revisions (ADR-022), _is_bad_request(), _is_request_too_large(), _log_attachments_sent(), _without(), StoryAttachment, BrowserPort

### Community 185 - "test_env_scripts.py"
Cohesion: 0.23
Nodes (25): assert_no_values(), files(), run(), test_a_file_that_is_not_utf8_is_reported_by_path_only(), test_an_advanced_setting_is_known_and_survives_a_sync(), test_an_empty_required_key_counts_as_missing(), test_an_unclosed_quote_never_turns_value_lines_into_key_names(), test_apply_backs_up_and_rewrites_with_the_example_comments() (+17 more)

### Community 186 - "graphify-validation.yml"
Cohesion: 0.08
Nodes (30): concurrency, cancel-in-progress, group, if, runs-on, steps, timeout-minutes, jobs (+22 more)

### Community 187 - "test_local_status.py"
Cohesion: 0.16
Nodes (20): main(), _client(), _default_queue_name(), _missing(), _outbox_client(), _queue_stub(), _queue_with(), _Stub (+12 more)

### Community 188 - "test_agent_integration.py"
Cohesion: 0.10
Nodes (17): story(), test_a_multi_repository_run_is_told_what_the_other_repositories_are_for(), test_a_single_repository_run_is_told_what_its_repository_is_for(), test_nothing_is_added_without_a_mapping(), build(), captured(), _Session, settings() (+9 more)

### Community 189 - "test_change_retry.py"
Cohesion: 0.09
Nodes (12): MemoryChangeUow, _State, assigned(), LosingRaces, lost(), Sleeps, test_a_lost_race_reruns_start_attempt_in_a_new_unit_of_work(), test_every_mutation_is_retried() (+4 more)

### Community 190 - "JiraIssue"
Cohesion: 0.13
Nodes (11): JiraIssue, JiraRichText, FakeJira, NoRepositoryJira, _Jira, test_every_skip_reason_reaches_the_prompt_input_and_the_jira_report(), _JiraWithAttachments, _StoryJira (+3 more)

### Community 191 - "CliStores"
Cohesion: 0.11
Nodes (12): _changes(), _costs(), _hard_exit(), _jobs(), _line_buffered_output(), _reports(), run(), _Signals (+4 more)

### Community 192 - "to_rich_text"
Cohesion: 0.17
Nodes (25): _attr(), _blocks(), _children(), _inline(), _list(), _render(), _State, to_rich_text() (+17 more)

### Community 193 - "linux-sandbox-acceptance.yml"
Cohesion: 0.06
Nodes (30): runs-on, steps, timeout-minutes, concurrency, cancel-in-progress, group, defaults, run (+22 more)

### Community 194 - "map_issue"
Cohesion: 0.13
Nodes (24): map_issue(), parse_timestamp(), issue_payload(), test_client_refuses_non_api_paths(), test_custom_field_list_members(), test_default_jitter_is_bounded(), test_non_dict_user_and_project_are_none(), test_a_comment_without_properties_is_public_unless_it_has_visibility() (+16 more)

### Community 195 - "test_resolver_tls_docker.py"
Cohesion: 0.13
Nodes (15): EgressViaTestNetwork, Index, Pki, _preparer(), RecordingRunner, _request(), _requirements(), _run() (+7 more)

### Community 196 - "test_delivery_eligibility.py"
Cohesion: 0.21
Nodes (24): _evidence(), passed(), baseline(), refusals(), _runner(), test_a_blocked_source_coverage_check_is_refused_whatever_the_decision(), test_a_legacy_report_is_refused_first_as_missing_evidence(), test_a_legacy_report_without_evidence_is_never_deliverable() (+16 more)

### Community 197 - "environment"
Cohesion: 0.07
Nodes (29): name, FLOCI_DEFAULT_REGION, FLOCI_SERVICES_DOCKER_NETWORK, FLOCI_SERVICES_UI_BIND_ADDRESS, FLOCI_SERVICES_UI_IMAGE, FLOCI_STORAGE_MODE, FLOCI_STORAGE_PERSISTENT_PATH, FLOCI_STORAGE_SERVICES_DYNAMODB_ITEM_LAYOUT (+21 more)

### Community 198 - "test_publisher_revision.py"
Cohesion: 0.16
Nodes (19): DeliveryOutcome, PublishRig, test_a_branch_of_any_format_is_delivered_retried_and_revised(), commits(), test_first_delivery_and_revision_commit_as_the_configured_identity(), test_two_repositories_are_committed_as_the_same_identity(), who(), delivered() (+11 more)

### Community 199 - "floci_settings"
Cohesion: 0.10
Nodes (16): describe(), floci_settings(), stub_tables(), test_a_failing_workspace_reaper_does_not_abort_worker_startup(), test_intake_builds_the_dynamodb_webhook_repository_and_no_sqs_or_s3_client(), test_the_worker_does_not_start_with_an_unpriced_fallback_model(), test_the_worker_fails_fast_on_missing_jira_or_github_configuration(), test_the_worker_reaps_stale_workspaces_once_at_startup() (+8 more)

### Community 200 - "test_webhook_signature.py"
Cohesion: 0.14
Nodes (15): VerificationResult, JiraCloudSignatureVerifier, sign(), test_altered_body_mismatch(), test_malformed_signature(), test_missing_signature(), test_rejects_short_secret(), test_unicode_payload_over_exact_utf8_bytes() (+7 more)

### Community 201 - "HttpReferenceFetcher"
Cohesion: 0.09
Nodes (8): address_is_public(), HttpReferenceFetcher, _resolve(), _Text, test_every_redirect_hop_is_checked_against_the_allow_list(), test_html_with_megabytes_of_head_scripts_still_yields_its_body_text(), public(), test_unresolvable_hosts_are_refused()

### Community 202 - "GateStatus"
Cohesion: 0.18
Nodes (21): decide(), GateStatus, _filled(), _gate(), _replace(), test_a_blocked_mandatory_gate_is_blocked(), test_a_complete_local_pass_is_approved(), test_a_duplicate_gate_is_incomplete() (+13 more)

### Community 203 - "test_report_attachment_section.py"
Cohesion: 0.13
Nodes (15): AttachmentNote, attachment_report_section(), _shown_type(), branch_exists_line(), branch_rejected_line(), pull_request_exists_line(), safe_line(), _Attachments (+7 more)

### Community 204 - "Duplex"
Cohesion: 0.08
Nodes (6): Duplex, _ProcessDuplex, Spawner, SubprocessSpawner, test_subprocess_spawner_exchanges_lines_with_a_real_process(), test_no_docker_client_environment_holds_the_token()

### Community 205 - "test_the_whole_pipeline_survives_a_crash_a_lost_message_and_a_large_checkpoint"
Cohesion: 0.12
Nodes (14): all_s3_objects(), assert_token_never_stored(), change_items(), depth(), refused_at_intake(), Rig, scan(), stored_target() (+6 more)

### Community 206 - "test_repair_cycles.py"
Cohesion: 0.19
Nodes (20): assert_not_delivered(), automatic(), bad(), kinds(), run(), test_a_change_that_passes_first_time_spends_no_repair_cycle(), test_a_failed_run_still_records_its_usage(), implement() (+12 more)

### Community 207 - "test_command_policy.py"
Cohesion: 0.14
Nodes (23): check(), test_allowed_commands(), test_bad_cwd(), test_cross_family_executables_are_rejected(), test_cwd_ok(), test_denied_commands(), test_empty_argv(), test_environment_is_allow_listed() (+15 more)

### Community 208 - "base64"
Cohesion: 0.10
Nodes (12): encode_inputs(), encode_inputs(), wrapper(), retry_delay(), BasicAuthenticator, JiraAuthenticator, _full_jitter(), JiraClientConfig (+4 more)

### Community 209 - "test_pipeline.py"
Cohesion: 0.19
Nodes (16): checkbox_state(), h2_status(), test_a_marked_checkbox_is_still_not_granted_by_the_pipeline(), test_a_passing_report_does_not_authorize_anthropic_github_aws_or_h2(), FakeRunner, git_info(), settings(), test_a_changed_owner_document_blocks_the_run() (+8 more)

### Community 210 - "test_closeout_regressions.py"
Cohesion: 0.10
Nodes (15): test_a_failed_refresh_never_shrinks_the_known_host_addresses(), test_a_longer_word_in_a_path_is_not_a_state_change(), test_a_run_together_action_value_is_refused(), test_a_slow_host_lookup_never_blocks_the_event_loop(), test_control_names_are_matched_as_whole_words_not_word_parts(), test_control_plane_ports_are_denied_by_default(), test_host_addresses_are_looked_up_once_per_refresh_and_kept(), test_more_runtime_host_names_are_denied() (+7 more)

### Community 211 - "test_java_coverage.py"
Cohesion: 0.21
Nodes (22): change(), _coverage(), evidence(), judge(), test_a_deleted_java_source_is_exempt_like_a_deletion_is_for_the_compile_to_judge(), test_a_modified_source_named_by_a_passed_test_is_deliverable(), test_a_name_inside_another_word_is_not_a_mention(), test_a_name_only_in_a_comment_is_not_a_mention() (+14 more)

### Community 212 - "test_jira_architecture.py"
Cohesion: 0.11
Nodes (16): _imports(), test_application_depends_only_inward(), test_domain_has_no_http_or_web_imports(), test_httpx_is_a_runtime_dependency(), test_no_http_route_exposes_jira_rest(), test_no_http_write_calls_in_jira_integration(), test_the_reporter_only_adds_a_comment(), imports() (+8 more)

### Community 213 - "rig"
Cohesion: 0.11
Nodes (15): docker(), Resources, KillOnFirstCall, main(), rig(), sandboxes_of(), build_world(), dump() (+7 more)

### Community 214 - "test_launcher_v2.py"
Cohesion: 0.14
Nodes (17): raw_frame(), test_a_failing_pytest_subtest_fails_its_test(), test_a_failing_unittest_subtest_fails_its_test(), test_a_node_id_over_500_characters_is_hashed(), test_a_path_mode_that_is_not_a_boolean_is_refused(), test_a_test_that_closes_the_frame_descriptor_leaves_no_frame_and_keeps_its_exit(), test_every_collected_file_has_collected_and_passed_counts(), test_more_than_1000_focus_tests_are_listed_as_hashes() (+9 more)

### Community 215 - "test_safety.py"
Cohesion: 0.19
Nodes (16): credentials_are_dummy(), inspect_safety(), _load(), _git(), _settings(), test_a_clean_loopback_checkout_may_run(), test_a_developer_profile_is_not_the_session_key(), test_a_dirty_tree_is_local_but_not_a_pass() (+8 more)

### Community 216 - "lambda_handler"
Cohesion: 0.12
Nodes (15): 1.1 Package tree, 1.2 Entry points, 1. Repository and module architecture, error_body(), result_body(), _event_parts(), _headers(), lambda_handler() (+7 more)

### Community 217 - "DynamoDB data model, job model and checkpointer"
Cohesion: 0.08
Nodes (26): 10.1 DynamoDB (`docs/services/dynamodb.md` at 2.5.0), 10.2 SQS and S3 (used by the job model and artifact store), 10.3 Bedrock Runtime (`docs/services/bedrock-runtime.md` at 2.5.0), 10.4 Gaps to design and test around, 10. Floci 2.5.0 verification, 11. LLM modes, 12. Where data lives, 13. Cost (+18 more)

### Community 218 - "aws/variables.tf"
Cohesion: 0.16
Nodes (25): aws_instance.worker, data.aws_ssm_parameter.ubuntu, local.worker_environment, module.webhook, var.ami_id, var.app_env, var.associate_public_ip_address, var.aws_region (+17 more)

### Community 219 - ".run_once"
Cohesion: 0.09
Nodes (12): BeatScriptQueue, test_a_hung_heartbeat_does_not_delay_a_job_that_finishes_in_time(), quick(), test_a_hung_heartbeat_times_out_before_the_lease_runs_out_and_records_nothing(), slow(), test_each_job_runs_inside_its_own_job_context(), handler(), test_every_log_line_of_a_job_carries_its_correlation_ids_and_no_secret() (+4 more)

### Community 220 - "JiraOutcomeReporter"
Cohesion: 0.11
Nodes (7): _adf(), _adf_text(), _classify(), JiraOutcomeReporter, _retry_after(), jira_reporter(), test_adf_always_has_a_block_node_even_for_blank_text()

### Community 221 - "test_browser_login_redirect_docker.py"
Cohesion: 0.14
Nodes (13): _requirements(), bodies(), login(), _requirements(), test_a_307_or_308_answer_to_the_login_post_never_repeats_the_password(), test_a_get_redirect_chain_to_a_state_changing_path_never_reaches_it(), test_a_redirect_of_the_login_post_to_a_state_changing_path_is_not_followed(), test_a_second_submit_button_with_a_state_changing_query_makes_it_no_login_form() (+5 more)

### Community 222 - "test_stored_target.py"
Cohesion: 0.17
Nodes (15): RefusingPublisher, run(), test_a_branch_pushed_by_an_earlier_delivery_run_is_still_named(), test_a_failure_after_the_branch_was_pushed_names_the_branch(), test_a_failure_before_any_branch_still_says_no_branch_exists(), test_a_grant_revoked_before_publishing_reaches_no_publisher(), test_a_grant_revoked_before_the_baseline_stops_without_a_workspace(), test_a_missing_write_permission_is_terminal_and_names_the_permission() (+7 more)

### Community 223 - "test_teardown_shield.py"
Cohesion: 0.15
Nodes (12): drain_teardowns(), tear_down(), _teardown_done(), Runtime, Sandboxes, test_a_second_cancellation_cannot_interrupt_the_teardown(), test_a_teardown_cut_off_by_cancellation_can_be_awaited_before_the_loop_closes(), test_both_steps_run_in_order() (+4 more)

### Community 224 - "_env.sh"
Cohesion: 0.15
Nodes (20): ensure_queue(), queue_attribute(), 10-sqs.sh script, 20-s3.sh script, create_table(), ensure_table(), gsi_layout(), 60-dynamodb.sh script (+12 more)

### Community 225 - "launcher_module"
Cohesion: 0.12
Nodes (18): captured(), answer(), focus(), _launcher(), launcher_module(), node_hash(), payload(), leaky() (+10 more)

### Community 226 - "test_story_and_reporting.py"
Cohesion: 0.16
Nodes (15): CommentStatus, ReportOutcome, reporter(), test_a_permanent_comment_failure_is_reported_as_permanent(), test_a_retryable_comment_failure_is_reported_as_failed_not_raised(), test_comment_post_failures_are_classified(), test_comment_post_returns_the_created_comment_id(), test_comment_post_timeout_is_retryable_and_never_retried_inside() (+7 more)

### Community 227 - "test_node_checks_docker.py"
Cohesion: 0.18
Nodes (15): _check(), baseline(), _docker(), docker_ready(), _pkg(), test_a_failing_lint_is_blamed_on_the_change_only_when_the_base_passes(), test_a_js_file_with_jsx_defers_to_the_repository_script(), test_a_jsx_change_is_judged_by_the_repository_lint_script_in_the_sandbox() (+7 more)

### Community 228 - "MemoryQueue"
Cohesion: 0.11
Nodes (4): FlakyQueue, HangingBeatQueue, MemoryQueue, test_the_relay_keeps_dispatching_while_jira_reporting_hangs()

### Community 229 - "test_tool_trace.py"
Cohesion: 0.15
Nodes (14): tool(), looping(), note(), test_the_model_call_budget_ends_the_run_and_its_usage_is_counted(), test_the_recursion_limit_ends_the_run_with_a_stable_code(), test_the_tool_call_budget_ends_the_run_with_a_stable_code(), lookup(), request() (+6 more)

### Community 230 - "MemoryReportStore"
Cohesion: 0.11
Nodes (6): ReportClaim, ReportRecord, _record(), MemoryReportStore, test_a_dead_intake_whose_request_got_an_attempt_meanwhile_cancels_its_report(), raced()

### Community 231 - "AI Code Change Agent: Low-Level Design"
Cohesion: 0.10
Nodes (19): 7.1 Local (development and test), 7.2 Staging and production, 7. Infrastructure, 10. Artifact storage, 12.1 Fields, 12.2 Cross-field rules (`core/config.py:343-453`), 12. Configuration reference, 13. CLI reference (+11 more)

### Community 232 - "Multi-repository issues"
Cohesion: 0.09
Nodes (23): Choosing repositories: Summary keywords, Create a multi-repository issue, Cross-repository contracts, Declaration format, Description annotations (optional), Design, Example 1: one repository, Example 2: two independent repositories (+15 more)

### Community 233 - "test_boundaries.py"
Cohesion: 0.13
Nodes (15): acceptance_criteria(), Story, story_of(), imports(), story(), test_a_story_without_a_url_is_unchanged(), test_the_agent_package_sees_the_browser_only_through_the_port_and_the_url_rules(), test_the_browser_package_is_confined_to_the_worker_and_the_container() (+7 more)

### Community 234 - "ProcessRunner"
Cohesion: 0.13
Nodes (10): DockerBrowserProvider, _docker(), reap_orphans(), dead(), _remove(), _ro_mount(), ProcessRunner, pid_alive() (+2 more)

### Community 235 - "test_verify_cli.py"
Cohesion: 0.19
Nodes (12): hub(), run(), settings(), test_a_missing_or_invalid_pat_fails_without_echoing_it(), test_a_next_page_on_another_host_is_refused(), test_a_transport_failure_is_sanitised(), test_an_unparseable_next_link_is_a_typed_failure_without_a_traceback(), test_json_output_is_one_document_without_the_token() (+4 more)

### Community 236 - "acceptance/report.py"
Cohesion: 0.19
Nodes (15): GateResult, owner_authorization(), _failed(), AcceptanceReport, _actual(), build_report(), _focus(), _gate() (+7 more)

### Community 237 - "test_architecture.py"
Cohesion: 0.17
Nodes (14): files(), imports(), test_github_adapters_use_rest_only_and_keep_the_token_out_of_urls_and_processes(), test_github_writes_never_merge_force_or_touch_other_verbs(), test_no_redis_and_no_static_allowlist(), test_nothing_imports_a_sql_driver_orm_or_migration_tool(), test_only_the_anthropic_and_bedrock_providers_exist(), test_sdk_imports_are_confined() (+6 more)

### Community 238 - "test_java_image_release_workflow.py"
Cohesion: 0.14
Nodes (16): _steps(), test_checkout_does_not_keep_the_token(), test_every_third_party_action_is_pinned_to_a_full_commit_sha(), test_exactly_one_published_digest_is_required(), test_it_deploys_nothing_approves_nothing_and_writes_to_no_repository(), test_it_runs_the_existing_harness_unchanged_and_requires_linux(), test_only_the_java_image_is_built_tagged_or_pushed(), test_the_evidence_is_kept_even_when_a_step_fails() (+8 more)

### Community 239 - "test_execution_references.py"
Cohesion: 0.20
Nodes (18): check(), run(), test_a_deleted_module_still_loaded_by_name_is_blocked(), test_a_hidden_assertion_or_an_aliased_block_is_not_evidence(), test_a_launch_inside_a_test_that_cannot_pass_is_not_evidence(), test_a_literal_dynamic_reference_links_the_module(), test_a_load_whose_failure_is_expected_or_swallowed_is_not_evidence(), test_a_test_helper_that_runs_the_command_counts() (+10 more)

### Community 240 - "Local end-to-end run: one real Jira issue, one command"
Cohesion: 0.10
Nodes (21): Approval signing key, Approvals, reports and failed jobs, Command reference, Dry run, then the real run, Duplicates, `.env` settings for a real run, Issue Summary, Jira issues, runs and results (+13 more)

### Community 241 - "doctor.py"
Cohesion: 0.19
Nodes (11): arch_label(), ca_status(), check_docker(), check_uv(), classify_error(), default_run(), find_python(), find_tool() (+3 more)

### Community 242 - "test_node_dependency_toolchain.py"
Cohesion: 0.20
Nodes (13): decode_inputs(), FakePreparer, project(), tarball(), test_a_bundle_without_a_preparer_is_unavailable_and_nothing_is_a_no_op(), test_an_unsupported_project_is_refused_with_a_fixed_code(), test_every_ecosystem_takes_the_same_discovery_and_bundle_path(), test_no_lockfile_is_refused() (+5 more)

### Community 243 - "test_workspace_reaper_dynamo.py"
Cohesion: 0.24
Nodes (9): ServiceAttemptStatus, StoreOwnershipReader, now(), test_a_completed_job_removes_and_an_unreadable_state_skips(), test_a_lease_held_by_another_worker_is_kept(), test_an_active_lease_keeps_and_an_expired_one_removes(), test_an_expired_lease_within_the_grace_is_kept(), World (+1 more)

### Community 244 - "test_jira_attachments.py"
Cohesion: 0.17
Nodes (11): _att(), _raw(), _reader(), test_attachment_metadata_is_kept_and_urls_are_dropped(), test_download_errors_map_to_jira_errors(), test_download_refuses_a_non_numeric_id_before_any_request(), test_download_timeouts_are_retried_then_raised_as_retryable(), test_download_uses_the_id_path_redirect_false_and_auth() (+3 more)

### Community 245 - "test_login_runner.py"
Cohesion: 0.17
Nodes (12): granted(), post(), PostRoute, test_a_route_decision_that_raises_is_a_refusal_never_a_hang(), test_a_valid_login_reaches_the_driver_with_the_default_timeout(), test_credentials_are_scrubbed_from_every_output_the_page_can_influence(), test_login_arguments_are_validated_and_errors_never_echo_values(), test_no_grant_expired_grant_and_used_grant_mean_read_only() (+4 more)

### Community 246 - "local_status.py"
Cohesion: 0.19
Nodes (11): load_settings(), app_table_name(), _depths(), floci(), idle(), infra(), job_queue_name(), _outbox() (+3 more)

### Community 247 - "score.py"
Cohesion: 0.19
Nodes (13): _junit(), _terraform(), GateSpec, _block(), blocked(), Case, _junit_gate(), _result() (+5 more)

### Community 248 - "test_node_lock.py"
Cohesion: 0.23
Nodes (13): _package_name(), validate_node_lock(), entry(), lock(), refusal(), test_a_bundled_package_without_a_source_is_part_of_its_parent(), test_a_link_a_workspace_and_an_entry_without_a_source_are_refused(), test_a_lock_larger_than_the_limit_is_refused() (+5 more)

### Community 249 - "test_workspace_limits_docker.py"
Cohesion: 0.25
Nodes (12): assert_hardened(), Box, box(), _docker(), inspect(), make(), sandbox(), test_a_background_process_does_not_survive_its_command() (+4 more)

### Community 250 - "test_private_policy.py"
Cohesion: 0.19
Nodes (16): judged(), parse_policy(), policy_for(), test_a_named_host_cannot_move_to_other_private_addresses_during_the_session(), test_a_private_address_the_issue_does_not_name_is_refused(), test_a_target_of_the_issue_may_resolve_to_any_private_form(), test_a_target_that_also_resolves_publicly_may_not_reach_private_addresses(), test_an_http_target_may_upgrade_to_https_but_not_the_reverse() (+8 more)

### Community 251 - "test_browser_image_release_workflow.py"
Cohesion: 0.15
Nodes (14): _steps(), test_checkout_does_not_keep_the_token(), test_every_third_party_action_is_pinned_to_a_full_commit_sha(), test_exactly_one_published_digest_is_required(), test_it_deploys_nothing_approves_nothing_and_writes_to_no_repository(), test_it_runs_the_existing_harness_unchanged_and_requires_linux(), test_the_evidence_is_kept_even_when_a_step_fails(), test_the_image_is_built_once_and_only_in_the_publish_job() (+6 more)

### Community 252 - "build_cost_reporter"
Cohesion: 0.13
Nodes (8): Bedrock through Floci (local only): provider `bedrock-floci`, build_cost_reporter(), Proxy, read_file(), settings(), test_a_stream_is_translated_into_bedrock_events(), test_the_proxy_url_is_loopback_so_nothing_leaves_the_machine(), test_tool_call_and_tool_result_round_trip_are_recorded_as_bedrock_floci()

### Community 253 - "worker.tf"
Cohesion: 0.16
Nodes (18): aws_iam_instance_profile.worker, aws_iam_role_policy_attachment.worker_ssm, aws_iam_role.worker, aws_s3_object.source, aws_security_group.worker, aws_vpc_security_group_egress_rule.worker, data.aws_iam_policy_document.assume_ec2, data.aws_partition.current (+10 more)

### Community 254 - "test_maven_dependency_toolchain.py"
Cohesion: 0.24
Nodes (12): decode_inputs(), FakePreparer, repo(), test_a_corrupt_blob_is_refused(), test_a_gradle_only_repository_is_refused_not_ignored(), test_a_plan_that_adds_packages_is_refused(), test_every_maven_project_takes_the_same_discovery_and_bundle_path(), test_only_poms_are_carried_and_byte_for_byte() (+4 more)

### Community 255 - "test_score.py"
Cohesion: 0.28
Nodes (14): _file_of(), parse_junit(), score_suite(), _status(), test_a_failure_and_an_error_are_recorded(), test_a_nonzero_exit_without_a_coverage_explanation_fails_the_suite(), test_a_parse_error_fails_every_junit_gate(), test_a_skip_fails_the_gate() (+6 more)

### Community 256 - "test_checkpointer.py"
Cohesion: 0.20
Nodes (9): _build(), _plan(), RecordingSaver, test_a_checkpoint_with_an_implementation_plan_round_trips_without_a_warning(), test_the_built_saver_uses_the_allow_listed_serializer_everywhere(), test_the_checkpoint_ttl_follows_acca_checkpoint_ttl_days(), test_the_local_saver_uses_the_app_session_and_the_floci_endpoint_for_s3(), test_without_an_override_s3_offload_has_no_endpoint() (+1 more)

### Community 257 - "parse_task_options"
Cohesion: 0.25
Nodes (11): parse_task_options(), TaskOptionError, checkboxes(), issue_with(), test_a_value_that_is_not_an_option_list_is_refused(), test_an_unknown_label_is_a_typed_refusal(), test_free_text_in_the_description_is_never_an_option(), test_missing_null_or_empty_is_no_option_so_no_tests() (+3 more)

### Community 258 - "._serve"
Cohesion: 0.18
Nodes (5): _close(), close_response_head(), _Flow, log(), _pipe()

### Community 259 - "Page"
Cohesion: 0.26
Nodes (14): collect_pages(), Page, _fetcher(), fetch(), test_collects_all_pages(), test_empty_first_page(), fetch(), test_exact_boundary_is_not_truncated() (+6 more)

### Community 260 - "is_test_path"
Cohesion: 0.20
Nodes (11): add(), changeset_violations(), is_test_path(), plan_violations(), TaskOptionViolation, test_java_non_test_paths(), test_java_test_paths(), test_non_test_paths() (+3 more)

### Community 261 - "ADR-010: Dynamic dependency provisioning by trusted infrastructure"
Cohesion: 0.12
Nodes (17): ADR-010: Dynamic dependency provisioning by trusted infrastructure, Alternatives, Amendment: manifest discovery (2026-12-04), Behaviour before this ADR (C2), Context, Decision, Hardening and verified behaviour (2026-11-26), Implemented form (+9 more)

### Community 262 - "floci"
Cohesion: 0.12
Nodes (16): name, name, FLOCI_SERVICES_DOCKER_NETWORK, FLOCI_SERVICES_UI_ENABLED, container_name, environment, networks, ports (+8 more)

### Community 263 - "execution/browser/__init__.py"
Cohesion: 0.15
Nodes (6): test_ordinary_paths_are_not_state_changing(), test_state_changing_paths_are_recognised_after_percent_decoding(), test_the_small_png_chunks_have_fixed_sizes_so_nothing_hides_in_them(), make(), test_a_hostile_value_stays_one_argument(), test_deny_additions_become_flag_value_pairs()

### Community 264 - "safe_prose"
Cohesion: 0.18
Nodes (11): clarification_detail(), safe_prose(), shorten(), test_a_dot_inside_a_name_is_not_a_sentence_end(), test_a_long_text_ends_after_its_last_whole_sentence(), test_a_text_that_fits_is_unchanged_apart_from_its_whitespace(), test_one_unbroken_token_is_cut_where_it_must_be(), test_other_sentence_ends_count() (+3 more)

### Community 265 - "Ctx"
Cohesion: 0.15
Nodes (5): FakePullRequests, RecordingReporter, Ctx, _refused_start(), test_a_refusal_after_the_claim_releases_the_slot()

### Community 266 - "logged_in_driver"
Cohesion: 0.16
Nodes (7): Cdp, Context, logged_in_driver(), _new_page(), _noop(), test_a_failed_storage_clear_is_a_failed_login_and_replaces_the_context(), test_a_successful_login_clears_storage_of_every_other_origin_before_the_lock_lifts()

### Community 267 - "test_settings_docs.py"
Cohesion: 0.22
Nodes (13): configuration_rows(), documented_names(), env_name(), example_blocks(), secret_names(), setting_names(), test_env_example_assigns_a_short_list_of_settings_once_each(), test_env_example_offers_the_optional_settings_commented_out() (+5 more)

### Community 268 - "Operations runbook: local commands and troubleshooting"
Cohesion: 0.12
Nodes (16): 1. Daily commands, 3. How to read a failed issue, 4. Issue attachments: skipped files and attachment failures, 5. Why the draft PR line can be empty in `run-issue`, 6. Workspace limits and the workspace reaper, 7. Agent loop: repair cycles, budgets and retries, 8. Review revisions (`/revise`, ADR-022), Commit identity (+8 more)

### Community 269 - "build_reference_tool"
Cohesion: 0.13
Nodes (5): build_reference_tool(), safe_media_type(), ReferenceFetcher, build_reference_tools(), test_a_hostile_content_type_is_replaced_and_stays_inside_the_frame()

### Community 270 - "CredentialError"
Cohesion: 0.19
Nodes (8): CredentialError, _host(), _parse(), _ports(), _text(), test_an_empty_store_resolves_nothing(), test_a_parent_directory_owned_by_someone_else_is_refused(), test_the_port_argument_defaults_to_443_and_the_host_is_still_checked()

### Community 271 - "test_an_agent_created_link_or_special_file_fails_the_attempt_closed"
Cohesion: 0.19
Nodes (7): _PlantsEntry, _Raises, test_an_agent_created_link_or_special_file_fails_the_attempt_closed(), test_the_sandbox_and_workspace_are_cleaned_when_the_agent_raises(), test_the_sandbox_and_workspace_are_cleaned_when_the_phase_is_cancelled(), _to_implementation(), _workspaces()

### Community 272 - "Architecture"
Cohesion: 0.13
Nodes (12): Architecture, Attempt states, Components, Components, Flow, Future worker deployment (proposed, not implemented), Issue attachments, Multi-repository issues and research (+4 more)

### Community 273 - "S2138: dynamic browser access (architecture)"
Cohesion: 0.13
Nodes (15): 10. Downloads and uploads, 11. Events, 12. Limitations (stated up front), 16. Security close-out (read-only browsing and denied host addresses), 18. AWS deployment notes (browser), 1. Goal and non-goals, 20. Combined Python + browser boundary review (policy changes), 2. Three execution responsibilities (+7 more)

### Community 274 - "support/models.py"
Cohesion: 0.21
Nodes (5): _attachment(), _blocks(), _model(), test_a_pdf_reaches_the_model_unsummarised_on_every_turn(), test_images_and_a_pdf_together_reach_every_turn()

### Community 275 - "esm/package.json"
Cohesion: 0.15
Nodes (11): yocto-queue, ms, q, dependencies, ms@2.1.3, yocto-queue@1.1.1, ms, name (+3 more)

### Community 277 - "ReportState"
Cohesion: 0.24
Nodes (9): ReportState, rig(), test_a_permanent_failure_is_recorded_once(), test_a_report_is_stored_before_the_post_and_settles_out_of_the_retry_index(), test_a_stale_claim_is_recovered_once_and_concurrent_claims_get_one_winner(), test_cancel_settles_only_a_pending_report(), test_requeue_refuses_a_cancelled_report(), test_requeue_sends_only_a_permanent_failure_back_to_the_retry_index() (+1 more)

### Community 278 - "._generate"
Cohesion: 0.15
Nodes (3): _bedrock_error(), _generate(), _generate()

### Community 279 - "Getting started: setup and run"
Cohesion: 0.14
Nodes (14): 10. Local POC demo on Floci, 1. Prerequisites, 2. Install and configure, 3. Local AWS (Floci), images and the webhook Lambda, 4. Jira webhook, 5. Choose repositories (no registration), 6. Run the worker, 7. Create an issue (+6 more)

### Community 280 - ".from_file"
Cohesion: 0.15
Nodes (6): _from_doc(), ModelPricing, Rates, _rates(), build_price_table(), test_the_price_file_example_in_the_doc_loads_and_replaces_the_built_in_table()

### Community 281 - "dependency_args"
Cohesion: 0.18
Nodes (5): dependency_args(), container_env(), launcher_argv(), PythonContainerToolchain, runs_pytest()

### Community 282 - "AI Code Change Agent: High-Level Design"
Cohesion: 0.15
Nodes (13): 10. Known limitations, 11. Deferred decisions (not implemented), 12. Last verified, 1. Purpose, 2. Scope, 3. System overview, 4. System context, 5. Container and runtime architecture (+5 more)

### Community 283 - "Advanced: the default is fine"
Cohesion: 0.15
Nodes (13): Advanced: the default is fine, Agent loop semantics, Budgets and limits, Common (all processes), GitHub, Jira REST, Lambda webhook intake, Model provider and Deep Agent (+5 more)

### Community 284 - "Code graph (Graphify)"
Cohesion: 0.15
Nodes (12): Changing the Graphify version, CI validation (opt-in), Code graph (Graphify), Commands, Limits, Merge conflicts, Normal use, Required check (administrators) (+4 more)

### Community 285 - "run_local"
Cohesion: 0.36
Nodes (8): CommandResult, _cases(), CommandRunner, _commands(), _ensure_work(), _pytest(), run_local(), _write_log()

### Community 286 - "RevisionStatus"
Cohesion: 0.21
Nodes (6): RevisionConflictError, can_transition(), predecessors(), RevisionStatus, end_revision_record(), revision_outcome()

### Community 287 - "Upstream"
Cohesion: 0.24
Nodes (6): start_upstream(), test_a_body_shorter_than_declared_times_out_without_a_response_or_a_hang(), test_a_second_request_pipelined_behind_a_bodyless_request_is_not_forwarded(), test_ambiguous_framing_is_answered_403_and_never_reaches_upstream(), test_bytes_after_the_declared_body_are_not_forwarded_upstream(), Upstream

### Community 288 - "test_a_failing_on_dead_hook_never_escapes"
Cohesion: 0.18
Nodes (8): test_a_failing_on_dead_hook_never_escapes(), refused(), test_a_job_that_ends_dead_runs_its_kind_on_dead_hook_once(), on_dead(), refused(), test_a_refusal_the_store_did_not_record_as_dead_runs_no_hook(), refused(), test_the_dispatcher_runs_the_hook_of_a_job_another_path_recorded_dead()

### Community 289 - "local/main.tf"
Cohesion: 0.27
Nodes (9): aws_dynamodb_table.local, aws_s3_bucket.artifacts, aws_sqs_queue.jobs, aws_sqs_queue.jobs_dlq, Terraform module: infra/terraform/local, local.dynamodb_tables, local.prefix, provider.aws (+1 more)

### Community 290 - "ts/package.json"
Cohesion: 0.20
Nodes (11): @types/node, typescript, devDependencies, @types/node@22.9.0, typescript@5.6.3, name, private, scripts (+3 more)

### Community 291 - "main"
Cohesion: 0.29
Nodes (6): main(), run(), _report(), test_a_blocked_report_exits_1(), test_acceptance_without_a_command_exits_2(), test_local_exits_0_only_for_technical_approval()

### Community 292 - "tests/conftest.py"
Cohesion: 0.24
Nodes (6): _isolated_cwd(), _no_real_github_or_jira(), guarded(), guarded_async(), _refuse_vendors(), settings()

### Community 294 - "test_e2e_support.py"
Cohesion: 0.26
Nodes (5): _docker(), ready(), test_a_live_sandbox_is_a_skip_with_a_reason(), test_everything_ready_means_no_skip(), test_missing_prerequisites_are_skips_with_a_reason()

### Community 296 - "test_issue_targets.py"
Cohesion: 0.29
Nodes (8): story(), test_a_documentation_link_in_the_environment_field_is_not_a_target(), test_a_url_in_the_environment_field_is_a_target(), test_an_ordinary_international_name_is_still_accepted(), test_every_issue_type_keeps_its_environment_field(), test_targets_of_both_fields_are_merged_and_deduplicated(), test_the_session_is_opened_for_exactly_the_issues_targets(), urls()

### Community 297 - "AI Code Change Agent"
Cohesion: 0.18
Nodes (11): AI Code Change Agent, Documentation, End-to-end flow, Features, Not built yet, Opt-in and opt-out, Pending testing, Quick start (+3 more)

### Community 298 - "Browser"
Cohesion: 0.18
Nodes (3): Browser, test_a_closed_guard_session_marks_the_runner_crashed(), test_the_guard_is_enabled_for_every_request_before_any_page_opens()

### Community 299 - "Automated Jira-to-draft-PR pipeline"
Cohesion: 0.20
Nodes (10): Automated Jira-to-draft-PR pipeline, Automatic policy gates, Configuration (production-like), Failure, retry and idempotency, Flow, Jira reporting, LLM cost, Onboarding a repository (no registration, no redeploy) (+2 more)

### Community 300 - "Docker debugging"
Cohesion: 0.20
Nodes (10): AWS CLI against Floci (read-only checks), Compose: status and logs, ctop (live resource use), dive (image layers), Docker debugging, Floci web console, lazydocker (terminal UI), Sandboxes and other worker containers: safe filters (+2 more)

### Community 301 - "GitHub setup (personal access token)"
Cohesion: 0.20
Nodes (10): Classic tokens, Create the token, Diagnosing GitHub permission errors, GitHub setup (personal access token), Give it to the worker, How the platform uses the token, Limitations, Live authorisation (how a repository becomes allowed) (+2 more)

### Community 302 - "images"
Cohesion: 0.20
Nodes (9): defaultDockerImage, images, architecture, creationDate, description, dockerImage, guestRuntime, imageId (+1 more)

### Community 303 - "DeliveryPublishers"
Cohesion: 0.24
Nodes (3): DeliveryPublisher, DeliveryPublishers, publishers()

### Community 304 - "cjs/package.json"
Cohesion: 0.22
Nodes (9): dependencies, ms@2.1.3, ms, main, name, private, scripts, lint (+1 more)

### Community 307 - "test_java_command_policy.py"
Cohesion: 0.36
Nodes (7): check(), test_a_java_command_cannot_use_the_network(), test_everything_else_is_refused(), test_other_toolchains_do_not_allow_maven(), test_the_allowed_java_commands(), test_the_java_toolchain_does_not_allow_other_commands(), test_the_kind_must_match_the_rule()

### Community 308 - "test_plan_test_paths.py"
Cohesion: 0.42
Nodes (7): _plan(), _scope(), test_kan57_shape_passes_plan_scope_and_completion(), test_other_layouts(), test_plan_test_path(), test_unnamed_file_and_delete_still_rejected(), test_unusable_entries_allow_nothing()

### Community 309 - "Dynamic dependency provisioning"
Cohesion: 0.22
Nodes (9): Container lifecycle, Dynamic dependency provisioning, Failure codes, Flow, Opaque manifests, Packages that cannot be obtained, Supply chain, When it runs (+1 more)

### Community 310 - "Java execution (Maven only, JDK 21)"
Cohesion: 0.22
Nodes (9): Command selection (deterministic, nothing invented), Deferred and known limits, Dependencies: an offline repository bundle, no lockfile, Image (JDK 21, Maven 3.9.16), Java execution (Maven only, JDK 21), Release and acceptance, Scope, Security (+1 more)

### Community 311 - "Node.js execution (JavaScript and TypeScript, npm only)"
Cohesion: 0.22
Nodes (9): Acceptance, Command selection (deterministic, nothing invented), Deferred and known limits, Image (Node 24), Node.js execution (JavaScript and TypeScript, npm only), Scope, Security, Tests: always NOT RUN (+1 more)

### Community 312 - "Python execution and documentation research"
Cohesion: 0.22
Nodes (9): A repository that is already red (baseline attribution), Allowed commands, Dependency preparation (ADR-010), Documentation research (harness side), Execution image, Pytest plugins and validation outcomes, Python execution and documentation research, Sandbox (+1 more)

### Community 313 - "Jira webhook setup"
Cohesion: 0.22
Nodes (9): Jira webhook setup, Local POC demo on Floci, Reporting (optional), Repository declaration in the Summary, Request contract, Responses and duplicate behaviour, Review revisions (`/revise`), Task option: Add tests (optional) (+1 more)

### Community 314 - "scripts/package.json"
Cohesion: 0.28
Nodes (8): bufferutil, esbuild, dependencies, bufferutil@4.0.8, esbuild@0.24.0, name, private, version

### Community 316 - "compilerOptions"
Cohesion: 0.22
Nodes (8): compilerOptions, module, noEmit, skipLibCheck, strict, target, types, include

### Community 317 - "_snap"
Cohesion: 0.28
Nodes (7): _snap(), test_monitor_prints_changes_and_stops_at_a_terminal_state(), no_sleep(), test_monitor_stops_at_the_timeout_and_on_a_refused_intake(), blocked(), planning(), monitor()

### Community 318 - "Deploy ACCA"
Cohesion: 0.25
Nodes (8): 1. Test the whole stack locally on Floci, 2. What you need for AWS, 3. Apply, 4. Set the secrets, 5. Check, 6. Update and destroy, A real run on the local instance (optional; calls Jira, GitHub and a paid model), Deploy ACCA

### Community 319 - "How the project works (end to end)"
Cohesion: 0.25
Nodes (8): Components, How the project works (end to end), Local run from a fresh clone, Multi-repository issue, Optional: investigate a website the issue names, Safety in one place, Single-repository issue, Where to go next

### Community 321 - "AttemptGetter"
Cohesion: 0.25
Nodes (3): AttemptGetter, AttemptStatusReader, Clock

### Community 322 - "build_attachment_collector"
Cohesion: 0.39
Nodes (5): build_attachment_collector(), _settings(), test_an_unknown_allowed_type_is_a_configuration_error(), test_disabled_or_without_jira_rest_there_is_no_collector(), test_limits_come_from_settings_and_never_exceed_the_artifact_limit()

### Community 326 - "_run"
Cohesion: 0.36
Nodes (5): _plan(), _run(), test_a_plan_test_path_under_an_opaque_entry_fails_before_any_agent_work(), test_a_plan_touching_an_opaque_path_fails_before_any_agent_work(), test_a_repository_with_opaque_entries_is_worked_on_and_reaches_final_approval()

### Community 327 - "sitecustomize.py"
Cohesion: 0.33
Nodes (3): _exact(), wrapper(), _has_exact_case()

### Community 330 - "test_both_phases_receive_the_validated_attachments_downloaded_once"
Cohesion: 0.33
Nodes (3): _record(), test_both_phases_receive_the_validated_attachments_downloaded_once(), test_without_a_collector_the_story_is_text_only_as_before()

### Community 332 - "AWS deployment readiness"
Cohesion: 0.33
Nodes (6): 1. What is proven locally, 2. Service-to-component map, 3. What a real deployment still needs (needs approval), 4. Floci gaps to remember, AWS deployment readiness, Cost (summary)

### Community 333 - "floci"
Cohesion: 0.33
Nodes (5): FLOCI_SERVICES_EC2_IMAGE_CATALOG_PATH, environment, volumes, services, floci

### Community 335 - "test_a_job_claimed_after_stop_is_given_back_with_its_attempt"
Cohesion: 0.33
Nodes (3): test_a_job_claimed_after_stop_is_given_back_with_its_attempt(), claim(), claim()

### Community 336 - "11. State machines"
Cohesion: 0.40
Nodes (5): 11.1 Request lifecycle, 11.2 Job lifecycle (`JobStatus`), 11.3 Attempt lifecycle (`AttemptStatus`), 11.4 Durable Jira report lifecycle (`ReportState`), 11. State machines

### Community 337 - "ADR-012: LLM usage and cost ledger"
Cohesion: 0.40
Nodes (4): ADR-012: LLM usage and cost ledger, Consequences, Context, Decision

### Community 338 - "ADR-014: Floci as the local AWS emulator"
Cohesion: 0.40
Nodes (5): ADR-014: Floci as the local AWS emulator, Consequences, Context, Decision, Rejected alternatives

### Community 339 - "ADR-016: Native Lambda webhook ingress behind an API Gateway HTTP API"
Cohesion: 0.40
Nodes (5): ADR-016: Native Lambda webhook ingress behind an API Gateway HTTP API, Consequences, Context, Decision, Rejected alternatives

### Community 340 - "ADR-017: Jira Story attachments as multimodal agent input"
Cohesion: 0.40
Nodes (5): ADR-017: Jira Story attachments as multimodal agent input, Alternatives rejected, Consequences, Context, Decision

### Community 341 - "ADR-021: Owner-scoped credentials and Jira-field-authoritative repository selection"
Cohesion: 0.40
Nodes (5): ADR-021: Owner-scoped credentials and Jira-field-authoritative repository selection, Consequences, Context, Decision, GitHub App (future, out of scope)

### Community 342 - "ADR-023: The Jira Summary's keywords select repositories through a mapping table"
Cohesion: 0.40
Nodes (5): ADR-023: The Jira Summary's keywords select repositories through a mapping table, Consequences, Context, Decision, Relation to ADR-020

### Community 343 - "ADR-024: Platform-owned test result capture"
Cohesion: 0.40
Nodes (4): ADR-024: Platform-owned test result capture, Consequences, Context, Threat model and what stays open

### Community 344 - "retry_delay_seconds"
Cohesion: 0.40
Nodes (3): backoff_seconds(), retry_delay_seconds(), test_backoff_is_exponential_and_capped()

### Community 346 - "test_a_handler_that_swallows_the_shutdown_cancel_is_never_completed"
Cohesion: 0.40
Nodes (3): test_a_handler_that_finishes_after_a_heartbeat_timeout_is_not_completed(), test_a_handler_that_swallows_the_shutdown_cancel_is_never_completed(), stubborn()

### Community 347 - "test_an_attempt_started_by_the_other_run_meanwhile_is_adopted"
Cohesion: 0.40
Nodes (4): start_attempt(), test_a_job_that_dies_between_claim_and_attempt_releases_the_slot(), test_an_attempt_started_by_the_other_run_meanwhile_is_adopted(), start_attempt()

### Community 348 - "reference_sources.yaml"
Cohesion: 0.50
Nodes (3): allowed_hosts, secondary_hosts, version

### Community 350 - "Architecture documentation"
Cohesion: 0.50
Nodes (4): Architecture documentation, Diagrams, Last verified, Regenerating the diagrams

### Community 351 - "ADR-013-multi-repository-fan-out.md"
Cohesion: 0.50
Nodes (3): ADR-013: Multi-repository Stories by parent/child fan-out, Decision, Rejected alternatives

### Community 352 - "ADR-018: Host-bound browser credentials, a single login POST, screenshots the model can see, browser evidence"
Cohesion: 0.50
Nodes (4): ADR-018: Host-bound browser credentials, a single login POST, screenshots the model can see, browser evidence, Consequences, Context, Decision

### Community 353 - "ADR-019: Live PAT repository resolution"
Cohesion: 0.50
Nodes (4): ADR-019: Live PAT repository resolution, Consequences, Context, Decision

### Community 354 - "ADR-022: Same-PR review revisions triggered by a Jira comment"
Cohesion: 0.50
Nodes (4): ADR-022: Same-PR review revisions triggered by a Jira comment, Consequences, Context, Decision

### Community 357 - "ADR-020: Repository registry removed"
Cohesion: 0.67
Nodes (3): ADR-020: Repository registry removed, Consequences, Context

## Knowledge Gaps
- **17 isolated node(s):** `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_DEFAULT_REGION`, `AWS_REGION`, `AWS_CONFIG_FILE` (+12 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 4462 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **105 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Settings` connect `Settings` to `test_checkpointer.py`, `typing`, `change_store.py`, `orchestration/intake.py`, `test_lambda_handler.py`, `ArtifactScope`, `test_slice4_config.py`, `build_reference_tool`, `docker/dependencies.py`, `Table`, `test_cli_dynamo.py`, `test_coding_agent.py`, `attachments.py`, `json`, `test_portable_paths.py`, `receive.py`, `RepositorySelectionError`, `.from_file`, `dynamo.py`, `Outcome`, `pytest`, `run_local`, `execution_adapters`, `Coordinator`, `test_resolver_tls.py`, `tests/conftest.py`, `deploy_webhook_lambda_floci.py`, `GitHub setup (personal access token)`, `worker_app`, `test_model_fallback.py`, `config.py`, `test_checkpointer_dynamo.py`, `test_errors.py`, `test_browser_e2e_offline.py`, `test_agent_integration.py`, `test_operations.py`, `CliStores`, `Any`, `test_settings_docs.py`, `build_attachment_collector`, `DestinationPolicy`, `floci_settings`, `GateStatus`, `test_the_whole_pipeline_survives_a_crash_a_lost_message_and_a_large_checkpoint`, `require_execution_image`, `test_pipeline.py`, `test_run_issue.py`, `test_closeout_regressions.py`, `rig`, `test_safety.py`, `GitHubTokenAuth`, `uuid`, `test_java_image.py`, `test_execution_adapters.py`, `test_maven_dependency_preparer.py`, `AI Code Change Agent: Low-Level Design`, `ConfigurationError`, `test_node_image.py`, `test_jira_webhook_simulator.py`, `test_llm_provider.py`, `test_verify_cli.py`, `test_reference_hosts.py`, `test_branch_format.py`, `env_contract.py`, `test_browser_release.py`, `local_status.py`, `pipeline.py`, `test_pipeline_floci.py`, `test_private_policy.py`, `build_cost_reporter`?**
  _High betweenness centrality (0.024) - this node is a cross-community bridge._
- **Are the 206 inferred relationships involving `Settings` (e.g. with `2.3 Configuration loading` and `Configuration (environment contract)`) actually correct?**
  _`Settings` has 206 INFERRED edges - model-reasoned connections that need verification._
- **What connects `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_DEFAULT_REGION` to the rest of the system?**
  _17 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `workspaces/models.py` be split into smaller, more focused modules?**
  _Cohesion score 0.014354609929078015 - nodes in this community are weakly interconnected._
- **Why does `CodeChangeSteps` connect `CodeChangeAttempt` to `workspaces/models.py`, `typing`, `DependencyPolicyError`, `parse_task_options`, `test_multirepo.py`, `CheckKind`, `CodeChangeService`, `MemoryChanges`, `JobRetryableError`, `ArtifactScope`, `docker/dependencies.py`, `CheckStatus`, `Decision`, `test_login_adapter.py`, `RevisionStatus`, `BaselineError`, `Coordinator`, `Rig`, `publisher.py`, `DependencyFailureCode`, `make_rig`, `test_blocked_validation.py`, `worker_app`, `ArtifactKind`, `test_delivery_evidence.py`, `AttemptStatus`, `StoryAttachment`, `ValidationReport`, `test_dead_jobs.py`, `StoryContext`, `test_publisher_revision.py`, `floci_settings`, `test_both_phases_receive_the_validated_attachments_downloaded_once`, `workspaces/errors.py`, `test_repair_cycles.py`, `StepResult`, `ApprovalGate`, `test_node_profile.py`, `test_stored_target.py`, `delivered`, `ImplementationPlan`, `test_branch_format.py`?**
  _High betweenness centrality (0.015) - this node is a cross-community bridge._
- **Are the 16 inferred relationships involving `Table` (e.g. with `DynamoChangeUnitOfWork` and `DynamoJiraReportStore`) actually correct?**
  _`Table` has 16 INFERRED edges - model-reasoned connections that need verification._
- **Should `typing` be split into smaller, more focused modules?**
  _Cohesion score 0.01986804062569501 - nodes in this community are weakly interconnected._