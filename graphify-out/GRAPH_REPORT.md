# Graph Report - ai-code-change-agent

## Corpus Check
- 788 files · ~727,624 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 25 file(s) not represented in the graph (top: (none) 14, .tftpl 3, .example 2)

## Summary
- 16202 nodes · 54993 edges · 435 communities (339 shown, 96 thin omitted)
- Extraction: 84% EXTRACTED · 16% INFERRED · 0% AMBIGUOUS · INFERRED: 8929 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- workspaces/models.py
- Coordinator
- CodeChangeService
- typing
- manifests.py
- CodeChangeAttempt
- test_coding_agent.py
- steps.py
- test_multirepo.py
- json
- keys.py
- Job
- DependencyPolicyError
- test_lambda_handler.py
- CheckKind
- CheckStatus
- change_store.py
- ArtifactKind
- receive.py
- agent.py
- ProcessResult
- S3ArtifactStore
- httpx
- ListBaseline
- DynamoWebhookRepository
- subprocess
- FileChange
- test_pipeline_floci.py
- composition.py
- deploy_webhook_lambda_floci.py
- coordinator.py
- ChangeOp
- make_rig
- BaselineError
- revision.py
- MemoryChanges
- publisher.py
- test_linux_sandbox_acceptance_script.py
- LocalFilesystemArtifactStore
- test_workspace_limits.py
- test_dependency_preparer.py
- test_run_issue.py
- DockerWorkspaceRuntime
- test_credentials.py
- attachments.py
- test_login_adapter.py
- test_session.py
- GitHubTokenAuth
- test_result_capture_docker.py
- MetadataVerifier
- ReferenceRefusedError
- PlaywrightDriver
- Rig
- test_baseline_reader.py
- run_issue.py
- test_browser_e2e_local.py
- ParentStatus
- Settings
- attachment_files.py
- lambda_handler.py
- test_token.py
- test_revision_slots.py
- test_operations.py
- CommandRecord
- test_workflow.py
- ArtifactMeta
- DynamoSqsJobQueue
- publish_rig
- worker_app
- RepositoryProfile
- AttemptStatus
- StoryContext
- test_slice5_security_fixes.py
- usage_store.py
- config.py
- test_node_dependency_bundle_docker.py
- workflow.py
- Any
- test_java_image_release_workflow.py
- delivered
- ChangeConflictError
- JobQueue
- uuid
- DockerSandbox
- test_execution_adapters.py
- ArtifactScope
- node_project.py
- test_source_coverage.py
- test_tool_trace.py
- test_lambda_package.py
- StepResult
- BrowserSession
- test_aws_terraform.py
- test_dependency_inventory.py
- jira/errors.py
- pytest
- browser/test_evidence.py
- test_java_dependency_bundle_docker.py
- driver
- operations.py
- test_proxy_ready_gate.py
- test_browser_e2e_offline.py
- test_linux_sandbox_acceptance.py
- test_pytest_env.py
- targets.py
- test_java_image.py
- test_maven_dependency_preparer.py
- dynamodb/errors.py
- 2.2 Worker (`worker_app`, `composition.py:517-664`)
- usage.py
- test_result_capture.py
- argparse
- test_intake_resolution.py
- test_node_image.py
- read_file
- test_review_fixes.py
- test_dependency_selection.py
- env_contract.py
- test_workspace_reaper_dynamo.py
- test_reference_hosts.py
- test_queue_stubbed.py
- test_java_rules.py
- ImplementationReport
- CodeChangeRequest
- test_result_capture_fix_wave2.py
- DurableJiraReporter
- fake_github.py
- aws_lambda_function.webhook
- test_workspace_reaper.py
- make_client
- test_revision_dynamo.py
- test_llm_provider.py
- run_launcher
- org.junit.jupiter.api.Test
- cli/mappings.py
- test_delivery_and_report_retry.py
- FakeDriver
- FakeGitHub
- test_reference_search.py
- CredentialStore
- _Scanner
- PriceTable
- test_proxy.py
- Architecture decisions (owner-approved 2026-11-25)
- test_transient_step_errors.py
- test_maven_project.py
- test_execution_image.py
- test_makefile.py
- safety.py
- test_docker_workspace.py
- test_delivery_eligibility.py
- test_resolver_tls_docker.py
- map_issue
- release_manifest.py
- require_execution_image
- test_portable_paths.py
- test_branch_format.py
- test_change_store_dynamo.py
- SandboxLimits
- ConfigurationError
- browser_tools.py
- test_costs.py
- test_execution_release_candidate.py
- unit/test_composition.py
- test_commit_subject.py
- aws/outputs.tf
- test_jira_webhook_simulator.py
- CommentJira
- test_dependency_bundle_docker.py
- test_resolver_tls.py
- json_response
- test_closeout_regressions.py
- test_workflow_browser.py
- test_settings.py
- test_slice4_config.py
- RepositorySelectionError
- test_browser_release.py
- FakeContext
- test_graphify_hook.py
- browser/runner.py
- score.py
- result_frames.py
- test_pipeline.py
- test_model_fallback.py
- test_checkpointer_dynamo.py
- execution_references.py
- acca_pytest_launcher.py
- test_env_scripts.py
- graphify-validation.yml
- test_local_status.py
- jira/models.py
- test_release_enforcement.py
- test_delivery_without_tests.py
- test_java_coverage.py
- environment
- test_agent_integration.py
- test_release_manifest.py
- test_agent_tools.py
- test_jira_architecture.py
- browser-image-release.yml
- node-image-release.yml
- GateStatus
- Duplex
- test_floci_bootstrap_resources.py
- test_repair_cycles.py
- model.py
- test_story_and_reporting.py
- test_private_policy.py
- pipeline.py
- tools.py
- main.py
- logged_in_driver
- ResolverEgress
- verify_run
- WorkspaceHandle
- JiraOutcomeReporter
- aws/variables.tf
- test_teardown_shield.py
- _env.sh
- test_node_checks_docker.py
- test_paths_fs_policy.py
- test_verify_cli.py
- MemoryReportStore
- Page
- test_stored_target.py
- Multi-repository issues
- jira.py
- ._facts
- test_report_attachment_section.py
- safe_prose
- test_workspace_limits_docker.py
- test_architecture.py
- test_node_image_release_workflow.py
- test_execution_references.py
- support/revisions.py
- Local end-to-end run: one real Jira issue, one command
- doctor.py
- test_bedrock_proxy.py
- test_jira_attachments.py
- run
- checkpointer.py
- test_checkpointer.py
- test_execution_image_release_workflow.py
- worker.tf
- check_execution_image.py
- browser_for_phase
- test_jira_report_dynamo.py
- .check
- map_keywords
- to_rich_text
- test_browser_login_redirect_docker.py
- Advanced: the default is fine
- publish
- publish
- acceptance/report.py
- test_issue_targets.py
- parse_task_options
- BrowserSessionError
- ._serve
- test_command_policy.py
- DynamoDB data model, job model and checkpointer
- with
- with
- with
- with
- floci
- Result
- test_settings_docs.py
- ADR-010: Dynamic dependency provisioning by trusted infrastructure
- build_cost_reporter
- Operations runbook: local commands and troubleshooting
- S2138: dynamic browser access (architecture)
- linux-sandbox-acceptance.yml
- aws/__init__.py
- Any
- JobRetryableError
- Getting started: setup and run
- steps
- esm/package.json
- _write
- test_node_lock.py
- test_usage_items.py
- ._generate
- ADLC: High-Level Design
- capacity.py
- good_capture
- Code graph (Graphify)
- test_default_on.py
- local/main.tf
- ts/package.json
- adf.py
- tests/conftest.py
- test_e2e_support.py
- test_mappings_cli.py
- test_manifest_generated_output.py
- base64
- Docker debugging
- execution-image-release.yml
- java-image-release.yml
- ADLC
- build_delivery_publishers
- egress_proxy.py
- test_workflow_attachments.py
- GitHub setup (personal access token)
- images
- build_attachment_collector
- LoginAttempts
- cjs/package.json
- TraceRecorder
- test_opaque_entries.py
- test_java_command_policy.py
- _snap
- Architecture
- Automated Jira-to-draft-PR pipeline
- Java execution (Maven only, JDK 21)
- Node.js execution (JavaScript and TypeScript, npm only)
- Python execution and documentation research
- Jira webhook setup
- scripts/package.json
- docker/__init__.py
- compilerOptions
- Deploy ACCA
- Dynamic dependency provisioning
- How the project works (end to end)
- execution/browser/__init__.py
- JavaContainerToolchain
- NodeContainerToolchain
- e2e_ready
- _Port
- test_a_timeout_is_failed_and_its_container_removed
- Handler
- test_a_validation_command_over_the_entry_cap_fails_without_a_repair
- AWS deployment readiness
- ADR-015: DynamoDB, SQS and S3 as the application's persistence
- floci
- .handle
- MultiHub
- test_check_image_present_reads_the_result_protocol_label
- ADR-012: LLM usage and cost ledger
- ADR-014: Floci as the local AWS emulator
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
- Tracker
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

## Communities (435 total, 96 thin omitted)

### Community 0 - "workspaces/models.py"
Cohesion: 0.01
Nodes (183): 7.4.5 Platform test result capture, 7.8 Execution adapters, CommandBlockedError, ProtectedPathError, WorkspaceError, WorkspaceExistsError, WorkspaceNotFoundError, ApprovedCommand (+175 more)

### Community 1 - "Coordinator"
Cohesion: 0.03
Nodes (70): 5.6 Job kinds, Decision, check_repositories(), RepositoryAccess, JobFailedError, Coordinator, ReportRetryableError, ResolutionRetryableError (+62 more)

### Community 2 - "CodeChangeService"
Cohesion: 0.03
Nodes (68): ChangeUnitOfWork, CodeChangeService, retry_concurrent(), wrapper(), retry_delay(), RetryingService, actor_allowed(), _approval_payload() (+60 more)

### Community 3 - "typing"
Cohesion: 0.03
Nodes (39): _exact(), wrapper(), _has_exact_case(), _LeaseLost, _ShutdownCancelled, GeneratedOutput, bind_log_context(), bound_log_context() (+31 more)

### Community 4 - "manifests.py"
Cohesion: 0.03
Nodes (94): canonical_json(), inventory_summary(), compact_inventory(), DirEntry, failed_inventory(), InventoryNotice, InventoryReader, load_ini() (+86 more)

### Community 5 - "CodeChangeAttempt"
Cohesion: 0.03
Nodes (48): Tests are opt-in (2026-12-11, replaces the 2026-12-09 task options), 6.2 Steps (`orchestration/steps.py`), When it runs, MultiRepoBrief, load_verified(), sha256_hex(), store_model(), StoredArtifact (+40 more)

### Community 6 - "test_coding_agent.py"
Cohesion: 0.04
Nodes (87): Revision slots (2026-12-08), Review revisions (ADR-022), main(), AgentRunError, CodingAgent, _is_bad_request(), _log_attachments_sent(), request_size() (+79 more)

### Community 7 - "steps.py"
Cohesion: 0.02
Nodes (90): 2. Failure: `validation_failed` with `plan_scope: outside the approved plan: <test file>`, _as_list(), PlannedChange, _requirements(), find_secrets(), redact_text(), SecretFinding, storable_text() (+82 more)

### Community 8 - "test_multirepo.py"
Cohesion: 0.04
Nodes (103): MultiRepoBlockedError, Child, ChildStatus, ReportState, CommentResult, test_children_resumed_after_their_gates_finish_the_parent_once(), handler(), declare() (+95 more)

### Community 9 - "json"
Cohesion: 0.03
Nodes (87): JobStatus, _system_random(), Table, resources(), _docker(), docker_ready(), pytest_collection_modifyitems(), acli() (+79 more)

### Community 10 - "keys.py"
Cohesion: 0.04
Nodes (69): 4.1 Tables, 4.2 Index usage, 4.3 Entities and key patterns, 4.4 Conditional writes, `row_version` and transactions, 4.5 Idempotency guards, 4.6 Transactional outbox, 4.7 Checkpoints and S3 offload, 4.8 TTL and retention (+61 more)

### Community 11 - "Job"
Cohesion: 0.04
Nodes (69): Job, Worker, BeatScriptQueue, _dead(), FlakyQueue, HangingBeatQueue, job(), MemoryQueue (+61 more)

### Community 12 - "DependencyPolicyError"
Cohesion: 0.04
Nodes (27): project_digest(), DependencyBundle, LockedPackage, MavenProjectFiles, _reap_dependency_orphans(), DependencyPolicyError, DependencyRequest, corporate_ca_certificates() (+19 more)

### Community 13 - "test_lambda_handler.py"
Cohesion: 0.06
Nodes (96): Outcome, PersistenceError, RejectionCode, reset(), WebhookHandler, test_a_signed_webhook_is_one_dynamodb_transaction(), failing_heartbeat(), http_api_event() (+88 more)

### Community 14 - "CheckKind"
Cohesion: 0.04
Nodes (73): ValidationToolchain, _default_toolchains(), _no_adapter(), _Run, _skipped(), _unasked(), ValidationEngine, ValidationInput (+65 more)

### Community 15 - "CheckStatus"
Cohesion: 0.06
Nodes (93): Dependencies: `npm ci --ignore-scripts`, never in the sandbox, TreeEntry, _tree(), _read_reports(), CheckStatus, Decision, class_source_path(), ClassCounts (+85 more)

### Community 16 - "change_store.py"
Cohesion: 0.04
Nodes (40): _approval(), _attempt(), DynamoChangeStore, DynamoChangeUnitOfWork, _encode_target(), _listing(), _opt_int(), _opt_str() (+32 more)

### Community 17 - "ArtifactKind"
Cohesion: 0.05
Nodes (72): ArtifactKind, ArtifactService, AttachmentBundle, AttachmentCollector, EvidenceStoreError, JiraAttachment, artifacts(), _blob_key() (+64 more)

### Community 18 - "receive.py"
Cohesion: 0.04
Nodes (68): 2.1 Webhook Lambda (`ingress`), 3.1 Webhook verification (Lambda), adf_text(), _Comment, comment_content_sha256(), comment_event(), _CommentAuthor, CommentEvent (+60 more)

### Community 19 - "agent.py"
Cohesion: 0.03
Nodes (43): _is_request_too_large(), _part_size(), request_bytes(), _single_agent_profile(), task_message(), StoryAttachmentNote, count_tokens(), media_block() (+35 more)

### Community 20 - "ProcessResult"
Cohesion: 0.05
Nodes (83): ProcessResult, honest_response(), _launcher(), launcher_module(), work_tree_edited(), fill(), stubborn(), test_a_validation_command_growing_past_the_limit_is_killed_by_name() (+75 more)

### Community 21 - "S3ArtifactStore"
Cohesion: 0.04
Nodes (43): ArtifactIntegrityError, _mapped(), S3ArtifactStore, S3StorageError, _error_code(), list_keys(), put_if_absent(), read_bounded() (+35 more)

### Community 22 - "httpx"
Cohesion: 0.04
Nodes (61): _Budget, classify(), gate_key(), GitHubRateLimitedError, GitHubRequestBudgetError, http_date_epoch(), _int_header(), RateLimit (+53 more)

### Community 23 - "ListBaseline"
Cohesion: 0.05
Nodes (75): WorkspaceStatus, ContainerLimits, baseline(), baseline(), created(), ListBaseline, make_runtime(), spec() (+67 more)

### Community 24 - "DynamoWebhookRepository"
Cohesion: 0.05
Nodes (55): 3.2 Dedupe and enqueue (one transaction), 3. Jira intake, DeliveryIdReused, ReceivedDelivery, encode_epoch_seconds(), new_job(), NewJob, _comment_taken() (+47 more)

### Community 25 - "subprocess"
Cohesion: 0.04
Nodes (66): docker(), main(), default_run(), docker_ready(), check_image_present(), _image_missing(), _docker(), docker_ready() (+58 more)

### Community 26 - "FileChange"
Cohesion: 0.09
Nodes (82): FileChange, FakeRunner, _answer(), test_a_base_run_without_a_verdict_is_blocked_never_passed_or_failed(), test_a_base_tree_that_cannot_be_restored_is_blocked(), broken(), test_a_green_script_never_runs_on_the_base(), test_a_reset_that_leaves_the_tree_different_from_the_base_is_blocked_not_run() (+74 more)

### Community 27 - "test_pipeline_floci.py"
Cohesion: 0.04
Nodes (57): docker(), _empty_bucket(), pytest_collection_modifyitems(), Resources, skip_reason(), KillOnFirstCall, main(), all_s3_objects() (+49 more)

### Community 28 - "composition.py"
Cohesion: 0.04
Nodes (45): Execution adapters (2026-12-09), Node.js adapter (2026-12-12), DependencyPreparer, PythonDependencyToolchain, DependencyToolchain, JobLeaseReader, build_dependency_preparer(), build_node_dependency_toolchain() (+37 more)

### Community 29 - "deploy_webhook_lambda_floci.py"
Cohesion: 0.04
Nodes (54): _code(), delete(), deploy(), DeployError, Deployment, _ensure_api(), _ensure_function(), _ensure_role() (+46 more)

### Community 30 - "coordinator.py"
Cohesion: 0.03
Nodes (40): 3.3 Intake job (`code_change.intake`), 3.4 Repository resolution (live, PAT-authorised; no model), _blocked_report(), ChildContext, parent_report_id(), UpstreamContract, ContractDoc, named_reference() (+32 more)

### Community 31 - "ChangeOp"
Cohesion: 0.05
Nodes (80): output_prefixes(), ChangeOp, classify(), changed_paths(), changeset(), expected_manifest(), without_generated_output(), ChangesetDocument (+72 more)

### Community 32 - "make_rig"
Cohesion: 0.06
Nodes (56): ImplementationPlan, DeliveryOutcome, complete_plan_scope(), FakeSandbox, FakeSandboxes, make_rig(), _container(), durable() (+48 more)

### Community 33 - "BaselineError"
Cohesion: 0.06
Nodes (29): BaselineReaders, OpaqueEntry, ProviderRepository, RepositoryBaselineReader, VerifiedBaseline, BaselineError, BaselineFile, BaselineSource (+21 more)

### Community 34 - "revision.py"
Cohesion: 0.05
Nodes (20): 6.2.1 Review revision job (`code_change.revise`, ADR-022), CommentReader, PullRequestReader, RevisionConflictError, RevisionStore, can_transition(), newest_delivered(), predecessors() (+12 more)

### Community 35 - "MemoryChanges"
Cohesion: 0.05
Nodes (44): AttemptRecovery, _uuid(), MemoryChanges, MemoryChangeUow, assigned(), LosingRaces, lost(), Sleeps (+36 more)

### Community 36 - "publisher.py"
Cohesion: 0.06
Nodes (34): DeliveryError, WorkflowError, opaque_conflict(), opaque_reason(), DeliveryReceipt, DeliveryRequest, DeliveryStep, PullRequestState (+26 more)

### Community 37 - "test_linux_sandbox_acceptance_script.py"
Cohesion: 0.06
Nodes (61): _docker(), engine_facts(), fingerprint(), genuineness_reasons(), image_identity(), main(), _options(), Profile (+53 more)

### Community 38 - "LocalFilesystemArtifactStore"
Cohesion: 0.05
Nodes (33): ArtifactError, ArtifactNotFoundError, ArtifactRedactionError, ArtifactStorageError, ArtifactTooLargeError, prepare_for_storage(), AttachmentInput, decode_meta() (+25 more)

### Community 39 - "test_workspace_limits.py"
Cohesion: 0.05
Nodes (45): evaluate(), measure(), WorkspaceMonitor, WorkspaceQuota, TreeUsage, _open_fds(), _sandbox(), _swap_on_open() (+37 more)

### Community 40 - "test_dependency_preparer.py"
Cohesion: 0.07
Nodes (55): PublishedVerifier, StaticEgress, test_every_dependency_container_shares_the_limits_including_the_ca_reader(), test_resolver_and_installer_carry_cpu_nofile_and_fsize_limits(), test_the_dependency_containers_run_by_the_image_id_they_were_keyed_under(), test_the_installer_may_write_files_larger_than_the_wheel_download_cap(), value_after(), FakeDocker (+47 more)

### Community 41 - "test_run_issue.py"
Cohesion: 0.07
Nodes (47): attachment_preview(), check_environment(), preflight(), ProviderRepositoryState, RepositoryAccessError, _NoToken, test_run_issue_preflight_prints_the_live_fix_without_registering(), _adf() (+39 more)

### Community 42 - "DockerWorkspaceRuntime"
Cohesion: 0.05
Nodes (19): Clock, decide(), Evidence, OwnershipReader, OwnerState, quarantine_removable(), ReapDecision, ReapPolicy (+11 more)

### Community 43 - "test_credentials.py"
Cohesion: 0.08
Nodes (65): CredentialError, _host(), load_credentials(), _parse(), _ports(), _text(), valid_host_name(), code_of() (+57 more)

### Community 44 - "attachments.py"
Cohesion: 0.05
Nodes (51): media_tokens(), _note(), Budget, Candidate, check_content(), check_metadata(), context_budget_reason(), _dictionary_top_level() (+43 more)

### Community 45 - "test_login_adapter.py"
Cohesion: 0.07
Nodes (63): BrowserEvidenceContext, BrowserToolError, b64(), BrokenArtifacts, corrupted(), FakeSession, new_scope(), opened() (+55 more)

### Community 46 - "test_session.py"
Cohesion: 0.07
Nodes (61): BrowserLimits, test_a_network_listing_failure_fails_the_session_closed(), test_deeply_nested_runner_output_is_an_invalid_response_not_a_crash(), test_every_docker_network_gateway_and_the_owner_cidrs_reach_the_proxy(), test_more_than_the_inspect_chunk_of_networks_is_covered_and_a_huge_count_fails(), test_session_ids_are_96_bits_and_tmpfs_is_nodev(), test_the_session_passes_only_this_jobs_targets_to_the_proxy_container(), encoded_forms() (+53 more)

### Community 47 - "GitHubTokenAuth"
Cohesion: 0.04
Nodes (27): 8. GitHub integration, build_baseline_provider(), build_live_repository_resolver(), GitHubTokenAuth, GitHubRequestPolicy, job_grants(), CommitIdentity, _body() (+19 more)

### Community 48 - "test_result_capture_docker.py"
Cohesion: 0.08
Nodes (60): Platform test result capture (ADR-024), new_test_file(), outcome(), _plan(), test_a_change_adding_a_report_rewriting_plugin_is_blocked(), test_a_config_change_hiding_a_failing_test_is_blocked(), test_a_config_change_that_hides_nothing_passes(), test_a_fabricated_result_file_is_never_read() (+52 more)

### Community 49 - "MetadataVerifier"
Cohesion: 0.04
Nodes (37): 7.5 Dependency provisioning and egress proxy, attested_files(), _https_fetch(), _is_tls_failure(), MetadataVerifier, published_hashes(), trust_context(), WheelVerification (+29 more)

### Community 50 - "ReferenceRefusedError"
Cohesion: 0.05
Nodes (40): ReferenceDocument, ReferenceRefusedError, address_is_public(), HttpReferenceFetcher, _resolve(), _Text, fetcher(), html_to_text() (+32 more)

### Community 51 - "PlaywrightDriver"
Cohesion: 0.05
Nodes (12): redact(), _changes_state(), _host_of(), log(), _origin_of(), _origin_path(), PlaywrightDriver, _port_of() (+4 more)

### Community 52 - "Rig"
Cohesion: 0.07
Nodes (53): captured(), answer(), honest(), Rig, runs_tests(), assert_blocked_without_delivery(), bad(), FailingAfterImplementation (+45 more)

### Community 53 - "test_baseline_reader.py"
Cohesion: 0.08
Nodes (60): blob_bytes(), commit(), git(), reader_rig(), ReaderRig, add_member(), run(), copy_all() (+52 more)

### Community 54 - "run_issue.py"
Cohesion: 0.05
Nodes (42): build_event(), check_story(), describe_response(), RefusedError, require_loopback(), serialize(), signature(), draft_pr_lines() (+34 more)

### Community 55 - "test_browser_e2e_local.py"
Cohesion: 0.09
Nodes (45): tools(), evidence_context(), framed(), non_get(), _nothing_left_behind(), _requirements(), rig_with(), run_agent() (+37 more)

### Community 56 - "ParentStatus"
Cohesion: 0.09
Nodes (35): 11.5 Multi-repository parent and child, Parent, ParentStatus, ReportClaim, decode_json(), encode_json(), _child(), _child_values() (+27 more)

### Community 57 - "Settings"
Cohesion: 0.04
Nodes (14): open_change_service(), _load_settings(), build_jira_reporter(), _jira_authenticator(), _create_checkout_storage_parent(), _local_endpoint(), repository_root(), resolve_path_setting() (+6 more)

### Community 58 - "attachment_files.py"
Cohesion: 0.05
Nodes (47): Failure policy, Reason codes (prompt and Jira report show the code as is), encrypted_pdf(), gif(), jpeg(), objstm_pdf(), pdf(), png_of_size() (+39 more)

### Community 59 - "lambda_handler.py"
Cohesion: 0.04
Nodes (46): 10. Artifact storage, 11.1 Request lifecycle, 11.2 Job lifecycle (`JobStatus`), 11.3 Attempt lifecycle (`AttemptStatus`), 11.4 Durable Jira report lifecycle (`ReportState`), 11. State machines, 12.1 Fields, 12.2 Cross-field rules (`core/config.py:343-453`) (+38 more)

### Community 60 - "test_token.py"
Cohesion: 0.06
Nodes (28): _document(), run_github(), _text(), _verify(), build_github_auth(), GitHubAuthError, rate_limited(), valid_token() (+20 more)

### Community 61 - "test_revision_slots.py"
Cohesion: 0.06
Nodes (45): Ctx, before_start(), start(), _crash_naming_the_attempt(), _failing_release(), _overlapped(), _refused_start(), start_attempt() (+37 more)

### Community 62 - "test_operations.py"
Cohesion: 0.06
Nodes (33): _ExecutorCostQuery, FakeChanges, FakeQueue, FakeStores, local(), run(), _Sts, test_a_decision_wakes_the_workflow_through_the_dynamodb_job_queue() (+25 more)

### Community 63 - "CommandRecord"
Cohesion: 0.05
Nodes (40): 7.1 Image, 7.2 Agent sandbox (one per phase), 7.3 Workspace baseline (no git clone), 7.4.2 Outcomes and aggregation, 7.4.3 Repair eligibility and routing, 7.4.4 Jira wording, 7.4.6 Source coverage, 7.4.7 Tests are opt-in (+32 more)

### Community 64 - "test_workflow.py"
Cohesion: 0.06
Nodes (39): 6.1 LangGraph workflow graph, 8.3 Outbox evaluated, 8.4 Duplicate safety, 8.5 Dead jobs: every DEAD path runs the job kind's hook, 8.6 Jira reports (durable reporting), 8. Job model: DynamoDB state, SQS delivery, transactional outbox, build_graph(), checked_thread_id() (+31 more)

### Community 65 - "ArtifactMeta"
Cohesion: 0.06
Nodes (11): ArtifactMeta, ArtifactStore, ScopedArtifacts, _list(), _records(), JiraAttachmentReader, _prefix(), S3Backdoor (+3 more)

### Community 66 - "DynamoSqsJobQueue"
Cohesion: 0.08
Nodes (15): encode_timestamp(), _code(), _Duplicate, DynamoSqsJobQueue, _ids(), _job_id(), job_id_of_message(), _owned_by() (+7 more)

### Community 67 - "publish_rig"
Cohesion: 0.08
Nodes (52): Fault, publish_rig(), test_an_open_pull_request_at_another_commit_is_never_taken_over(), test_the_default_branch_is_never_written_even_if_it_looks_like_ours(), base_request(), NoNetwork, posts(), publisher() (+44 more)

### Community 68 - "worker_app"
Cohesion: 0.06
Nodes (30): 8.2 Flows, AWS services (DynamoDB, SQS, S3), _default_store(), build_artifact_service(), build_change_service(), build_github_policy(), build_job_queue(), build_repository_mappings() (+22 more)

### Community 69 - "RepositoryProfile"
Cohesion: 0.06
Nodes (43): ProfileReader, RepositoryProfile, builtin_profile(), builtin_profile_document(), java_profile(), java_profile_document(), node_profile(), node_profile_document() (+35 more)

### Community 70 - "AttemptStatus"
Cohesion: 0.10
Nodes (45): AttemptStatus, _patch_baseline_files(), _java_rig(), test_a_maven_project_discovers_and_prepares_its_bundle_without_any_task_option(), test_an_unsupported_java_project_is_blocked_before_any_agent_work(), _node_rig(), _plan(), _sandbox_commands() (+37 more)

### Community 71 - "StoryContext"
Cohesion: 0.07
Nodes (46): Do the role and description reach the agent?, StoryContext, _attachments_text(), _browser_block(), implementation_system(), implementation_task(), _known(), _multi_repo_block() (+38 more)

### Community 72 - "test_slice5_security_fixes.py"
Cohesion: 0.05
Nodes (45): 14. Slice 2: the browser runtime (implemented and verified on real Docker), code_of(), decide(), driver_with_context(), entry(), FakeGuard, hop(), _LoginPage (+37 more)

### Community 73 - "usage_store.py"
Cohesion: 0.07
Nodes (32): CostRow, LlmCallRecord, AttemptPointers, decode_decimal(), encode_decimal(), _AlreadyRecorded, _AttemptInfo, _bool() (+24 more)

### Community 74 - "config.py"
Cohesion: 0.06
Nodes (33): _browser_policy(), _split_set(), canonical_host(), DestinationPolicy, _embedded_ipv4(), endpoint_denials(), is_private(), parse_ip() (+25 more)

### Community 75 - "test_node_dependency_bundle_docker.py"
Cohesion: 0.06
Nodes (32): decode_inputs(), encode_inputs(), _names(), NodeDependencyToolchain, NodePreparer, NodeProjectFiles, NodeLock, _ok() (+24 more)

### Community 76 - "workflow.py"
Cohesion: 0.05
Nodes (24): JiraIssue, JiraRichText, annotations(), mappings_of(), selected(), add_tests_fields(), FakeJira, FakeReporter (+16 more)

### Community 77 - "Any"
Cohesion: 0.05
Nodes (29): gh_check(), issue_status(), main(), _Artifacts, healthy(), test_dry_run_prints_the_summary_and_sends_nothing(), test_malformed_key_is_refused_before_anything_else(), _status_stores() (+21 more)

### Community 78 - "test_java_image_release_workflow.py"
Cohesion: 0.04
Nodes (35): test_compose_pins_the_console_to_loopback(), _steps(), test_checkout_does_not_keep_the_token(), test_every_third_party_action_is_pinned_to_a_full_commit_sha(), test_exactly_one_published_digest_is_required(), test_it_deploys_nothing_approves_nothing_and_writes_to_no_repository(), test_it_runs_the_existing_harness_unchanged_and_requires_linux(), test_the_evidence_is_kept_even_when_a_step_fails() (+27 more)

### Community 79 - "delivered"
Cohesion: 0.08
Nodes (44): FakePullRequests, RecordingReporter, delivered(), paused_at_final(), RevisionAgent, test_a_blocked_revision_leaves_the_pull_request_untouched_and_spends_no_repair(), test_a_closed_or_merged_pull_request_is_refused(), test_a_comment_whose_author_differs_from_the_signed_event_is_refused() (+36 more)

### Community 80 - "ChangeConflictError"
Cohesion: 0.08
Nodes (46): 5.1 Unit of work, ChangeConflictError, ConcurrentModificationError, _attempt_refused(), failure(), count_calls(), item(), test_100_items_commit_and_the_101st_is_refused_before_any_call() (+38 more)

### Community 81 - "JobQueue"
Cohesion: 0.05
Nodes (9): 8.1 State machine, JobQueue, backoff_seconds(), _cancelled_by(), _code(), _correlation_ids(), _lost(), retry_delay_seconds() (+1 more)

### Community 82 - "uuid"
Cohesion: 0.07
Nodes (32): declarations_for(), safe_detail(), test_the_owner_preflight_record_is_stored_without_any_token(), test_an_attempt_needs_a_stored_repository_target(), test_every_partition_intake_touches_matches_a_leading_key_prefix(), durable(), Queue, coordinator() (+24 more)

### Community 83 - "DockerSandbox"
Cohesion: 0.05
Nodes (15): 7.8.1 Sandbox acceptance and execution image identity, WorkspaceDiskSpaceLowError, WorkspaceFileCountError, WorkspaceLimitError, DockerSandbox, _run_capped(), _in_monitor_thread(), body() (+7 more)

### Community 84 - "test_execution_adapters.py"
Cohesion: 0.09
Nodes (33): Behaviour before this ADR (C2), single_toolchain(), dependency_preparation(), blocking_reason(), python_profile(), test_dependencies_that_need_network_are_reported_not_enabled(), bound_tests(), check() (+25 more)

### Community 85 - "ArtifactScope"
Cohesion: 0.11
Nodes (34): ArtifactScope, FailingArtifacts, artifacts(), att(), collector(), issue(), limits(), manifest() (+26 more)

### Community 86 - "node_project.py"
Cohesion: 0.09
Nodes (41): _bound(), _check_engines(), detect_node_project(), has_check_script(), _json_object(), _lower(), _names(), _next() (+33 more)

### Community 87 - "test_source_coverage.py"
Cohesion: 0.12
Nodes (42): coverage(), delete(), mod(), new(), passing(), run(), plan(), test_a_changed_module_imported_by_a_passing_test_passes() (+34 more)

### Community 88 - "test_tool_trace.py"
Cohesion: 0.06
Nodes (27): 6.4 The Deep Agent, 6.5 Model providers, 6.7 Tracing, 6. Agent orchestration, Known live-provider limits (not verified live), Multimodal Jira attachments (design), Not in scope, Provider representation (+19 more)

### Community 89 - "test_lambda_package.py"
Cohesion: 0.07
Nodes (36): application_files(), archive_contents(), build_package(), check_no_secret_names(), collect_site_files(), _install_dependencies(), main(), module_closure() (+28 more)

### Community 90 - "StepResult"
Cohesion: 0.09
Nodes (9): Nodes, _out(), GateState, StepResult, WorkflowSteps, after(), after_validate(), WorkflowState (+1 more)

### Community 91 - "BrowserSession"
Cohesion: 0.13
Nodes (42): BrowserCommandError, BrowserSession, connect_via_proxy(), exec_in(), _hits(), _login(), proxy_log(), test_a_browser_crash_is_reported_and_cleaned_up() (+34 more)

### Community 92 - "test_aws_terraform.py"
Cohesion: 0.05
Nodes (38): approval_delete_statements(), delete_item_permitted(), _actions(), _policy(), _statement(), test_dynamodb_grants_exactly_the_intake_actions_on_the_table_only(), test_dynamodb_is_limited_to_the_intake_partitions(), test_logs_are_limited_to_the_function_log_group() (+30 more)

### Community 93 - "test_dependency_inventory.py"
Cohesion: 0.09
Nodes (49): _codes(), _config(), _dump(), _lock(), _manifest(), scan(), test_a_truncated_scan_never_claims_absence(), test_absent_manifest_is_explicit() (+41 more)

### Community 94 - "jira/errors.py"
Cohesion: 0.08
Nodes (19): Flow, run(), JiraAuthenticationError, JiraIntegrationError, JiraInvalidIssueReferenceError, JiraIssueNotFoundError, JiraPermissionError, JiraRateLimitError (+11 more)

### Community 95 - "pytest"
Cohesion: 0.09
Nodes (44): discover_repository_dependencies(), discover_dependencies_from_files(), test_a_refused_workspace_root_names_the_setting_in_the_diagnostic(), Colour, test_decimals_are_plain_strings(), test_json_documents_over_300_kb_are_refused_with_a_domain_error(), test_json_is_compact_and_keeps_key_order_and_unicode(), test_malformed_timestamps_are_corrupt() (+36 more)

### Community 96 - "browser/test_evidence.py"
Cohesion: 0.08
Nodes (37): _check_pixel_stream(), _check_png(), _chunk_length_ok(), _one_line(), safe_page_url(), safe_title(), ScreenshotInvalidError, StoredEvidence (+29 more)

### Community 97 - "test_java_dependency_bundle_docker.py"
Cohesion: 0.07
Nodes (30): decode_inputs(), encode_inputs(), MavenDependencyToolchain, MavenPreparer, _listing(), _ok(), prepared(), Prepared (+22 more)

### Community 98 - "driver"
Cohesion: 0.06
Nodes (30): secret_variants(), granted(), post(), PostRoute, test_a_route_decision_that_raises_is_a_refusal_never_a_hang(), test_a_valid_login_reaches_the_driver_with_the_default_timeout(), test_credentials_are_scrubbed_from_every_output_the_page_can_influence(), test_get_and_head_still_work_while_a_grant_is_open() (+22 more)

### Community 99 - "operations.py"
Cohesion: 0.06
Nodes (23): 6.3 Approvals, repository_mappings(), _actor(), add_parsers(), _approver(), ApproverIdentityError, _changes(), _costs() (+15 more)

### Community 100 - "test_proxy_ready_gate.py"
Cohesion: 0.08
Nodes (28): BrowserProxy, host_name_addresses(), HostAddresses, HostLookupError, main(), _policy_parser(), fake_dns(), make_proxy() (+20 more)

### Community 101 - "test_browser_e2e_offline.py"
Cohesion: 0.09
Nodes (34): image_sha(), passwords(), scope_of(), status(), store(), test_a_cancellation_mid_phase_closes_the_session(), test_a_model_failure_mid_phase_closes_the_session_and_fails_the_attempt(), respond() (+26 more)

### Community 102 - "test_linux_sandbox_acceptance.py"
Cohesion: 0.11
Nodes (39): _docker_run(), inspect(), _java_sandbox(), mounts(), networks(), _node_sandbox(), _requirements(), test_a_browser_failure_leaves_nothing_of_either_runtime_behind() (+31 more)

### Community 103 - "test_pytest_env.py"
Cohesion: 0.09
Nodes (36): 7.4.1 Pytest plugins, pytest_env(), _repository_mentions(), container_env(), launcher_argv(), PythonContainerToolchain, runs_pytest(), install() (+28 more)

### Community 104 - "targets.py"
Cohesion: 0.09
Nodes (45): story_of(), BrowserTarget, _canonical_target_host(), extract_targets(), _label_before(), normalize_url(), NormalizedUrl, Outcome (+37 more)

### Community 105 - "test_java_image.py"
Cohesion: 0.08
Nodes (37): _image(), _dockerfile(), _inspect(), _manifests(), Probe, _prod(), _s(), _start() (+29 more)

### Community 106 - "test_maven_dependency_preparer.py"
Cohesion: 0.10
Nodes (37): project_request(), project_request(), classify_maven_failure(), maven_settings_xml(), mounts(), FakeDocker, preparer(), test_a_cached_bundle_is_reused() (+29 more)

### Community 107 - "dynamodb/errors.py"
Cohesion: 0.08
Nodes (15): Classified, classify(), _classify_cancellation(), _Kind, resolve_failure(), RetryPolicy, terminal_error(), transport_error() (+7 more)

### Community 108 - "2.2 Worker (`worker_app`, `composition.py:517-664`)"
Cohesion: 0.07
Nodes (24): 15. Known code findings, 2.2 Worker (`worker_app`, `composition.py:517-664`), CostQuery, _line(), session_summary(), task_report(), Totals, totals() (+16 more)

### Community 109 - "usage.py"
Cohesion: 0.07
Nodes (20): 6.6 Cost ledger and budget, Capture, Persistence and idempotency, Runaway-cost guards (any model), BudgetExceededError, BudgetGuard, extract_usage(), _int() (+12 more)

### Community 110 - "test_result_capture.py"
Cohesion: 0.11
Nodes (42): extract_frame(), _remove_frames(), frame(), payload(), _base(), _focus(), _node(), _raw() (+34 more)

### Community 111 - "argparse"
Cohesion: 0.09
Nodes (23): check(), check_instance(), check_resources(), check_sandbox(), check_webhook_to_worker(), post(), check_worker(), Instance (+15 more)

### Community 112 - "test_intake_resolution.py"
Cohesion: 0.10
Nodes (27): live_resolver(), repo_state(), ScriptedAccess, mapping_item(), live_coordinator(), test_children_follow_dependencies_then_the_declared_order(), test_every_child_carries_the_target_the_live_check_authorised(), test_more_repositories_than_the_limit_are_refused_without_extra_requests() (+19 more)

### Community 113 - "test_node_image.py"
Cohesion: 0.08
Nodes (33): _dockerfile(), _fresh_manifest_cache(), _inspect(), _manifests(), Probe, _prod(), _s(), _start() (+25 more)

### Community 114 - "read_file"
Cohesion: 0.05
Nodes (22): 7.7 Workspace limits, meta.json and the reaper, current_claim(), InvalidChangeError, UnsupportedEntryError, kill(), _ids(), _chmod_dir_nofollow(), delete_file() (+14 more)

### Community 115 - "test_review_fixes.py"
Cohesion: 0.08
Nodes (33): _body_length(), parse_request(), artifacts(), big(), Captures, chunk(), crafted_png(), png_code() (+25 more)

### Community 116 - "test_dependency_selection.py"
Cohesion: 0.11
Nodes (42): discover(), _names(), _refused(), test_a_conflict_between_requirements_and_pyproject_groups_surfaces(), test_a_dependency_bearing_or_unparseable_setup_cfg_alone_blocks(), test_a_dev_only_requirements_file_keeps_the_pyproject_selection(), test_a_hostile_setup_cfg_line_is_parsed_in_linear_time(), test_a_huge_dotted_key_is_refused_quickly() (+34 more)

### Community 117 - "env_contract.py"
Cohesion: 0.09
Nodes (21): main(), DotenvFile, empty_is_unset_keys(), Entry, _env_name(), EnvFileError, forbidden_when_deployed(), _markers() (+13 more)

### Community 118 - "test_workspace_reaper_dynamo.py"
Cohesion: 0.08
Nodes (20): claimed(), JobClaim, JobLease, AttemptGetter, AttemptStatusReader, ServiceAttemptStatus, StoreOwnershipReader, build_workspace_reaper() (+12 more)

### Community 119 - "test_reference_hosts.py"
Cohesion: 0.09
Nodes (33): host_allowed(), _hosts(), load_reference_sources(), normalize_host(), ReferenceSources, hop(), _public(), site() (+25 more)

### Community 120 - "test_queue_stubbed.py"
Cohesion: 0.14
Nodes (38): serialize_item(), claimed(), _client(), condition_failed(), FixedClock, job_item(), message(), receive() (+30 more)

### Community 121 - "test_java_rules.py"
Cohesion: 0.06
Nodes (30): is_test_harness_control(), add(), paths(), is_java_test_path(), changeset_violations(), is_test_path(), plan_violations(), TaskOptionViolation (+22 more)

### Community 122 - "ImplementationReport"
Cohesion: 0.08
Nodes (17): AgentRunUsage, ImplementationReport, FakeAgent, RealPlanner, _implement(), _Reports, _summary(), test_blocked_with_changes_still_goes_to_validation() (+9 more)

### Community 123 - "CodeChangeRequest"
Cohesion: 0.07
Nodes (5): AttemptListing, ChangeStore, CodeChangeRequest, MemoryChangeStore, _State

### Community 124 - "test_result_capture_fix_wave2.py"
Cohesion: 0.12
Nodes (36): id_hashes(), _baseline(), _collect(), _extract(), _partial(), test_a_baseline_with_collection_errors_keeps_the_files_that_collected(), test_a_change_that_repairs_a_collection_error_passes(), test_a_changed_plugin_file_or_an_incomplete_plugin_list_forces_the_check() (+28 more)

### Community 125 - "DurableJiraReporter"
Cohesion: 0.06
Nodes (11): 5.1 Queue and message format, 5.2 Relay, 5.3 Claim, lease and heartbeat, 5.5 DLQ, 5.7 Dead hooks and maintenance, 5.8 Graceful shutdown, 5. Queue and worker, DurableJiraReporter (+3 more)

### Community 126 - "fake_github.py"
Cohesion: 0.09
Nodes (26): commit_identity(), later_policy(), _no_sleep(), PublishRig, commits(), settings(), test_an_invalid_identity_email_is_refused_without_echoing_it(), test_an_unusable_identity_name_is_refused() (+18 more)

### Community 127 - "aws_lambda_function.webhook"
Cohesion: 0.09
Nodes (43): aws_apigatewayv2_api.webhook, aws_apigatewayv2_integration.webhook, aws_apigatewayv2_route.jira, aws_apigatewayv2_stage.default, aws_cloudwatch_log_group.function, aws_iam_role_policy.webhook, aws_iam_role_policy.webhook_secret, aws_iam_role.webhook (+35 more)

### Community 128 - "test_workspace_reaper.py"
Cohesion: 0.12
Nodes (27): LeaseState, Attempts, Clock, Docker, home(), Ownership, runtime(), st() (+19 more)

### Community 129 - "make_client"
Cohesion: 0.10
Nodes (29): make_client(), _get(), test_backoff_is_capped(), test_connection_error_retried_then_unavailable(), test_logs_never_contain_secrets(), test_malformed_json(), test_non_json_content_type_rejected(), test_non_object_json_rejected() (+21 more)

### Community 130 - "test_revision_dynamo.py"
Cohesion: 0.11
Nodes (29): revision_id_for(), DynamoRevisionStore, _SlotRefused, by_entity(), delivered_attempt(), items(), record(), repo() (+21 more)

### Community 131 - "test_llm_provider.py"
Cohesion: 0.11
Nodes (31): require_worker_environment(), build_chat_model(), bedrock(), floci_bedrock(), s(), test_an_empty_bedrock_endpoint_means_real_bedrock(), test_anthropic_builds_the_claude_api_model_without_a_network_call(), test_anthropic_retries_rate_limits_within_the_policy() (+23 more)

### Community 132 - "run_launcher"
Cohesion: 0.14
Nodes (38): LauncherRun, node_hash(), run_launcher(), frame_of(), test_a_collect_only_configuration_executes_nothing(), test_a_fabricated_summary_after_the_session_is_ignored(), test_a_hookwrapper_rewriting_reports_is_a_known_forgery(), test_a_large_output_cannot_push_the_frame_away() (+30 more)

### Community 133 - "org.junit.jupiter.api.Test"
Cohesion: 0.06
Nodes (14): Calculator, CalculatorTest, Calculator, CalculatorTest, Calculator, CalculatorTest, Calculator, CalculatorTest (+6 more)

### Community 134 - "cli/mappings.py"
Cohesion: 0.12
Nodes (21): _run(), run_mappings(), RepositoryMapping, DynamoRepositoryMappingStore, MappingExistsError, _MappingKey, MappingNotFoundError, _now() (+13 more)

### Community 135 - "test_delivery_and_report_retry.py"
Cohesion: 0.09
Nodes (19): recovery_for(), RetryQueue, worker_for(), automatic_rig(), failing_validation(), FailingReporter, status(), test_a_dead_hook_whose_failure_report_cannot_be_saved_is_listed_again() (+11 more)

### Community 136 - "FakeDriver"
Cohesion: 0.14
Nodes (26): FakeDriver, one(), req(), run(), test_bad_arguments(), test_bad_ids_are_invalid_request_with_null_id(), test_close_ends_the_loop_and_later_requests_are_not_answered(), test_driver_errors_keep_their_code() (+18 more)

### Community 137 - "FakeGitHub"
Cohesion: 0.12
Nodes (4): forward_head(), is_upgrade(), Request, FakeGitHub

### Community 138 - "test_reference_search.py"
Cohesion: 0.10
Nodes (24): SearchHit, SearchResult, AnthropicDocumentSearch, _secondary(), FakeMessages, FakeSearcher, provider(), result_block() (+16 more)

### Community 140 - "CredentialStore"
Cohesion: 0.09
Nodes (13): 17. Slice 4: credentials, screenshots the model can see, browser evidence (implemented), Credential, CredentialStore, BrowserEvidenceSink, DockerBrowserProvider, _origin(), SessionPort, FakeSession (+5 more)

### Community 141 - "_Scanner"
Cohesion: 0.10
Nodes (9): ExcludedPath, _join(), _manifest_root(), _manifest_type(), _parent(), _safe_name(), _Scanner, words() (+1 more)

### Community 142 - "PriceTable"
Cohesion: 0.09
Nodes (16): bedrock_base_model(), CallCost, _from_doc(), ModelPricing, PriceTable, Rates, _rates(), TokenUsage (+8 more)

### Community 143 - "test_proxy.py"
Cohesion: 0.13
Nodes (26): fetch(), get(), ok(), start_server(), test_a_connect_timeout_is_a_502_not_a_hang(), test_a_long_one_way_download_is_not_cut_by_the_quiet_client_side(), test_a_name_that_resolves_to_infrastructure_is_refused(), test_a_redirect_is_a_new_request_and_is_judged_on_its_own() (+18 more)

### Community 144 - "Architecture decisions (owner-approved 2026-11-25)"
Cohesion: 0.05
Nodes (37): Architecture (fixed), Browser targets, Code graph, Engineering, Security invariants, Amendments (2026-11-25, owner-approved), Architecture decisions (owner-approved 2026-11-25), Execution sandbox acceptance (2026-12-09) (+29 more)

### Community 145 - "test_transient_step_errors.py"
Cohesion: 0.11
Nodes (26): TransientStepError, agent_error(), anthropic_status(), at_implement_model(), at_implement_store(), at_plan_jira(), at_plan_model(), at_prepare() (+18 more)

### Community 146 - "test_maven_project.py"
Cohesion: 0.14
Nodes (31): _check_well_formed(), _declares_build_extensions(), detect_maven_project(), MavenProject, _pom_paths(), _refuse(), _too_large(), refused() (+23 more)

### Community 147 - "test_execution_image.py"
Cohesion: 0.10
Nodes (25): _dockerfile(), FakeDocker, LabelledDocker, launcher_protocol(), _run(), _settings(), test_an_image_built_before_the_result_protocol_is_outdated_and_rebuilt(), test_an_image_with_the_current_protocol_is_present_and_not_rebuilt() (+17 more)

### Community 148 - "test_makefile.py"
Cohesion: 0.13
Nodes (30): _cli(), _parsed(), _phony(), _recipe(), _repo_make(), _targets(), test_acceptance_cleans_up_on_any_exit(), test_approval_key_prints_a_new_key_and_writes_nothing() (+22 more)

### Community 149 - "safety.py"
Cohesion: 0.12
Nodes (25): AcceptanceError, GitInfo, credentials_are_dummy(), _git(), inspect_safety(), _load(), _place(), _primary() (+17 more)

### Community 150 - "test_docker_workspace.py"
Cohesion: 0.13
Nodes (23): finish(), kill(), _stale_image(), _docker(), docker_ready(), leftovers(), make(), probe() (+15 more)

### Community 151 - "test_delivery_eligibility.py"
Cohesion: 0.14
Nodes (28): CommandSpec, Indexing, Limits, _Strict, _evidence(), passed(), baseline(), refusals() (+20 more)

### Community 152 - "test_resolver_tls_docker.py"
Cohesion: 0.09
Nodes (17): _drain(), _feed(), EgressViaTestNetwork, Index, Pki, _preparer(), RecordingRunner, _request() (+9 more)

### Community 153 - "map_issue"
Cohesion: 0.11
Nodes (28): _full_jitter(), map_comment(), map_issue(), parse_timestamp(), adf(), issue_payload(), user(), test_client_refuses_non_api_paths() (+20 more)

### Community 154 - "release_manifest.py"
Cohesion: 0.08
Nodes (20): _java_release_manifest(), _node_release_manifest(), _release_manifest(), _require_release_identity(), _ImageManifest, JavaReleaseManifest, _load(), load_java_release_manifest() (+12 more)

### Community 155 - "require_execution_image"
Cohesion: 0.09
Nodes (22): require_execution_image(), _has_digest(), image_identity_state(), _parse(), Docker, _settings(), test_a_different_image_id_is_a_mismatch(), test_a_digest_reference_must_be_among_the_local_image_repo_digests() (+14 more)

### Community 156 - "test_portable_paths.py"
Cohesion: 0.12
Nodes (29): find_repository_root(), checkout(), make_checkout(), notes(), settings(), test_a_dangling_var_symlink_is_not_replaced(), test_a_fresh_clone_gets_a_private_var_and_a_usable_workspace_root(), test_a_relative_root_reaching_the_check_is_still_refused() (+21 more)

### Community 157 - "test_branch_format.py"
Cohesion: 0.11
Nodes (26): branch_name(), checked_branch_format(), _fill(), is_delivery_branch(), _valid_ref(), valid_default_branch(), name(), settings() (+18 more)

### Community 158 - "test_change_store_dynamo.py"
Cohesion: 0.13
Nodes (26): attempt_at_plan_approval(), calls(), collection(), seed_request(), service(), StepClock, test_a_base_commit_change_is_refused(), test_a_lost_race_on_the_attempt_is_a_concurrent_modification() (+18 more)

### Community 159 - "SandboxLimits"
Cohesion: 0.10
Nodes (14): WorkspaceRuntimeError, sandbox_run_argv(), SandboxLimits, SandboxManager, sandbox(), test_the_sandbox_takes_the_mount_and_env_from_the_java_toolchain(), test_a_node_workspace_never_starts_on_the_python_image(), test_the_sandbox_takes_the_mount_from_the_family_toolchain() (+6 more)

### Community 160 - "ConfigurationError"
Cohesion: 0.08
Nodes (22): Branch names, Configuration (environment contract), Local only: not settings, Repository mapping and the GitHub token, Settings you set, 19. Browser image release identity (implemented; the manifest `release/browser-image.json` is committed), _browser_image(), browser_in_use() (+14 more)

### Community 161 - "browser_tools.py"
Cohesion: 0.12
Nodes (28): 15. Slice 3: agent tools, Story targets and worker wiring (implemented), 7. Agent tools (smallest surface), allowed_origins(), build_browser_tools(), browser_click(), browser_console(), browser_fill(), browser_login() (+20 more)

### Community 162 - "test_costs.py"
Cohesion: 0.13
Nodes (20): AcceptingStore, anthropic_message(), _error_response(), handler(), MemoryQuery, MemoryStore, result(), _scenario() (+12 more)

### Community 163 - "test_execution_release_candidate.py"
Cohesion: 0.12
Nodes (25): _browser_runtime(), build_candidate(), CandidateError, _inspect(), main(), _run_chrome(), browser_docker(), docker() (+17 more)

### Community 164 - "unit/test_composition.py"
Cohesion: 0.10
Nodes (18): describe(), floci_settings(), stub_tables(), test_a_failing_workspace_reaper_does_not_abort_worker_startup(), test_intake_builds_the_dynamodb_webhook_repository_and_no_sqs_or_s3_client(), test_startup_warns_when_automatic_mode_cannot_approve_final(), test_the_jira_reader_fetches_the_task_options_field_when_configured(), test_the_resume_handler_reports_through_the_cleanup_step_and_knows_the_coordinator() (+10 more)

### Community 165 - "test_commit_subject.py"
Cohesion: 0.09
Nodes (23): Commit subject says what changed (2026-12-15), commit_message(), commit_subject(), _described(), _fallback(), _one_line(), pull_request_title(), _message() (+15 more)

### Community 166 - "aws/outputs.tf"
Cohesion: 0.10
Nodes (32): aws_cloudwatch_log_group.worker, aws_cloudwatch_metric_alarm.jobs_dlq, aws_dynamodb_table.this, aws_iam_role_policy.worker, aws_s3_bucket_lifecycle_configuration.this, aws_s3_bucket_public_access_block.this, aws_s3_bucket_server_side_encryption_configuration.this, aws_s3_bucket.this (+24 more)

### Community 167 - "test_jira_webhook_simulator.py"
Cohesion: 0.15
Nodes (21): fetch_issue(), main(), printable(), _issue(), _settings(), test_a_summary_the_worker_would_block_is_refused_before_sending(), test_an_unreadable_mapping_table_sends_nothing(), test_bad_key_or_remote_url_is_refused() (+13 more)

### Community 168 - "CommentJira"
Cohesion: 0.15
Nodes (25): marker(), report_text(), ReportState, CommentJira, Rig, test_a_200_posts_once_with_the_marker_and_settles_posted(), test_a_429_waits_retry_after_then_posts_after_checking_for_the_marker(), test_a_comment_by_someone_else_carrying_the_marker_does_not_suppress_the_report() (+17 more)

### Community 169 - "test_dependency_bundle_docker.py"
Cohesion: 0.10
Nodes (18): validate_requests(), dependency_args(), entries(), recover(), root(), run_worker(), test_a_crash_after_publication_is_reused_after_verification(), test_a_crash_before_publication_leaves_nothing_usable() (+10 more)

### Community 170 - "test_resolver_tls.py"
Cohesion: 0.13
Nodes (25): classify_resolver_failure(), ca_file(), _env(), FakeDocker, _mounts(), _pem_certificate(), _preparer(), _req() (+17 more)

### Community 171 - "json_response"
Cohesion: 0.16
Nodes (29): comment_payload(), comments_page(), json_response(), _reader(), test_bad_comment_page_shape(), test_comment_total_cap_marks_truncation(), handler(), test_comments_paginate_with_configured_page_size() (+21 more)

### Community 172 - "test_closeout_regressions.py"
Cohesion: 0.07
Nodes (23): test_a_failed_refresh_never_shrinks_the_known_host_addresses(), test_a_https_story_does_not_accept_a_downgrade_to_http(), test_a_longer_word_in_a_path_is_not_a_state_change(), test_a_partial_name_cannot_hide_the_real_control_the_runner_matches_exactly(), test_a_run_together_action_value_is_refused(), test_a_secret_cannot_leave_through_a_path_a_click_name_or_a_select(), test_a_secret_typed_after_an_earlier_fill_is_still_caught(), test_a_select_that_would_submit_a_sensitive_choice_is_refused() (+15 more)

### Community 173 - "test_workflow_browser.py"
Cohesion: 0.15
Nodes (25): FakeProvider, rig_for(), status(), _StoryJira, test_a_browser_that_cannot_start_also_hides_the_credential_references(), test_a_browser_that_cannot_start_does_not_fail_the_attempt(), test_a_cleanup_failure_after_the_agent_finished_keeps_the_result(), test_a_labelled_target_gets_one_fresh_session_per_phase_run() (+17 more)

### Community 174 - "test_settings.py"
Cohesion: 0.13
Nodes (28): s(), test_a_deployed_worker_or_cli_loads_without_the_webhook_keys(), test_a_shells_aws_variables_never_configure_the_application(), test_aws_defaults_name_the_local_resources(), test_aws_resource_names_are_validated(), test_configured_github_outside_development_and_test_requires_a_manual_final_gate(), test_cost_settings_are_read_from_the_environment(), test_cost_settings_default_to_the_documented_values() (+20 more)

### Community 175 - "test_slice4_config.py"
Cohesion: 0.16
Nodes (25): build_browser_provider(), clean_environment(), settings(), test_a_credentials_file_with_wrong_permissions_stops_start_up(), test_a_credentials_path_with_dotdot_is_refused(), test_a_disabled_browser_builds_nothing_and_never_reads_the_file(), test_a_group_readable_directory_stops_start_up(), test_a_missing_credentials_file_stops_start_up() (+17 more)

### Community 176 - "RepositorySelectionError"
Cohesion: 0.11
Nodes (12): normalise_keyword(), parse_declaration(), MappedRepository, _reference(), _text(), RepositoryReference, RepositorySelectionError, valid_name() (+4 more)

### Community 177 - "test_browser_release.py"
Cohesion: 0.17
Nodes (23): load_browser_release_manifest(), _fresh_cache(), _image_of(), _manifest(), Probe, _settings(), _start(), test_a_local_image_that_is_not_the_approved_artifact_is_refused() (+15 more)

### Community 178 - "FakeContext"
Cohesion: 0.07
Nodes (7): FakeBrowser, FakeContext, _Loc, __aenter__(), _targets(), test_a_second_submit_url_with_another_or_state_changing_query_is_refused(), test_the_grant_is_for_the_exact_url_query_included()

### Community 179 - "test_graphify_hook.py"
Cohesion: 0.20
Nodes (22): repo(), Repo, runs(), test_added_renamed_and_deleted_files_are_reflected(), test_check_fails_when_graphify_fails(), test_check_passes_when_fresh_and_fails_when_stale(), test_commit_all_flag_includes_the_refreshed_graph(), test_commit_without_source_changes_does_not_rebuild() (+14 more)

### Community 180 - "browser/runner.py"
Cohesion: 0.09
Nodes (18): _cookie_domain_matches(), _error(), _fixed_point(), _handle(), _key_names(), _line(), _LoginGrant, main() (+10 more)

### Community 181 - "score.py"
Cohesion: 0.16
Nodes (25): GateResult, GateSpec, blocked(), Case, _file_of(), _junit_gate(), parse_junit(), _result() (+17 more)

### Community 182 - "result_frames.py"
Cohesion: 0.12
Nodes (20): raw_frame(), test_a_failing_pytest_subtest_fails_its_test(), test_a_failing_unittest_subtest_fails_its_test(), test_a_node_id_over_500_characters_is_hashed(), test_a_path_mode_that_is_not_a_boolean_is_refused(), test_a_test_that_closes_the_frame_descriptor_leaves_no_frame_and_keeps_its_exit(), test_every_collected_file_has_collected_and_passed_counts(), test_more_than_1000_focus_tests_are_listed_as_hashes() (+12 more)

### Community 183 - "test_pipeline.py"
Cohesion: 0.15
Nodes (18): checkbox_state(), document_hashes(), h2_status(), owner_authorization(), test_a_marked_checkbox_is_still_not_granted_by_the_pipeline(), test_a_passing_report_does_not_authorize_anthropic_github_aws_or_h2(), FakeRunner, git_info() (+10 more)

### Community 184 - "test_model_fallback.py"
Cohesion: 0.14
Nodes (19): tool(), build_fallback_model(), answer(), down(), note(), plan_answer(), provider(), respond() (+11 more)

### Community 185 - "test_checkpointer_dynamo.py"
Cohesion: 0.12
Nodes (11): _blob_graph(), BlobState, _config(), env(), Env, _payload(), test_checkpoints_expire_after_the_configured_retention(), test_floci_enforces_the_dynamodb_item_size_limit() (+3 more)

### Community 186 - "execution_references.py"
Cohesion: 0.14
Nodes (17): _aliases(), _argument(), _checked(), _dotted(), _hides_failure(), _ignored(), _literal(), _may_not_pass() (+9 more)

### Community 187 - "acca_pytest_launcher.py"
Cohesion: 0.10
Nodes (13): encode_frame(), _fail(), _final(), id_hash(), id_key(), ids_digest(), _inside(), main() (+5 more)

### Community 188 - "test_env_scripts.py"
Cohesion: 0.23
Nodes (25): assert_no_values(), files(), run(), test_a_file_that_is_not_utf8_is_reported_by_path_only(), test_an_advanced_setting_is_known_and_survives_a_sync(), test_an_empty_required_key_counts_as_missing(), test_an_unclosed_quote_never_turns_value_lines_into_key_names(), test_apply_backs_up_and_rewrites_with_the_example_comments() (+17 more)

### Community 189 - "graphify-validation.yml"
Cohesion: 0.08
Nodes (30): concurrency, cancel-in-progress, group, if, runs-on, steps, timeout-minutes, jobs (+22 more)

### Community 190 - "test_local_status.py"
Cohesion: 0.16
Nodes (20): main(), _client(), _default_queue_name(), _missing(), _outbox_client(), _queue_stub(), _queue_with(), _Stub (+12 more)

### Community 191 - "jira/models.py"
Cohesion: 0.12
Nodes (15): JiraComment, JiraCommentList, JiraCustomField, JiraProject, JiraUser, _Model, JiraIssueReader, _custom_field() (+7 more)

### Community 192 - "test_release_enforcement.py"
Cohesion: 0.19
Nodes (19): ReleaseManifest, _fresh_manifest_cache(), _manifest(), _no_manifest(), Probe, _prod(), _start(), test_a_local_image_that_is_not_the_approved_artifact_is_refused() (+11 more)

### Community 193 - "test_delivery_without_tests.py"
Cohesion: 0.19
Nodes (25): check(), compiled(), compiler(), manifest_of(), refusals(), test_a_body_over_the_size_limit_is_still_rejected(), test_a_changed_test_file_fails_before_anything_runs(), test_a_compile_that_cannot_run_is_blocked_not_passed() (+17 more)

### Community 194 - "test_java_coverage.py"
Cohesion: 0.19
Nodes (24): JavaEvidence, change(), _coverage(), evidence(), judge(), test_a_deleted_java_source_is_exempt_like_a_deletion_is_for_the_compile_to_judge(), test_a_modified_source_named_by_a_passed_test_is_deliverable(), test_a_name_inside_another_word_is_not_a_mention() (+16 more)

### Community 195 - "environment"
Cohesion: 0.07
Nodes (29): name, FLOCI_DEFAULT_REGION, FLOCI_SERVICES_DOCKER_NETWORK, FLOCI_SERVICES_UI_BIND_ADDRESS, FLOCI_SERVICES_UI_IMAGE, FLOCI_STORAGE_MODE, FLOCI_STORAGE_PERSISTENT_PATH, FLOCI_STORAGE_SERVICES_DYNAMODB_ITEM_LAYOUT (+21 more)

### Community 196 - "test_agent_integration.py"
Cohesion: 0.11
Nodes (16): AgentPhase, story(), test_a_multi_repository_run_is_told_what_the_other_repositories_are_for(), test_a_single_repository_run_is_told_what_its_repository_is_for(), test_nothing_is_added_without_a_mapping(), build(), captured(), _Session (+8 more)

### Community 197 - "test_release_manifest.py"
Cohesion: 0.18
Nodes (19): load_release_manifest(), Docker, _load(), _state(), test_a_different_image_id_is_a_mismatch(), test_a_missing_image_is_missing_and_other_docker_failures_fail_closed(), test_a_missing_manifest_is_refused(), test_a_valid_manifest_names_the_immutable_reference() (+11 more)

### Community 198 - "test_agent_tools.py"
Cohesion: 0.14
Nodes (26): FakePort, make(), test_a_click_that_leaves_the_story_site_blocks_reading_until_reopened(), test_a_failed_login_is_reported_and_attempts_are_limited(), test_a_http_to_https_redirect_stays_on_the_story_site(), test_a_page_the_proxy_refused_is_reported_with_its_reason_not_hidden(), test_a_redirect_off_the_story_site_is_caught_by_open_itself(), test_an_invalid_or_failed_capture_is_a_fixed_code_not_an_image() (+18 more)

### Community 199 - "test_jira_architecture.py"
Cohesion: 0.10
Nodes (17): _imports(), test_application_depends_only_inward(), test_domain_has_no_http_or_web_imports(), test_httpx_is_a_runtime_dependency(), test_no_http_route_exposes_jira_rest(), test_no_http_write_calls_in_jira_integration(), test_public_surface_is_read_only(), test_the_reporter_only_adds_a_comment() (+9 more)

### Community 200 - "browser-image-release.yml"
Cohesion: 0.07
Nodes (28): concurrency, cancel-in-progress, group, defaults, run, BUILDX_NO_DEFAULT_ATTESTATIONS, REFERENCE, jobs (+20 more)

### Community 201 - "node-image-release.yml"
Cohesion: 0.07
Nodes (28): concurrency, cancel-in-progress, group, defaults, run, BUILDX_NO_DEFAULT_ATTESTATIONS, REFERENCE, jobs (+20 more)

### Community 202 - "GateStatus"
Cohesion: 0.18
Nodes (21): decide(), GateStatus, _filled(), _gate(), _replace(), test_a_blocked_mandatory_gate_is_blocked(), test_a_complete_local_pass_is_approved(), test_a_duplicate_gate_is_incomplete() (+13 more)

### Community 203 - "Duplex"
Cohesion: 0.08
Nodes (6): Duplex, _ProcessDuplex, Spawner, SubprocessSpawner, test_subprocess_spawner_exchanges_lines_with_a_real_process(), test_no_docker_client_environment_holds_the_token()

### Community 204 - "test_floci_bootstrap_resources.py"
Cohesion: 0.16
Nodes (17): _delete_bucket(), _delete_queues(), _delete_tables(), _describe(), _queue_attributes(), _run(), _script_env(), _snapshot() (+9 more)

### Community 205 - "test_repair_cycles.py"
Cohesion: 0.19
Nodes (20): assert_not_delivered(), automatic(), bad(), kinds(), run(), test_a_change_that_passes_first_time_spends_no_repair_cycle(), test_a_failed_run_still_records_its_usage(), implement() (+12 more)

### Community 206 - "model.py"
Cohesion: 0.10
Nodes (10): _junit(), _terraform(), AcceptanceCommandError, guard_argv(), SubprocessRunner, test_a_timeout_is_exit_124(), test_apply_push_and_vendor_hosts_are_refused(), test_catalog_commands_are_allowed_and_do_not_apply() (+2 more)

### Community 207 - "test_story_and_reporting.py"
Cohesion: 0.14
Nodes (17): acceptance_criteria(), CommentStatus, ReportOutcome, reporter(), test_a_permanent_comment_failure_is_reported_as_permanent(), test_a_retryable_comment_failure_is_reported_as_failed_not_raised(), test_acceptance_criteria_are_read_from_the_marked_section(), test_comment_post_failures_are_classified() (+9 more)

### Community 208 - "test_private_policy.py"
Cohesion: 0.13
Nodes (19): test_non_routable_and_translated_addresses_are_refused(), test_private_and_public_addresses_stay_allowed(), judged(), parse_policy(), policy_for(), test_a_named_host_cannot_move_to_other_private_addresses_during_the_session(), test_a_private_address_the_issue_does_not_name_is_refused(), test_a_target_of_the_issue_may_resolve_to_any_private_form() (+11 more)

### Community 209 - "pipeline.py"
Cohesion: 0.16
Nodes (14): CommandResult, _block(), _cases(), CommandRunner, _commands(), _configured(), _ensure_work(), _failed() (+6 more)

### Community 210 - "tools.py"
Cohesion: 0.13
Nodes (12): render(), lines(), render(), build_reference_tool(), fetch_reference(), build_search_tool(), one_line(), safe_code() (+4 more)

### Community 211 - "main.py"
Cohesion: 0.11
Nodes (12): add_acceptance_parser(), add_github_parser(), build_parser(), main(), add_mappings_parser(), run(), _report(), test_a_blocked_report_exits_1() (+4 more)

### Community 212 - "logged_in_driver"
Cohesion: 0.09
Nodes (11): _finish(), Browser, Cdp, Context, Log, logged_in_driver(), _new_page(), _noop() (+3 more)

### Community 213 - "ResolverEgress"
Cohesion: 0.15
Nodes (11): ResolverEgress, test_the_resolver_egress_proxy_is_bounded_in_cpu_swap_and_open_files(), Docker, PsDocker, test_a_missing_network_is_created_internal_and_proxy_failure_fails_closed(), test_an_empty_allow_list_is_rejected(), test_an_existing_routable_network_is_never_used(), test_egress_hosts_are_the_index_host_plus_the_pypi_file_host() (+3 more)

### Community 214 - "verify_run"
Cohesion: 0.21
Nodes (21): verify_run(), focus(), _baseline(), _extract(), test_1001_created_tests_and_a_600_character_id_pass(), test_a_baseline_frame_keeps_per_file_counts_ids_and_deselection(), test_a_config_change_that_deselects_more_is_blocked(), test_a_config_change_that_drops_an_unchanged_test_file_is_blocked() (+13 more)

### Community 215 - "WorkspaceHandle"
Cohesion: 0.14
Nodes (7): Future worker deployment (proposed, not implemented), ChangeLimits, WorkspaceHandle, _node_manifest_opaque(), Reporter, Runtime, SandboxStarter

### Community 216 - "JiraOutcomeReporter"
Cohesion: 0.11
Nodes (8): 9. Durable Jira reporting, _adf(), _adf_text(), _classify(), JiraOutcomeReporter, _retry_after(), jira_reporter(), test_adf_always_has_a_block_node_even_for_blank_text()

### Community 217 - "aws/variables.tf"
Cohesion: 0.16
Nodes (25): aws_instance.worker, data.aws_ssm_parameter.ubuntu, local.worker_environment, module.webhook, var.ami_id, var.app_env, var.associate_public_ip_address, var.aws_region (+17 more)

### Community 218 - "test_teardown_shield.py"
Cohesion: 0.15
Nodes (12): drain_teardowns(), tear_down(), _teardown_done(), Runtime, Sandboxes, test_a_second_cancellation_cannot_interrupt_the_teardown(), test_a_teardown_cut_off_by_cancellation_can_be_awaited_before_the_loop_closes(), test_both_steps_run_in_order() (+4 more)

### Community 219 - "_env.sh"
Cohesion: 0.15
Nodes (20): ensure_queue(), queue_attribute(), 10-sqs.sh script, 20-s3.sh script, create_table(), ensure_table(), gsi_layout(), 60-dynamodb.sh script (+12 more)

### Community 220 - "test_node_checks_docker.py"
Cohesion: 0.18
Nodes (15): _check(), baseline(), _docker(), docker_ready(), _pkg(), test_a_failing_lint_is_blamed_on_the_change_only_when_the_base_passes(), test_a_js_file_with_jsx_defers_to_the_repository_script(), test_a_jsx_change_is_judged_by_the_repository_lint_script_in_the_sandbox() (+7 more)

### Community 221 - "test_paths_fs_policy.py"
Cohesion: 0.13
Nodes (14): DirectoryBaseline, base(), test_a_fifo_in_a_tree_never_blocks_a_read_or_a_write(), test_create_never_overwrites_and_modify_needs_an_existing_file(), test_directory_baseline_refuses_symlinks_and_oversize_trees(), test_directory_baseline_streams_files_and_skips_git(), test_manifest_limits(), test_ordinary_paths_are_not_protected() (+6 more)

### Community 222 - "test_verify_cli.py"
Cohesion: 0.17
Nodes (12): hub(), run(), settings(), test_a_missing_or_invalid_pat_fails_without_echoing_it(), test_a_next_page_on_another_host_is_refused(), test_a_transport_failure_is_sanitised(), test_an_unparseable_next_link_is_a_typed_failure_without_a_traceback(), test_json_output_is_one_document_without_the_token() (+4 more)

### Community 224 - "Page"
Cohesion: 0.18
Nodes (17): fetch(), comment_page_items(), _internal_note(), collect_pages(), Page, _fetcher(), fetch(), test_collects_all_pages() (+9 more)

### Community 225 - "test_stored_target.py"
Cohesion: 0.18
Nodes (14): RefusingPublisher, run(), test_a_branch_pushed_by_an_earlier_delivery_run_is_still_named(), test_a_failure_after_the_branch_was_pushed_names_the_branch(), test_a_failure_before_any_branch_still_says_no_branch_exists(), test_a_grant_revoked_before_publishing_reaches_no_publisher(), test_a_grant_revoked_before_the_baseline_stops_without_a_workspace(), test_a_missing_write_permission_is_terminal_and_names_the_permission() (+6 more)

### Community 226 - "Multi-repository issues"
Cohesion: 0.09
Nodes (23): Choosing repositories: Summary keywords, Create a multi-repository issue, Cross-repository contracts, Declaration format, Description annotations (optional), Design, Example 1: one repository, Example 2: two independent repositories (+15 more)

### Community 227 - "jira.py"
Cohesion: 0.17
Nodes (14): adf(), sign(), test_altered_body_mismatch(), test_malformed_signature(), test_missing_signature(), test_rejects_short_secret(), test_unicode_payload_over_exact_utf8_bytes(), test_unsupported_method_fails_closed() (+6 more)

### Community 228 - "._facts"
Cohesion: 0.17
Nodes (4): _Facts, _load_json(), _requirement_names(), _table()

### Community 229 - "test_report_attachment_section.py"
Cohesion: 0.19
Nodes (11): AttachmentNote, attachment_report_section(), _shown_type(), _Attachments, _report(), _rig(), test_an_unreadable_manifest_does_not_block_the_report(), test_an_untrusted_mime_type_is_shown_only_as_a_plain_type() (+3 more)

### Community 230 - "safe_prose"
Cohesion: 0.13
Nodes (10): clarification_detail(), safe_prose(), test_a_dot_inside_a_name_is_not_a_sentence_end(), test_a_long_text_ends_after_its_last_whole_sentence(), test_a_text_that_fits_is_unchanged_apart_from_its_whitespace(), test_one_unbroken_token_is_cut_where_it_must_be(), test_other_sentence_ends_count(), test_secret_looking_text_is_shown_as_written_the_comment_is_not_scanned() (+2 more)

### Community 231 - "test_workspace_limits_docker.py"
Cohesion: 0.22
Nodes (13): assert_hardened(), Box, box(), _docker(), docker_ready(), inspect(), make(), sandbox() (+5 more)

### Community 232 - "test_architecture.py"
Cohesion: 0.17
Nodes (14): files(), imports(), test_github_adapters_use_rest_only_and_keep_the_token_out_of_urls_and_processes(), test_github_writes_never_merge_force_or_touch_other_verbs(), test_no_redis_and_no_static_allowlist(), test_nothing_imports_a_sql_driver_orm_or_migration_tool(), test_only_the_anthropic_and_bedrock_providers_exist(), test_sdk_imports_are_confined() (+6 more)

### Community 233 - "test_node_image_release_workflow.py"
Cohesion: 0.14
Nodes (16): _steps(), test_checkout_does_not_keep_the_token(), test_every_third_party_action_is_pinned_to_a_full_commit_sha(), test_exactly_one_published_digest_is_required(), test_it_deploys_nothing_approves_nothing_and_writes_to_no_repository(), test_it_runs_the_existing_harness_unchanged_and_requires_linux(), test_only_the_node_image_is_built_tagged_or_pushed(), test_the_evidence_is_kept_even_when_a_step_fails() (+8 more)

### Community 234 - "test_execution_references.py"
Cohesion: 0.20
Nodes (18): check(), run(), test_a_deleted_module_still_loaded_by_name_is_blocked(), test_a_hidden_assertion_or_an_aliased_block_is_not_evidence(), test_a_launch_inside_a_test_that_cannot_pass_is_not_evidence(), test_a_literal_dynamic_reference_links_the_module(), test_a_load_whose_failure_is_expected_or_swallowed_is_not_evidence(), test_a_test_helper_that_runs_the_command_counts() (+10 more)

### Community 236 - "Local end-to-end run: one real Jira issue, one command"
Cohesion: 0.10
Nodes (21): Approval signing key, Approvals, reports and failed jobs, Command reference, Dry run, then the real run, Duplicates, `.env` settings for a real run, Issue Summary, Jira issues, runs and results (+13 more)

### Community 237 - "doctor.py"
Cohesion: 0.20
Nodes (10): arch_label(), ca_status(), check_docker(), check_uv(), classify_error(), find_python(), find_tool(), main() (+2 more)

### Community 238 - "test_bedrock_proxy.py"
Cohesion: 0.17
Nodes (10): _docker(), _image(), MemoryStore, Proxy, proxy(), read_file(), settings(), test_a_stream_is_translated_into_bedrock_events() (+2 more)

### Community 239 - "test_jira_attachments.py"
Cohesion: 0.17
Nodes (11): _att(), _raw(), _reader(), test_attachment_metadata_is_kept_and_urls_are_dropped(), test_download_errors_map_to_jira_errors(), test_download_refuses_a_non_numeric_id_before_any_request(), test_download_timeouts_are_retried_then_raised_as_retryable(), test_download_uses_the_id_path_redirect_false_and_auth() (+3 more)

### Community 240 - "run"
Cohesion: 0.17
Nodes (18): make_open(), run(), test_a_failed_navigation_leaves_the_page_untrusted(), test_a_page_that_moved_by_itself_is_noticed_before_the_next_command(), test_a_secret_is_never_typed_into_a_page(), test_a_secret_split_over_several_fills_is_caught(), test_click_fill_select_scroll_pass_their_arguments_and_the_action_timeout(), test_login_uses_only_a_listed_reference_and_never_shows_a_value() (+10 more)

### Community 241 - "checkpointer.py"
Cohesion: 0.12
Nodes (9): 9.1 Options, 9.2 DynamoDBSaver facts (source at tag 1.3.0), 9.3 Verified on Floci (2026-11-27, scratch venv, no project files changed), 9.4 Configuration (approved), 9. LangGraph checkpointer, checkpoint_serde(), checkpoint_ttl_seconds(), dynamodb_checkpointer() (+1 more)

### Community 242 - "test_checkpointer.py"
Cohesion: 0.17
Nodes (11): _build(), _plan(), RecordingSaver, test_a_checkpoint_with_an_implementation_plan_round_trips_without_a_warning(), test_the_built_saver_uses_the_allow_listed_serializer_everywhere(), test_the_checkpoint_serializer_allows_the_app_schema_types_explicitly(), test_the_checkpoint_ttl_follows_acca_checkpoint_ttl_days(), test_the_local_saver_uses_the_app_session_and_the_floci_endpoint_for_s3() (+3 more)

### Community 243 - "test_execution_image_release_workflow.py"
Cohesion: 0.15
Nodes (14): _steps(), test_checkout_does_not_keep_the_token(), test_every_third_party_action_is_pinned_to_a_full_commit_sha(), test_exactly_one_published_digest_is_required(), test_it_deploys_nothing_approves_nothing_and_writes_to_no_repository(), test_it_runs_the_existing_harness_unchanged_and_requires_linux(), test_the_evidence_is_kept_even_when_a_step_fails(), test_the_image_is_built_once_and_only_in_the_publish_job() (+6 more)

### Community 244 - "worker.tf"
Cohesion: 0.16
Nodes (18): aws_iam_instance_profile.worker, aws_iam_role_policy_attachment.worker_ssm, aws_iam_role.worker, aws_s3_object.source, aws_security_group.worker, aws_vpc_security_group_egress_rule.worker, data.aws_iam_policy_document.assume_ec2, data.aws_partition.current (+10 more)

### Community 245 - "check_execution_image.py"
Cohesion: 0.21
Nodes (9): build_argv(), ca_file(), _dotenv_value(), expected_protocol(), image_protocol(), inspect_image(), main(), resolve_image() (+1 more)

### Community 246 - "browser_for_phase"
Cohesion: 0.16
Nodes (9): BrowserProvider, browser_for_phase(), _target_hosts(), _events(), test_a_cleanup_failure_after_the_agent_finished_is_still_closed_and_finished(), test_a_finished_run_logs_started_with_sorted_hosts_then_closed(), test_a_session_that_cannot_start_logs_neither_started_nor_closed(), test_an_agent_failure_is_logged_as_not_finished_and_still_propagates() (+1 more)

### Community 247 - "test_jira_report_dynamo.py"
Cohesion: 0.16
Nodes (9): rig(), test_a_permanent_failure_is_recorded_once(), test_a_report_is_stored_before_the_post_and_settles_out_of_the_retry_index(), test_a_stale_claim_is_recovered_once_and_concurrent_claims_get_one_winner(), test_cancel_settles_only_a_pending_report(), test_requeue_refuses_a_cancelled_report(), test_requeue_sends_only_a_permanent_failure_back_to_the_retry_index(), test_transient_rounds_are_retried_from_the_index_and_bounded() (+1 more)

### Community 248 - ".check"
Cohesion: 0.18
Nodes (12): bad(), Finding, check(), test_a_script_command_cannot_use_the_network(), test_brackets_stay_refused_where_a_rule_has_no_use_for_them(), test_everything_else_is_refused(), test_framework_route_paths_are_allowed_for_the_syntax_check(), test_route_path_characters_do_not_open_the_policy() (+4 more)

### Community 249 - "map_keywords"
Cohesion: 0.18
Nodes (8): map_keywords(), _single_repository(), item(), test_an_unknown_keyword_refuses_the_whole_story(), test_one_unusable_mapping_refuses_the_whole_story(), test_repositories_follow_the_declared_order_not_the_stored_order(), test_the_snapshot_round_trips(), test_two_keywords_of_one_repository_make_one_repository()

### Community 250 - "to_rich_text"
Cohesion: 0.29
Nodes (17): to_rich_text(), _doc(), _p(), _t(), test_depth_limit_does_not_recurse_forever(), test_injection_text_is_plain_data(), test_inline_nodes(), test_lists_code_rule_and_breaks() (+9 more)

### Community 251 - "test_browser_login_redirect_docker.py"
Cohesion: 0.19
Nodes (11): bodies(), login(), _requirements(), test_a_307_or_308_answer_to_the_login_post_never_repeats_the_password(), test_a_get_redirect_chain_to_a_state_changing_path_never_reaches_it(), test_a_redirect_of_the_login_post_to_a_state_changing_path_is_not_followed(), test_a_second_submit_button_with_a_state_changing_query_makes_it_no_login_form(), test_the_plain_login_still_signs_in_with_exactly_one_post() (+3 more)

### Community 252 - "Advanced: the default is fine"
Cohesion: 0.11
Nodes (15): 6.1 Approval gates, Advanced: the default is fine, Agent loop semantics, Budgets and limits, Common (all processes), GitHub, Jira REST, Lambda webhook intake (+7 more)

### Community 253 - "publish"
Cohesion: 0.12
Nodes (18): BUILDX_NO_DEFAULT_ATTESTATIONS, REFERENCE, jobs, publish, verify, reference, contents, packages (+10 more)

### Community 254 - "publish"
Cohesion: 0.12
Nodes (18): BUILDX_NO_DEFAULT_ATTESTATIONS, REFERENCE, jobs, publish, verify, reference, contents, packages (+10 more)

### Community 255 - "acceptance/report.py"
Cohesion: 0.22
Nodes (12): AcceptanceReport, _actual(), build_report(), _focus(), _gate(), _handoff(), _matrix(), _passed() (+4 more)

### Community 256 - "test_issue_targets.py"
Cohesion: 0.17
Nodes (10): StoryBrowserTarget, with_browser_targets(), story(), test_a_documentation_link_in_the_environment_field_is_not_a_target(), test_a_url_in_the_environment_field_is_a_target(), test_an_ordinary_international_name_is_still_accepted(), test_every_issue_type_keeps_its_environment_field(), test_targets_of_both_fields_are_merged_and_deduplicated() (+2 more)

### Community 257 - "parse_task_options"
Cohesion: 0.25
Nodes (11): parse_task_options(), TaskOptionError, checkboxes(), issue_with(), test_a_value_that_is_not_an_option_list_is_refused(), test_an_unknown_label_is_a_typed_refusal(), test_free_text_in_the_description_is_never_an_option(), test_missing_null_or_empty_is_no_option_so_no_tests() (+3 more)

### Community 258 - "BrowserSessionError"
Cohesion: 0.18
Nodes (3): BrowserSessionError, _ro_mount(), test_runner_stderr_is_logged_as_a_size_never_as_text()

### Community 259 - "._serve"
Cohesion: 0.18
Nodes (5): _close(), close_response_head(), _Flow, log(), _pipe()

### Community 260 - "test_command_policy.py"
Cohesion: 0.22
Nodes (15): check(), test_allowed_commands(), test_bad_cwd(), test_cross_family_executables_are_rejected(), test_cwd_ok(), test_denied_commands(), test_empty_argv(), test_environment_is_allow_listed() (+7 more)

### Community 261 - "DynamoDB data model, job model and checkpointer"
Cohesion: 0.12
Nodes (17): 10.1 DynamoDB (`docs/services/dynamodb.md` at 2.5.0), 10.2 SQS and S3 (used by the job model and artifact store), 10.3 Bedrock Runtime (`docs/services/bedrock-runtime.md` at 2.5.0), 10.4 Gaps to design and test around, 10. Floci 2.5.0 verification, 11. LLM modes, 12. Where data lives, 13. Cost (+9 more)

### Community 262 - "with"
Cohesion: 0.15
Nodes (17): GITHUB_TOKEN, IMAGE_PIN_SOURCE, steps, env, id, if, name, run (+9 more)

### Community 263 - "with"
Cohesion: 0.15
Nodes (17): GITHUB_TOKEN, IMAGE_PIN_SOURCE, steps, env, id, if, name, run (+9 more)

### Community 264 - "with"
Cohesion: 0.15
Nodes (17): GITHUB_TOKEN, IMAGE_PIN_SOURCE, steps, env, id, if, name, run (+9 more)

### Community 265 - "with"
Cohesion: 0.15
Nodes (17): GITHUB_TOKEN, IMAGE_PIN_SOURCE, steps, env, id, if, name, run (+9 more)

### Community 266 - "floci"
Cohesion: 0.12
Nodes (16): name, name, FLOCI_SERVICES_DOCKER_NETWORK, FLOCI_SERVICES_UI_ENABLED, container_name, environment, networks, ports (+8 more)

### Community 267 - "Result"
Cohesion: 0.27
Nodes (3): BrowserDriver, _dispatch(), _parse_args()

### Community 268 - "test_settings_docs.py"
Cohesion: 0.22
Nodes (13): configuration_rows(), documented_names(), env_name(), example_blocks(), secret_names(), setting_names(), test_env_example_assigns_a_short_list_of_settings_once_each(), test_env_example_offers_the_optional_settings_commented_out() (+5 more)

### Community 269 - "ADR-010: Dynamic dependency provisioning by trusted infrastructure"
Cohesion: 0.12
Nodes (16): ADR-010: Dynamic dependency provisioning by trusted infrastructure, Alternatives, Amendment: manifest discovery (2026-12-04), Context, Decision, Hardening and verified behaviour (2026-11-26), Implemented form, Interim change already made (within current C2) (+8 more)

### Community 270 - "build_cost_reporter"
Cohesion: 0.12
Nodes (10): Bedrock (staging and production), Bedrock through Floci (local only): provider `bedrock-floci`, Compatibility test, Limitations, LLM API usage and cost tracking, Pricing, Provider and model, Reports (+2 more)

### Community 271 - "Operations runbook: local commands and troubleshooting"
Cohesion: 0.12
Nodes (16): 1. Daily commands, 3. How to read a failed issue, 4. Issue attachments: skipped files and attachment failures, 5. Why the draft PR line can be empty in `run-issue`, 6. Workspace limits and the workspace reaper, 7. Agent loop: repair cycles, budgets and retries, 8. Review revisions (`/revise`, ADR-022), Commit identity (+8 more)

### Community 272 - "S2138: dynamic browser access (architecture)"
Cohesion: 0.12
Nodes (16): 10. Downloads and uploads, 11. Events, 12. Limitations (stated up front), 13. Official documentation checked (and what it changed), 16. Security close-out (read-only browsing and denied host addresses), 18. AWS deployment notes (browser), 1. Goal and non-goals, 20. Combined Python + browser boundary review (policy changes) (+8 more)

### Community 273 - "linux-sandbox-acceptance.yml"
Cohesion: 0.12
Nodes (15): runs-on, timeout-minutes, concurrency, cancel-in-progress, group, defaults, run, jobs (+7 more)

### Community 274 - "aws/__init__.py"
Cohesion: 0.17
Nodes (6): test_application_clients_list_tables_on_floci(), _clients(), _require_floci(), test_bootstrapped_floci_stays_on_loopback_and_round_trips(), _ttl(), floci_reachable()

### Community 275 - "Any"
Cohesion: 0.12
Nodes (6): test_clicks_on_sensitive_controls_are_refused_for_a_human(), test_commands_are_serialised_so_a_click_cannot_race_a_fill(), call(), test_invalid_arguments_never_reach_the_browser(), test_runtime_errors_become_fixed_codes(), SecretPort

### Community 276 - "JobRetryableError"
Cohesion: 0.19
Nodes (7): 6.2 Refusal, retry and failure paths, 6. End-to-end workflow, 5.4 Retries and failure, Failure, retry and idempotency, JobRetryableError, DeliveryOutcomeUnknownError, FailureReportError

### Community 277 - "Getting started: setup and run"
Cohesion: 0.13
Nodes (15): 10. Local POC demo on Floci, 1. Prerequisites, 2. Install and configure, 3. Local AWS (Floci), images and the webhook Lambda, 4. Jira webhook, 5. Choose repositories (no registration), 6. Run the worker, 7. Create an issue (+7 more)

### Community 278 - "steps"
Cohesion: 0.13
Nodes (15): steps, IMAGE_PIN_SOURCE, REQUIRE_DOCKER, env, if, name, run, uses (+7 more)

### Community 279 - "esm/package.json"
Cohesion: 0.15
Nodes (11): yocto-queue, ms, q, dependencies, ms@2.1.3, yocto-queue@1.1.1, ms, name (+3 more)

### Community 280 - "_write"
Cohesion: 0.24
Nodes (12): _bytes(), _excluded(), inventory_dependency_files(), run(), test_depth_limit(), test_discovery_carries_the_inventory_and_selection_is_unchanged(), test_excluded_directories_and_environment_files_are_recorded(), test_invalid_root_never_raises() (+4 more)

### Community 281 - "test_node_lock.py"
Cohesion: 0.33
Nodes (11): entry(), lock(), refusal(), test_a_bundled_package_without_a_source_is_part_of_its_parent(), test_a_link_a_workspace_and_an_entry_without_a_source_are_refused(), test_a_lock_larger_than_the_limit_is_refused(), test_a_malformed_lock_is_refused(), test_a_missing_or_weak_integrity_is_refused() (+3 more)

### Community 282 - "test_usage_items.py"
Cohesion: 0.22
Nodes (8): _call(), _key(), _no_sleep(), stubbed(), test_a_corrupt_item_names_the_attribute_only(), test_items_round_trip_with_sql_column_limits_and_rounding(), test_keys_still_unprocessed_after_the_retries_fail(), test_unprocessed_keys_are_sent_again()

### Community 283 - "._generate"
Cohesion: 0.15
Nodes (3): _bedrock_error(), _generate(), _generate()

### Community 284 - "ADLC: High-Level Design"
Cohesion: 0.14
Nodes (14): 10. Known limitations, 11. Deferred decisions (not implemented), 12. Last verified, 1. Purpose, 2. Scope, 3. System overview, 4. System context, 5. Container and runtime architecture (+6 more)

### Community 286 - "good_capture"
Cohesion: 0.20
Nodes (10): good_capture(), test_a_screenshot_that_could_not_be_saved_says_so_and_never_claims_evidence(), test_distinct_screenshots_are_capped_per_phase(), test_screenshot_returns_a_real_image_block_and_a_short_text_never_base64_text(), test_a_different_screenshot_is_logged_with_the_next_image_number(), capture(), test_a_screenshot_logs_which_image_went_to_the_model_and_where_it_was_kept(), test_an_identical_screenshot_is_not_logged_as_sent_twice() (+2 more)

### Community 287 - "Code graph (Graphify)"
Cohesion: 0.15
Nodes (12): Changing the Graphify version, CI validation (opt-in), Code graph (Graphify), Commands, Limits, Merge conflicts, Normal use, Required check (administrators) (+4 more)

### Community 288 - "test_default_on.py"
Cohesion: 0.21
Nodes (4): settings(), test_a_deployment_that_configured_no_browser_image_starts_without_a_browser(), test_an_issue_without_a_website_never_needs_the_browser_image(), test_the_browser_is_on_by_default()

### Community 289 - "local/main.tf"
Cohesion: 0.27
Nodes (9): aws_dynamodb_table.local, aws_s3_bucket.artifacts, aws_sqs_queue.jobs, aws_sqs_queue.jobs_dlq, Terraform module: infra/terraform/local, local.dynamodb_tables, local.prefix, provider.aws (+1 more)

### Community 290 - "ts/package.json"
Cohesion: 0.20
Nodes (11): @types/node, typescript, devDependencies, @types/node@22.9.0, typescript@5.6.3, name, private, scripts (+3 more)

### Community 291 - "adf.py"
Cohesion: 0.41
Nodes (7): _attr(), _blocks(), _children(), _inline(), _list(), _render(), _State

### Community 292 - "tests/conftest.py"
Cohesion: 0.24
Nodes (6): _isolated_cwd(), _no_real_github_or_jira(), guarded(), guarded_async(), _refuse_vendors(), settings()

### Community 293 - "test_e2e_support.py"
Cohesion: 0.26
Nodes (5): _docker(), ready(), test_a_live_sandbox_is_a_skip_with_a_reason(), test_everything_ready_means_no_skip(), test_missing_prerequisites_are_skips_with_a_reason()

### Community 294 - "test_mappings_cli.py"
Cohesion: 0.44
Nodes (8): listed(), run(), table(), test_a_second_add_fails_and_keeps_the_first(), test_add_list_update_disable_and_enable(), test_an_invalid_keyword_and_an_empty_update_are_refused(), test_an_invalid_repository_is_never_stored(), test_an_unknown_keyword_fails_and_creates_nothing()

### Community 295 - "test_manifest_generated_output.py"
Cohesion: 0.41
Nodes (9): test_a_symlinked_target_still_fails_closed(), test_a_target_the_baseline_tracks_is_walked(), test_a_target_without_a_pom_beside_it_and_other_families_are_walked(), test_build_output_alone_crosses_the_entry_cap_without_the_rule(), test_build_output_is_not_counted_toward_the_byte_cap(), test_build_output_is_not_counted_with_the_rule(), test_without_the_rule_the_manifest_is_unchanged(), _tree() (+1 more)

### Community 296 - "base64"
Cohesion: 0.29
Nodes (4): BasicAuthenticator, test_basic_header(), test_headers_returns_a_copy(), test_repr_and_str_never_expose_credentials()

### Community 297 - "Docker debugging"
Cohesion: 0.18
Nodes (10): AWS CLI against Floci (read-only checks), Compose: status and logs, ctop (live resource use), dive (image layers), Docker debugging, Floci web console, lazydocker (terminal UI), Sandboxes and other worker containers: safe filters (+2 more)

### Community 298 - "execution-image-release.yml"
Cohesion: 0.18
Nodes (10): concurrency, cancel-in-progress, group, defaults, run, name, on, workflow_dispatch (+2 more)

### Community 299 - "java-image-release.yml"
Cohesion: 0.18
Nodes (10): concurrency, cancel-in-progress, group, defaults, run, name, on, workflow_dispatch (+2 more)

### Community 300 - "ADLC"
Cohesion: 0.18
Nodes (11): ADLC, Documentation, End-to-end flow, Features, Not built yet, Opt-in and opt-out, Pending testing, Quick start (+3 more)

### Community 301 - "build_delivery_publishers"
Cohesion: 0.24
Nodes (4): DeliveryPublisher, DeliveryPublishers, build_delivery_publishers(), publishers()

### Community 302 - "egress_proxy.py"
Cohesion: 0.33
Nodes (6): decide(), global_addresses(), handle(), log(), main(), pipe()

### Community 303 - "test_workflow_attachments.py"
Cohesion: 0.25
Nodes (4): _JiraWithAttachments, _record(), test_both_phases_receive_the_validated_attachments_downloaded_once(), test_without_a_collector_the_story_is_text_only_as_before()

### Community 304 - "GitHub setup (personal access token)"
Cohesion: 0.20
Nodes (10): Classic tokens, Create the token, Diagnosing GitHub permission errors, GitHub setup (personal access token), Give it to the worker, How the platform uses the token, Limitations, Live authorisation (how a repository becomes allowed) (+2 more)

### Community 305 - "images"
Cohesion: 0.20
Nodes (9): defaultDockerImage, images, architecture, creationDate, description, dockerImage, guestRuntime, imageId (+1 more)

### Community 306 - "build_attachment_collector"
Cohesion: 0.29
Nodes (6): model_supports_attachments(), build_attachment_collector(), _settings(), test_an_unknown_allowed_type_is_a_configuration_error(), test_disabled_or_without_jira_rest_there_is_no_collector(), test_limits_come_from_settings_and_never_exceed_the_artifact_limit()

### Community 308 - "cjs/package.json"
Cohesion: 0.22
Nodes (9): dependencies, ms@2.1.3, ms, main, name, private, scripts, lint (+1 more)

### Community 310 - "test_opaque_entries.py"
Cohesion: 0.36
Nodes (5): _plan(), _run(), test_a_plan_test_path_under_an_opaque_entry_fails_before_any_agent_work(), test_a_plan_touching_an_opaque_path_fails_before_any_agent_work(), test_a_repository_with_opaque_entries_is_worked_on_and_reaches_final_approval()

### Community 311 - "test_java_command_policy.py"
Cohesion: 0.36
Nodes (7): check(), test_a_java_command_cannot_use_the_network(), test_everything_else_is_refused(), test_other_toolchains_do_not_allow_maven(), test_the_allowed_java_commands(), test_the_java_toolchain_does_not_allow_other_commands(), test_the_kind_must_match_the_rule()

### Community 312 - "_snap"
Cohesion: 0.24
Nodes (8): _snap(), test_monitor_prints_changes_and_stops_at_a_terminal_state(), no_sleep(), test_monitor_stops_at_the_timeout_and_on_a_refused_intake(), blocked(), planning(), failed(), monitor()

### Community 313 - "Architecture"
Cohesion: 0.22
Nodes (9): Architecture, Attempt states, Components, Components, Flow, Issue attachments, Multi-repository issues and research, State and persistence (+1 more)

### Community 314 - "Automated Jira-to-draft-PR pipeline"
Cohesion: 0.22
Nodes (9): Automated Jira-to-draft-PR pipeline, Automatic policy gates, Configuration (production-like), Flow, Jira reporting, LLM cost, Onboarding a repository (no registration, no redeploy), Several repositories in one issue (+1 more)

### Community 315 - "Java execution (Maven only, JDK 21)"
Cohesion: 0.22
Nodes (9): Command selection (deterministic, nothing invented), Deferred and known limits, Dependencies: an offline repository bundle, no lockfile, Image (JDK 21, Maven 3.9.16), Java execution (Maven only, JDK 21), Release and acceptance, Scope, Security (+1 more)

### Community 316 - "Node.js execution (JavaScript and TypeScript, npm only)"
Cohesion: 0.22
Nodes (9): Acceptance, Command selection (deterministic, nothing invented), Deferred and known limits, Image (Node 24), Node.js execution (JavaScript and TypeScript, npm only), Scope, Security, Tests: always NOT RUN (+1 more)

### Community 317 - "Python execution and documentation research"
Cohesion: 0.22
Nodes (9): A repository that is already red (baseline attribution), Allowed commands, Dependency preparation (ADR-010), Documentation research (harness side), Execution image, Pytest plugins and validation outcomes, Python execution and documentation research, Sandbox (+1 more)

### Community 318 - "Jira webhook setup"
Cohesion: 0.22
Nodes (9): Jira webhook setup, Local POC demo on Floci, Reporting (optional), Repository declaration in the Summary, Request contract, Responses and duplicate behaviour, Review revisions (`/revise`), Task option: Add tests (optional) (+1 more)

### Community 319 - "scripts/package.json"
Cohesion: 0.28
Nodes (8): bufferutil, esbuild, dependencies, bufferutil@4.0.8, esbuild@0.24.0, name, private, version

### Community 320 - "docker/__init__.py"
Cohesion: 0.28
Nodes (3): test_ordinary_paths_are_not_state_changing(), test_state_changing_paths_are_recognised_after_percent_decoding(), test_the_small_png_chunks_have_fixed_sizes_so_nothing_hides_in_them()

### Community 321 - "compilerOptions"
Cohesion: 0.22
Nodes (8): compilerOptions, module, noEmit, skipLibCheck, strict, target, types, include

### Community 322 - "Deploy ACCA"
Cohesion: 0.25
Nodes (8): 1. Test the whole stack locally on Floci, 2. What you need for AWS, 3. Apply, 4. Set the secrets, 5. Check, 6. Update and destroy, A real run on the local instance (optional; calls Jira, GitHub and a paid model), Deploy ACCA

### Community 323 - "Dynamic dependency provisioning"
Cohesion: 0.25
Nodes (8): Container lifecycle, Dynamic dependency provisioning, Failure codes, Flow, Opaque manifests, Packages that cannot be obtained, Supply chain, Workspace cleanup is a different mechanism

### Community 324 - "How the project works (end to end)"
Cohesion: 0.25
Nodes (8): Components, How the project works (end to end), Local run from a fresh clone, Multi-repository issue, Optional: investigate a website the issue names, Safety in one place, Single-repository issue, Where to go next

### Community 325 - "execution/browser/__init__.py"
Cohesion: 0.32
Nodes (3): make(), test_a_hostile_value_stays_one_argument(), test_deny_additions_become_flag_value_pairs()

### Community 330 - "test_a_timeout_is_failed_and_its_container_removed"
Cohesion: 0.29
Nodes (4): _docker(), docker_ready(), _left(), test_a_timeout_is_failed_and_its_container_removed()

### Community 332 - "test_a_validation_command_over_the_entry_cap_fails_without_a_repair"
Cohesion: 0.33
Nodes (4): small(), test_a_breach_during_implementation_cancels_the_agent_and_fails_the_attempt(), test_a_validation_command_over_the_entry_cap_fails_without_a_repair(), flood()

### Community 333 - "AWS deployment readiness"
Cohesion: 0.33
Nodes (6): 1. What is proven locally, 2. Service-to-component map, 3. What a real deployment still needs (needs approval), 4. Floci gaps to remember, AWS deployment readiness, Cost (summary)

### Community 334 - "ADR-015: DynamoDB, SQS and S3 as the application's persistence"
Cohesion: 0.33
Nodes (6): ADR-015: DynamoDB, SQS and S3 as the application's persistence, Bedrock through Floci: canary (2026-11-27, owner-approved), Consequences, Context, Decision, Rejected alternatives

### Community 335 - "floci"
Cohesion: 0.33
Nodes (5): FLOCI_SERVICES_EC2_IMAGE_CATALOG_PATH, environment, volumes, services, floci

### Community 339 - "test_check_image_present_reads_the_result_protocol_label"
Cohesion: 0.40
Nodes (3): test_check_image_present_never_pulls(), fake_run(), test_check_image_present_reads_the_result_protocol_label()

### Community 340 - "ADR-012: LLM usage and cost ledger"
Cohesion: 0.40
Nodes (4): ADR-012: LLM usage and cost ledger, Consequences, Context, Decision

### Community 341 - "ADR-014: Floci as the local AWS emulator"
Cohesion: 0.40
Nodes (5): ADR-014: Floci as the local AWS emulator, Consequences, Context, Decision, Rejected alternatives

### Community 342 - "ADR-017: Jira Story attachments as multimodal agent input"
Cohesion: 0.40
Nodes (5): ADR-017: Jira Story attachments as multimodal agent input, Alternatives rejected, Consequences, Context, Decision

### Community 343 - "ADR-021: Owner-scoped credentials and Jira-field-authoritative repository selection"
Cohesion: 0.40
Nodes (5): ADR-021: Owner-scoped credentials and Jira-field-authoritative repository selection, Consequences, Context, Decision, GitHub App (future, out of scope)

### Community 344 - "ADR-023: The Jira Summary's keywords select repositories through a mapping table"
Cohesion: 0.40
Nodes (5): ADR-023: The Jira Summary's keywords select repositories through a mapping table, Consequences, Context, Decision, Relation to ADR-020

### Community 345 - "ADR-024: Platform-owned test result capture"
Cohesion: 0.40
Nodes (4): ADR-024: Platform-owned test result capture, Consequences, Context, Threat model and what stays open

### Community 346 - "reference_sources.yaml"
Cohesion: 0.50
Nodes (3): allowed_hosts, secondary_hosts, version

### Community 348 - "Architecture documentation"
Cohesion: 0.50
Nodes (4): Architecture documentation, Diagrams, Last verified, Regenerating the diagrams

### Community 349 - "ADR-013-multi-repository-fan-out.md"
Cohesion: 0.50
Nodes (3): ADR-013: Multi-repository Stories by parent/child fan-out, Decision, Rejected alternatives

### Community 350 - "ADR-018: Host-bound browser credentials, a single login POST, screenshots the model can see, browser evidence"
Cohesion: 0.50
Nodes (4): ADR-018: Host-bound browser credentials, a single login POST, screenshots the model can see, browser evidence, Consequences, Context, Decision

### Community 351 - "ADR-019: Live PAT repository resolution"
Cohesion: 0.50
Nodes (4): ADR-019: Live PAT repository resolution, Consequences, Context, Decision

### Community 352 - "ADR-022: Same-PR review revisions triggered by a Jira comment"
Cohesion: 0.50
Nodes (4): ADR-022: Same-PR review revisions triggered by a Jira comment, Consequences, Context, Decision

### Community 354 - "ADR-020: Repository registry removed"
Cohesion: 0.67
Nodes (3): ADR-020: Repository registry removed, Consequences, Context

## Knowledge Gaps
- **17 isolated node(s):** `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_DEFAULT_REGION`, `AWS_REGION`, `AWS_CONFIG_FILE` (+12 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 4480 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **96 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Settings` connect `Settings` to `Coordinator`, `CodeChangeService`, `test_llm_provider.py`, `cli/mappings.py`, `test_coding_agent.py`, `json`, `DependencyPolicyError`, `test_lambda_handler.py`, `build_cost_reporter`, `PriceTable`, `Architecture decisions (owner-approved 2026-11-25)`, `test_settings_docs.py`, `receive.py`, `agent.py`, `aws/__init__.py`, `safety.py`, `S3ArtifactStore`, `ListBaseline`, `DynamoWebhookRepository`, `test_execution_image.py`, `release_manifest.py`, `require_execution_image`, `composition.py`, `deploy_webhook_lambda_floci.py`, `test_pipeline_floci.py`, `test_branch_format.py`, `ConfigurationError`, `test_default_on.py`, `test_usage_items.py`, `test_portable_paths.py`, `tests/conftest.py`, `unit/test_composition.py`, `test_jira_webhook_simulator.py`, `test_run_issue.py`, `test_resolver_tls.py`, `attachments.py`, `build_delivery_publishers`, `test_closeout_regressions.py`, `test_slice4_config.py`, `GitHub setup (personal access token)`, `test_browser_release.py`, `build_attachment_collector`, `GitHubTokenAuth`, `test_settings.py`, `run_issue.py`, `test_pipeline.py`, `test_model_fallback.py`, `test_checkpointer_dynamo.py`, `lambda_handler.py`, `test_token.py`, `test_operations.py`, `test_release_enforcement.py`, `worker_app`, `test_agent_integration.py`, `config.py`, `GateStatus`, `Any`, `test_private_policy.py`, `pipeline.py`, `ChangeConflictError`, `test_aws_terraform.py`, `jira/errors.py`, `test_verify_cli.py`, `operations.py`, `test_browser_e2e_offline.py`, `test_java_image.py`, `test_maven_dependency_preparer.py`, `test_bedrock_proxy.py`, `checkpointer.py`, `test_node_image.py`, `test_checkpointer.py`, `env_contract.py`, `test_workspace_reaper_dynamo.py`, `test_reference_hosts.py`, `Advanced: the default is fine`, `fake_github.py`?**
  _High betweenness centrality (0.027) - this node is a cross-community bridge._
- **Are the 206 inferred relationships involving `Settings` (e.g. with `2.3 Configuration loading` and `Configuration (environment contract)`) actually correct?**
  _`Settings` has 206 INFERRED edges - model-reasoned connections that need verification._
- **What connects `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_DEFAULT_REGION` to the rest of the system?**
  _17 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `workspaces/models.py` be split into smaller, more focused modules?**
  _Cohesion score 0.012937034307704905 - nodes in this community are weakly interconnected._
- **Why does `JiraCloudIssueReader` connect `jira/errors.py` to `Page`, `Coordinator`, `test_jira_architecture.py`, `json_response`, `workflow.py`, `test_jira_attachments.py`, `build_attachment_collector`, `test_pipeline_floci.py`, `composition.py`, `jira/models.py`?**
  _High betweenness centrality (0.026) - this node is a cross-community bridge._
- **Are the 16 inferred relationships involving `Table` (e.g. with `DynamoChangeUnitOfWork` and `DynamoJiraReportStore`) actually correct?**
  _`Table` has 16 INFERRED edges - model-reasoned connections that need verification._
- **Should `Coordinator` be split into smaller, more focused modules?**
  _Cohesion score 0.02521582207481832 - nodes in this community are weakly interconnected._