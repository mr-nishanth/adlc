# Graph Report - ai-code-change-agent

## Corpus Check
- 721 files · ~676,159 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 23 file(s) not represented in the graph (top: (none) 12, .tftpl 3, .example 2)

## Summary
- 15123 nodes · 51013 edges · 421 communities (323 shown, 98 thin omitted)
- Extraction: 84% EXTRACTED · 16% INFERRED · 0% AMBIGUOUS · INFERRED: 8276 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- typing
- Outcome
- RepositorySelectionError
- CodeChangeAttempt
- json
- composition.py
- test_multirepo.py
- change_store.py
- DependencyPolicyError
- steps.py
- DependencyRequest
- test_review_fixes.py
- keys.py
- attachments.py
- CheckKind
- validation/schemas.py
- test_workspace_limits.py
- CodeChangeService
- test_run_issue.py
- FileChange
- Coordinator
- Job
- StepResult
- ArtifactKind
- ValidationReport
- ArtifactScope
- test_slice5_security_fixes.py
- publish_rig
- test_pipeline_floci.py
- MemoryChanges
- LocalFilesystemArtifactStore
- ListBaseline
- uuid
- usage_store.py
- ProcessResult
- publisher.py
- test_coding_agent.py
- GitHubTokenAuth
- agent.py
- browser_tools.py
- command_policy.py
- os
- BaselineError
- browser/runner.py
- test_session.py
- httpx
- test_linux_sandbox_acceptance_script.py
- test_dependency_inventory.py
- deploy_webhook_lambda_floci.py
- inventory.py
- test_credentials.py
- make_rig
- test_dead_jobs.py
- DependencyFailureCode
- ReferenceRefusedError
- CommandRecord
- dynamo.py
- DestinationPolicy
- CheckStatus
- DockerSandbox
- operations.py
- Worker
- test_token.py
- browser/test_evidence.py
- test_operations.py
- test_baseline_reader.py
- DynamoSqsJobQueue
- test_revision_slots.py
- WorkspaceHandle
- run_launcher
- MetadataVerifier
- test_browser_e2e_local.py
- AttemptStatus
- test_engine_evidence.py
- ApprovalGate
- ReviseHandler
- test_outcome_classification.py
- delivered
- ImplementationPlan
- test_pytest_env.py
- run_issue.py
- ArtifactMeta
- node.py
- test_browser_e2e_offline.py
- test_revision_dynamo.py
- targets.py
- DockerWorkspaceRuntime
- test_workspace_reaper.py
- ParentStatus
- release_manifest.py
- profile.py
- cli/mappings.py
- test_source_coverage.py
- JiraHttpClient
- ArtifactService
- test_lambda_package.py
- test_jira_webhook_simulator.py
- canonical_host
- collector.py
- BrowserSession
- Settings
- test_reference_hosts.py
- make_client
- test_lambda_handler.py
- test_llm_provider.py
- test_node_image.py
- CredentialStore
- test_preflight.py
- FakeGitHub
- test_linux_sandbox_acceptance.py
- test_dependency_selection.py
- env_contract.py
- test_attachment_requests.py
- ._run
- pytest
- test_result_capture_fix_wave2.py
- aws_lambda_function.webhook
- test_execution_adapters.py
- test_result_capture.py
- test_queue_stubbed.py
- test_publisher_revision.py
- mapper.py
- test_slice4_config.py
- test_image_identity.py
- FakeDriver
- AI Code Change Agent: Low-Level Design
- source_coverage.py
- DurableJiraReporter
- subprocess
- prompts.py
- test_intake_resolution.py
- safety.py
- test_reference_search.py
- Result
- JiraIssue
- test_delivery_evidence.py
- test_makefile.py
- aws_local_test.py
- json_response
- test_agent_tools.py
- score.py
- test_workflow_browser.py
- frame
- BudgetGuard
- Decision
- CommentJira
- SubprocessRunner
- PriceTable
- test_resolver_tls.py
- test_docker_workspace.py
- test_settings.py
- test_execution_release_candidate.py
- test_release_enforcement.py
- test_browser_release.py
- FakeContext
- test_blocked_validation.py
- test_graphify_hook.py
- ConfigurationError
- test_checkpointer_dynamo.py
- HostAddresses
- ._call
- acca_pytest_launcher.py
- test_agent_integration.py
- execution_references.py
- test_env_scripts.py
- graphify-validation.yml
- test_model_fallback.py
- test_local_status.py
- TxBuilder
- test_paths_fs_policy.py
- test_closeout_regressions.py
- test_costs.py
- test_errors.py
- test_execution_image.py
- test_pipeline.py
- to_rich_text
- test_floci_bootstrap_resources.py
- environment
- local_status.py
- cost_ledger.py
- test_resolver_tls_docker.py
- MemoryChangeStore
- body_bytes
- test_repair_cycles.py
- test_delivery_eligibility.py
- test_aws_terraform.py
- browser-image-release.yml
- execution-image-release.yml
- node-image-release.yml
- launcher_module
- GateStatus
- test_private_policy.py
- ResolverEgress
- InMemoryWebhookRepository
- search_docs
- test_jira_architecture.py
- test_node_dependency_toolchain.py
- payload.py
- logged_in_driver
- test_revision_webhook.py
- live_repos.py
- JiraOutcomeReporter
- RejectionCode
- test_browser_login_redirect_docker.py
- test_stored_target.py
- pipeline.py
- test_teardown_shield.py
- _env.sh
- ReportState
- test_story_and_reporting.py
- test_verify_cli.py
- DynamoDB data model, job model and checkpointer
- test_sandbox_docker.py
- test_node_checks_docker.py
- test_report_attachment_section.py
- ChangeStore
- JobFailedError
- aws_instance.worker
- doctor.py
- test_architecture.py
- test_node_image_release_workflow.py
- test_execution_references.py
- Advanced: the default is fine
- Local end-to-end run: one real Jira issue, one command
- data.tf
- RunnerFrame
- test_bedrock_proxy.py
- test_jira_attachments.py
- test_login_runner.py
- test_doctor.py
- acceptance/report.py
- test_node_image_docker.py
- test_browser_image_release_workflow.py
- test_execution_image_release_workflow.py
- test_linux_sandbox_workflow.py
- module.webhook
- test_checkpointer.py
- test_sandbox_cleanup.py
- check_execution_image.py
- acceptance/runner.py
- test_webhook_ingress_policy.py
- CostReporter
- ._start
- JobRetryableError
- ADR-010: Dynamic dependency provisioning by trusted infrastructure
- with
- with
- with
- floci
- test_change_retry.py
- parse_task_options
- main
- ._serve
- DynamoUnitOfWork
- good_capture
- test_settings_docs.py
- LLM API usage and cost tracking
- Operations runbook: local commands and troubleshooting
- linux-sandbox-acceptance.yml
- Page
- test_command_policy.py
- Getting started: setup and run
- steps
- aws/variables.tf
- esm/package.json
- issue_status
- ._child_detail
- build_parser
- make_open
- Multi-repository issues
- RepositoryAccessError
- AI Code Change Agent: High-Level Design
- Code graph (Graphify)
- test_node_adapter_wiring.py
- safe_prose
- Architecture decisions (owner-approved 2026-11-25)
- local/main.tf
- ts/package.json
- Duplex
- Tally
- test_e2e_support.py
- TraceRecorder
- test_boundaries.py
- test_issue_targets.py
- base64
- Docker debugging
- AI Code Change Agent
- BrowserPort
- _ProcessDuplex
- egress_proxy.py
- _no_real_github_or_jira
- MemoryRevisionStore
- test_attachment_context.py
- Node.js execution (JavaScript and TypeScript, npm only)
- GitHub setup (personal access token)
- images
- scripts/__init__.py
- cjs/package.json
- Automated Jira-to-draft-PR pipeline
- Jira webhook setup
- scripts/package.json
- docker/__init__.py
- compilerOptions
- FakeDependencies
- Architecture
- Deploy ACCA
- How the project works (end to end)
- Python execution and documentation research
- execution/browser/__init__.py
- NodeContainerToolchain
- test_floci_support.py
- _Port
- test_unit_of_work_update.py
- 4. Persistence
- .__init__
- UUID
- Handler
- test_both_phases_receive_the_validated_attachments_downloaded_once
- Captures
- test_a_permanently_unreadable_failure_detail_falls_back_to_a_minimal_report
- AWS deployment readiness
- floci
- .handle
- test_check_image_present_reads_the_result_protocol_label
- _FakeApi
- ADR-012: LLM usage and cost ledger
- ADR-014: Floci as the local AWS emulator
- ADR-016: Native Lambda webhook ingress behind an API Gateway HTTP API
- ADR-020: Repository registry removed
- ADR-021: Owner-scoped credentials and Jira-field-authoritative repository selection
- ADR-023: The Jira Summary's keywords select repositories through a mapping table
- ADR-024: Platform-owned test result capture
- Rates
- apigw.py
- reference_sources.yaml
- Architecture documentation
- ADR-013-multi-repository-fan-out.md
- ADR-018: Host-bound browser credentials, a single login POST, screenshots the model can see, browser evidence
- ADR-019: Live PAT repository resolution
- ADR-022: Same-PR review revisions triggered by a Jira comment
- S2114-DEPLOYMENT-READINESS-REPORT.md
- _in_monitor_thread
- e2e_ready
- Tracker
- test_acceptance_can_build_no_publisher_and_no_reporter
- AcceptingStore
- provider_override.tf
- aws/.terraform.lock.hcl
- acca-prepare.sh
- webhook-ingress/.terraform.lock.hcl
- bind_log_context
- test_the_queue_url_is_resolved_once_and_its_failure_is_a_code
- local/.terraform.lock.hcl
- load-secret.sh
- install-uv-macos.sh
- seccomp_profile.NOTICE.md
- sample_service/README.md
- ai-code-change-agent

## God Nodes (most connected - your core abstractions)
1. `Settings` - 259 edges
2. `Table` - 257 edges
3. `DependencyPolicyError` - 195 edges
4. `FileChange` - 192 edges
5. `ArtifactScope` - 181 edges
6. `CodeChangeAttempt` - 153 edges
7. `CodeChangeSteps` - 150 edges
8. `CheckStatus` - 145 edges
9. `make_rig()` - 144 edges
10. `Job` - 131 edges

## Surprising Connections (you probably didn't know these)
- `Decision` --references--> `CodingAgent`  [INFERRED]
  docs/decisions/ADR-012-llm-usage-and-cost-ledger.md → src/ai_code_change_agent/agents/coding/agent.py
- `Browser tools in the agent (S2138 slice 3, security close-out)` --references--> `browser_open()`  [INFERRED]
  docs/SECURITY.md → src/ai_code_change_agent/agents/coding/browser_tools.py
- `Optional: investigate a website the issue names` --references--> `browser_login()`  [INFERRED]
  docs/PROJECT-FLOW.md → src/ai_code_change_agent/agents/coding/browser_tools.py
- `12.1 Fields` --references--> `search_docs()`  [INFERRED]
  docs/architecture/LLD.md → src/ai_code_change_agent/agents/coding/tools.py
- `Worker: research tools` --references--> `search_docs()`  [INFERRED]
  docs/CONFIGURATION.md → src/ai_code_change_agent/agents/coding/tools.py

## Import Cycles
- None detected.

## Communities (421 total, 98 thin omitted)

### Community 0 - "typing"
Cohesion: 0.02
Nodes (39): _utc_now(), BrowserProvider, JiraAuthenticationError, JiraIntegrationError, JiraIssueNotFoundError, JiraPermissionError, JiraTimeoutError, _LeaseLost (+31 more)

### Community 1 - "Outcome"
Cohesion: 0.03
Nodes (94): 3.1 Webhook verification (Lambda), 3.2 Dedupe and enqueue (one transaction), _printable(), ReceiveJiraWebhook, _retry_count(), CodeChangeRequest, CommentRef, DeliveryIdReused (+86 more)

### Community 2 - "RepositorySelectionError"
Cohesion: 0.03
Nodes (74): 3.3 Intake job (`code_change.intake`), 3.4 Repository resolution (live, PAT-authorised; no model), 3. Jira intake, resolve_declared(), RepositoryAccess, named_reference(), plan_dependencies(), Preflight (+66 more)

### Community 3 - "CodeChangeAttempt"
Cohesion: 0.03
Nodes (40): 6.2 Steps (`orchestration/steps.py`), MultiRepoBrief, load_verified(), sha256_hex(), store_model(), StoredArtifact, DeliveryManifest, BaselineEntry (+32 more)

### Community 4 - "json"
Cohesion: 0.04
Nodes (104): JobStatus, ServiceAttemptStatus, Table, attempt_at_plan_approval(), calls(), collection(), seed_request(), service() (+96 more)

### Community 5 - "composition.py"
Cohesion: 0.03
Nodes (65): Components, 8.2 Flows, AWS services (DynamoDB, SQS, S3), Bedrock through Floci (local only): provider `bedrock-floci`, JobLeaseReader, StoreOwnershipReader, build_artifact_service(), build_cost_reporter() (+57 more)

### Community 6 - "test_multirepo.py"
Cohesion: 0.04
Nodes (99): 11.5 Multi-repository parent and child, ChildStatus, ReportClaim, ReportState, CommentResult, declare(), artifact_service(), AttemptChanges (+91 more)

### Community 7 - "change_store.py"
Cohesion: 0.03
Nodes (63): AttemptListing, _approval(), _attempt(), _encode_target(), _listing(), _opt_int(), _opt_str(), _opt_uuid() (+55 more)

### Community 8 - "DependencyPolicyError"
Cohesion: 0.04
Nodes (74): DirEntry, setup_cfg_declares_dependencies(), _agreeing(), _apply_constraints(), CategorizedDependencies, _check_lock_source(), _dir_entry(), _discover() (+66 more)

### Community 9 - "steps.py"
Cohesion: 0.03
Nodes (69): 7.1 Image, 7.2 Agent sandbox (one per phase), 7.3 Workspace baseline (no git clone), 7.4.6 Source coverage, 7.4 Validation, 7.6 Cleanup, 7.7 Workspace limits, meta.json and the reaper, 7. Docker execution (+61 more)

### Community 10 - "DependencyRequest"
Cohesion: 0.03
Nodes (35): Execution adapters (2026-12-09), DependencyBundle, DependencyPreparer, LockedPackage, PythonDependencyToolchain, DependencyToolchain, _reap_dependency_orphans(), DependencyRequest (+27 more)

### Community 11 - "test_review_fixes.py"
Cohesion: 0.05
Nodes (93): BrowserEvidenceContext, BrowserToolError, _body_length(), parse_request(), split_authority(), b64(), BrokenArtifacts, corrupted() (+85 more)

### Community 12 - "keys.py"
Cohesion: 0.05
Nodes (59): 4.3 Entities and key patterns, ReportClaim, ReportRecord, ChangeConflictError, ConcurrentModificationError, _attempt_refused(), failure(), DynamoChangeStore (+51 more)

### Community 13 - "attachments.py"
Cohesion: 0.04
Nodes (77): media_tokens(), _note(), Budget, Candidate, check_content(), check_metadata(), context_budget_reason(), _dictionary_top_level() (+69 more)

### Community 14 - "CheckKind"
Cohesion: 0.05
Nodes (58): 7.8 Execution adapters, RepositoryProfile, dependency_preparation(), ValidationToolchain, _changed(), _coverage_record(), _default_toolchains(), _no_adapter() (+50 more)

### Community 15 - "validation/schemas.py"
Cohesion: 0.03
Nodes (54): 7.4.5 Platform test result capture, storable_text(), CommandBlockedError, is_test_harness_control(), authorise_command(), CommandPolicy, Classification, classify() (+46 more)

### Community 16 - "test_workspace_limits.py"
Cohesion: 0.04
Nodes (52): WorkspaceDiskSpaceLowError, WorkspaceFileCountError, evaluate(), _key(), LimitBreach, measure(), _SpaceArbiter, WorkspaceMonitor (+44 more)

### Community 17 - "CodeChangeService"
Cohesion: 0.04
Nodes (32): 5.1 Unit of work, 5. Invariants: conditions and transactions, open_change_service(), ChangeUnitOfWork, CodeChangeService, retry_concurrent(), actor_allowed(), _approval_payload() (+24 more)

### Community 18 - "test_run_issue.py"
Cohesion: 0.05
Nodes (66): attachment_preview(), check_environment(), gh_check(), main(), preflight(), keyword_for(), summary_for(), test_run_issue_preflight_prints_the_live_fix_without_registering() (+58 more)

### Community 19 - "FileChange"
Cohesion: 0.06
Nodes (80): Platform test result capture (ADR-024), ChangeOp, FileChange, _names_changed_file(), touches_test_config(), _docker(), docker_ready(), _left() (+72 more)

### Community 20 - "Coordinator"
Cohesion: 0.04
Nodes (21): 8.5 Dead jobs: every DEAD path runs the job kind's hook, ArtifactIntegrityError, _blocked_report(), ChildContext, Coordinator, MultiRepoBlockedError, parent_report_id(), ReportRetryableError (+13 more)

### Community 21 - "Job"
Cohesion: 0.05
Nodes (52): Job, BeatScriptQueue, _dead(), FlakyQueue, HangingBeatQueue, job(), MemoryQueue, _ok() (+44 more)

### Community 22 - "StepResult"
Cohesion: 0.05
Nodes (38): 6.1 LangGraph workflow graph, ADR-015: DynamoDB, SQS and S3 as the application's persistence, Bedrock through Floci: canary (2026-11-27, owner-approved), Consequences, Context, Decision, Rejected alternatives, build_graph() (+30 more)

### Community 23 - "ArtifactKind"
Cohesion: 0.04
Nodes (40): ArtifactIntegrityError, ArtifactKind, _mapped(), S3ArtifactStore, S3StorageError, _error_code(), list_keys(), put_if_absent() (+32 more)

### Community 24 - "ValidationReport"
Cohesion: 0.04
Nodes (58): 7.4.4 Jira wording, find_secrets(), redact_text(), SecretFinding, build_pull_request(), _option_labels(), pull_request_title(), _result() (+50 more)

### Community 25 - "ArtifactScope"
Cohesion: 0.05
Nodes (43): 6.4 The Deep Agent, ArtifactScope, ScopedArtifacts, AttachmentBundle, AttachmentCollector, _records(), JiraAttachment, JiraAttachmentReader (+35 more)

### Community 26 - "test_slice5_security_fixes.py"
Cohesion: 0.04
Nodes (61): 14. Slice 2: the browser runtime (implemented and verified on real Docker), secret_variants(), test_get_and_head_still_work_while_a_grant_is_open(), driver(), _PlaywrightError, Route, test_a_page_cannot_flood_the_model_with_a_giant_title_or_url(), test_a_popup_is_closed_but_the_main_page_is_not() (+53 more)

### Community 27 - "publish_rig"
Cohesion: 0.05
Nodes (73): DeliveryTarget, branch_name(), checked_branch_format(), _fill(), is_delivery_branch(), _valid_ref(), valid_default_branch(), Fault (+65 more)

### Community 28 - "test_pipeline_floci.py"
Cohesion: 0.05
Nodes (53): build_change_service(), docker(), KillOnFirstCall, main(), all_s3_objects(), assert_token_never_stored(), change_items(), child_implementation_script() (+45 more)

### Community 29 - "MemoryChanges"
Cohesion: 0.06
Nodes (47): IntakeHandler, _not_started(), test_a_refused_intake_leaves_the_request_item_blocked(), MemoryChanges, live_resolver(), RepositoryJira, FakeMappings, FakeJira (+39 more)

### Community 30 - "LocalFilesystemArtifactStore"
Cohesion: 0.05
Nodes (53): ArtifactStorageError, find_repository_root(), encode_meta(), ensure_private_root(), _refuse(), storage_root_diagnostic(), LocalFilesystemArtifactStore, _private_dir() (+45 more)

### Community 31 - "ListBaseline"
Cohesion: 0.05
Nodes (69): CommandStatus, WorkspaceStatus, baseline(), baseline(), created(), ListBaseline, spec(), test_a_bundle_under_the_root_is_mounted_read_only_for_validation() (+61 more)

### Community 32 - "uuid"
Cohesion: 0.05
Nodes (53): recovery_for(), RetryQueue, worker_for(), test_an_attempt_needs_a_stored_repository_target(), docker_run(), normalise(), sandbox_argv(), test_golden_sandbox_argv() (+45 more)

### Community 33 - "usage_store.py"
Cohesion: 0.04
Nodes (47): CostRow, LlmCallRecord, AttemptPointers, decode_decimal(), encode_decimal(), _AlreadyRecorded, _AttemptInfo, _bool() (+39 more)

### Community 34 - "ProcessResult"
Cohesion: 0.06
Nodes (61): WheelVerification, ProcessResult, PublishedVerifier, StaticEgress, test_every_dependency_container_shares_the_limits_including_the_ca_reader(), test_resolver_and_installer_carry_cpu_nofile_and_fsize_limits(), test_the_dependency_containers_run_by_the_image_id_they_were_keyed_under(), test_the_installer_may_write_files_larger_than_the_wheel_download_cap() (+53 more)

### Community 35 - "publisher.py"
Cohesion: 0.06
Nodes (33): 8. GitHub integration, DeliveryError, DeliveryPublisher, DeliveryPublishers, DeliveryReceipt, DeliveryRequest, DeliveryStep, PullRequestState (+25 more)

### Community 36 - "test_coding_agent.py"
Cohesion: 0.07
Nodes (54): AgentRunError, CodingAgent, AgentPhase, CodingAgentConfig, test_the_deep_agent_plans_and_implements_inside_the_real_sandbox(), call(), ScriptedChatModel, looping() (+46 more)

### Community 37 - "GitHubTokenAuth"
Cohesion: 0.04
Nodes (28): GitHubTokenAuth, gate_key(), GitHubRequestBudgetError, GitHubRequestPolicy, http_date_epoch(), job_grants(), RateLimit, _body() (+20 more)

### Community 38 - "agent.py"
Cohesion: 0.04
Nodes (37): _part_size(), request_bytes(), request_size(), task_message(), StoryAttachmentNote, count_tokens(), media_block(), summarization_token_counter() (+29 more)

### Community 39 - "browser_tools.py"
Cohesion: 0.04
Nodes (63): Multi-repository, research and cost guards (2026-11-26), 2.2 Worker (`worker_app`, `composition.py:517-664`), 10. Downloads and uploads, 11. Events, 12. Limitations (stated up front), 15. Slice 3: agent tools, Story targets and worker wiring (implemented), 16. Security close-out (read-only browsing and denied host addresses), 18. AWS deployment notes (browser) (+55 more)

### Community 40 - "command_policy.py"
Cohesion: 0.04
Nodes (41): ApprovedCommand, install_script_names(), CommandKind, bad(), CommandRule, _rule(), ToolchainPolicy, Finding (+33 more)

### Community 41 - "os"
Cohesion: 0.04
Nodes (35): _exact(), wrapper(), _has_exact_case(), validate_requests(), _labels(), _drain(), _feed(), StdinProcessRunner (+27 more)

### Community 42 - "BaselineError"
Cohesion: 0.06
Nodes (29): BaselineReaders, ProviderRepository, RepositoryBaselineReader, VerifiedBaseline, BaselineError, BaselineFile, TargetBaselineProvider, VerifiedBaselineSource (+21 more)

### Community 43 - "browser/runner.py"
Cohesion: 0.05
Nodes (27): redact(), _changes_state(), _cookie_domain_matches(), _error(), _fixed_point(), _handle(), _host_of(), _key_names() (+19 more)

### Community 44 - "test_session.py"
Cohesion: 0.07
Nodes (62): BrowserLimits, BrowserSessionError, test_a_network_listing_failure_fails_the_session_closed(), test_deeply_nested_runner_output_is_an_invalid_response_not_a_crash(), test_every_docker_network_gateway_and_the_owner_cidrs_reach_the_proxy(), test_more_than_the_inspect_chunk_of_networks_is_covered_and_a_huge_count_fails(), test_session_ids_are_96_bits_and_tmpfs_is_nodev(), test_the_session_passes_only_this_jobs_targets_to_the_proxy_container() (+54 more)

### Community 45 - "httpx"
Cohesion: 0.06
Nodes (56): classify(), GitHubRateLimitedError, _int_header(), requests_left(), response_message(), pat_auth(), body(), _connect() (+48 more)

### Community 46 - "test_linux_sandbox_acceptance_script.py"
Cohesion: 0.06
Nodes (57): _docker(), engine_facts(), fingerprint(), genuineness_reasons(), image_identity(), main(), _options(), Profile (+49 more)

### Community 47 - "test_dependency_inventory.py"
Cohesion: 0.06
Nodes (69): inventory_summary(), failed_inventory(), LockfileRecord, ManifestRecord, RepositoryInventory, _scan(), scan_repository(), inventory_repository_tree() (+61 more)

### Community 48 - "deploy_webhook_lambda_floci.py"
Cohesion: 0.06
Nodes (44): _code(), delete(), deploy(), DeployError, _ensure_api(), _ensure_function(), _ensure_role(), find_api_ids() (+36 more)

### Community 49 - "inventory.py"
Cohesion: 0.06
Nodes (21): compact_inventory(), ExcludedPath, _Facts, InventoryNotice, InventoryReader, _join(), load_ini(), _load_json() (+13 more)

### Community 50 - "test_credentials.py"
Cohesion: 0.09
Nodes (64): CredentialError, load_credentials(), _parse(), _ports(), _text(), code_of(), doc(), entry() (+56 more)

### Community 51 - "make_rig"
Cohesion: 0.07
Nodes (53): FakeReporter, make_rig(), _container(), durable(), FakePreparer, jira_reports(), kinds(), plan_with() (+45 more)

### Community 52 - "test_dead_jobs.py"
Cohesion: 0.05
Nodes (34): 5.6 Job kinds, parent_report_dead(), AttemptRecovery, _uuid(), intake_report_id(), MemoryReportStore, attempt_in(), dead() (+26 more)

### Community 53 - "DependencyFailureCode"
Cohesion: 0.07
Nodes (59): Container lifecycle, Dynamic dependency provisioning, Failure codes, Flow, Packages that cannot be obtained, Supply chain, Workspace cleanup is a different mechanism, _bound() (+51 more)

### Community 54 - "ReferenceRefusedError"
Cohesion: 0.05
Nodes (39): ReferenceRefusedError, address_is_public(), HttpReferenceFetcher, _resolve(), _Text, fetcher(), html_to_text(), ok() (+31 more)

### Community 55 - "CommandRecord"
Cohesion: 0.05
Nodes (41): Tests are opt-in (2026-12-11, replaces the 2026-12-09 task options), 7.4.2 Outcomes and aggregation, 7.4.3 Repair eligibility and routing, 7.4.7 Tests are opt-in, Decision, When it runs, TaskOptions, TaskOption (+33 more)

### Community 56 - "dynamo.py"
Cohesion: 0.05
Nodes (35): _empty_bucket(), pytest_collection_modifyitems(), resources(), Resources, skip_reason(), pytest_collection_modifyitems(), _count(), handler() (+27 more)

### Community 57 - "DestinationPolicy"
Cohesion: 0.08
Nodes (45): DestinationPolicy, BrowserProxy, fake_dns(), fetch(), get(), make_proxy(), make(), ok() (+37 more)

### Community 58 - "CheckStatus"
Cohesion: 0.12
Nodes (59): CheckStatus, FakeRunner, _answer(), _commands(), _input(), baseline(), _plan(), _runtime() (+51 more)

### Community 59 - "DockerSandbox"
Cohesion: 0.05
Nodes (19): WorkspaceRuntimeError, kill(), DockerSandbox, _run_capped(), sandbox_run_argv(), SandboxLimits, SandboxManager, ContainerToolchain (+11 more)

### Community 60 - "operations.py"
Cohesion: 0.05
Nodes (30): 6.3 Approvals, _actor(), _approver(), ApproverIdentityError, _changes(), _costs(), _hard_exit(), _jobs() (+22 more)

### Community 61 - "Worker"
Cohesion: 0.05
Nodes (14): 8.1 State machine, JobQueue, backoff_seconds(), _cancelled_by(), _code(), _correlation_ids(), _lost(), retry_delay_seconds() (+6 more)

### Community 62 - "test_token.py"
Cohesion: 0.05
Nodes (31): _document(), _load_settings(), run_github(), _text(), _verify(), build_github_auth(), SubprocessSpawner, GitHubAuthError (+23 more)

### Community 63 - "browser/test_evidence.py"
Cohesion: 0.07
Nodes (52): _check_pixel_stream(), _check_png(), _chunk_length_ok(), EvidenceStoreError, safe_page_url(), ScreenshotInvalidError, validate_screenshot_b64(), sha256() (+44 more)

### Community 64 - "test_operations.py"
Cohesion: 0.06
Nodes (33): _ExecutorCostQuery, FakeChanges, FakeQueue, FakeStores, local(), run(), _Sts, test_a_decision_wakes_the_workflow_through_the_dynamodb_job_queue() (+25 more)

### Community 65 - "test_baseline_reader.py"
Cohesion: 0.08
Nodes (57): blob_bytes(), commit(), git(), reader_rig(), ReaderRig, add_member(), run(), copy_all() (+49 more)

### Community 66 - "DynamoSqsJobQueue"
Cohesion: 0.07
Nodes (18): encode_timestamp(), _code(), _Duplicate, DynamoSqsJobQueue, _ids(), _job_id(), _owned_by(), _seconds_until() (+10 more)

### Community 67 - "test_revision_slots.py"
Cohesion: 0.06
Nodes (45): Ctx, before_start(), start(), _crash_naming_the_attempt(), _failing_release(), _overlapped(), _refused_start(), start_attempt() (+37 more)

### Community 68 - "WorkspaceHandle"
Cohesion: 0.05
Nodes (17): Future worker deployment (proposed, not implemented), ChangeLimits, CleanupResult, CommandResult, ResultCapture, WorkspaceHandle, WorkspaceSpec, WorkspaceRuntime (+9 more)

### Community 69 - "run_launcher"
Cohesion: 0.09
Nodes (52): LauncherRun, node_hash(), run_launcher(), frame_of(), test_a_collect_only_configuration_executes_nothing(), test_a_fabricated_summary_after_the_session_is_ignored(), test_a_hookwrapper_rewriting_reports_is_a_known_forgery(), test_a_large_output_cannot_push_the_frame_away() (+44 more)

### Community 70 - "MetadataVerifier"
Cohesion: 0.06
Nodes (34): 7.5 Dependency provisioning and egress proxy, attested_files(), _https_fetch(), _is_tls_failure(), MetadataVerifier, published_hashes(), trust_context(), fetcher() (+26 more)

### Community 71 - "test_browser_e2e_local.py"
Cohesion: 0.11
Nodes (41): tools(), evidence_context(), framed(), non_get(), _nothing_left_behind(), rig_with(), run_agent(), session_tools() (+33 more)

### Community 72 - "AttemptStatus"
Cohesion: 0.10
Nodes (43): AttemptStatus, Rig, _patch_baseline_files(), FakeNodePreparer, _node_rig(), _plan(), _sandbox_commands(), test_a_typescript_change_runs_the_typecheck_with_the_bundle_mounted_read_only() (+35 more)

### Community 73 - "test_engine_evidence.py"
Cohesion: 0.09
Nodes (50): honest_response(), plan(), test_a_change_without_test_files_needs_no_baseline_run(), test_a_failing_run_keeps_the_exit_code_classifier_and_records_counts(), test_a_modified_test_file_is_collected_on_the_baseline_tree_first(), answer(), test_a_stale_frame_replayed_from_an_earlier_run_is_invalid(), replay() (+42 more)

### Community 74 - "ApprovalGate"
Cohesion: 0.07
Nodes (34): ChangeValidationError, InvalidTransitionError, StaleApprovalError, ApprovalDecision, ApprovalGate, RepairEvidence, test_agent_loop_counters_and_repair_evidence_round_trip(), attempt() (+26 more)

### Community 75 - "ReviseHandler"
Cohesion: 0.07
Nodes (8): 6.2.1 Review revision job (`code_change.revise`, ADR-022), CommentReader, RevisionStore, Revision, RevisionRejection, _Refuse, ReviseHandler, _uuid()

### Community 76 - "test_outcome_classification.py"
Cohesion: 0.09
Nodes (59): _artifacts(), classify_captured(), classify_run(), rec(), _records(), _result(), run_pytest(), test_a_check_detail_with_secret_text_round_trips() (+51 more)

### Community 77 - "delivered"
Cohesion: 0.08
Nodes (44): FakePullRequests, RecordingReporter, delivered(), paused_at_final(), test_a_blocked_revision_leaves_the_pull_request_untouched_and_spends_no_repair(), test_a_closed_or_merged_pull_request_is_refused(), test_a_comment_whose_author_differs_from_the_signed_event_is_refused(), test_a_crash_after_the_attempt_started_resumes_it_and_never_starts_another() (+36 more)

### Community 78 - "ImplementationPlan"
Cohesion: 0.06
Nodes (27): 4.7 Checkpoints and S3 offload, 9.4 Configuration (approved), Revision slots (2026-12-08), Compatibility test, Review revisions (ADR-022), AgentRunUsage, _without(), StoryContext (+19 more)

### Community 79 - "test_pytest_env.py"
Cohesion: 0.08
Nodes (37): 7.4.1 Pytest plugins, dependency_args(), pytest_env(), _release(), container_env(), launcher_argv(), PythonContainerToolchain, runs_pytest() (+29 more)

### Community 80 - "run_issue.py"
Cohesion: 0.07
Nodes (40): draft_pr_lines(), final_lines(), monitor(), Plan, recorded_prs(), RecordedPr, run(), _run() (+32 more)

### Community 81 - "ArtifactMeta"
Cohesion: 0.07
Nodes (9): ArtifactMeta, ArtifactStore, _prefix(), S3Backdoor, TestS3StoreContract, ArtifactBackdoor, ArtifactStoreContract, FailingOn (+1 more)

### Community 82 - "node.py"
Cohesion: 0.07
Nodes (31): decode_inputs(), encode_inputs(), _names(), NodeDependencyToolchain, NodePreparer, project_request(), NodeProjectFiles, NodeLock (+23 more)

### Community 83 - "test_browser_e2e_offline.py"
Cohesion: 0.08
Nodes (36): credentials_file(), anthropic_over_fake_http(), image_sha(), passwords(), scope_of(), status(), store(), test_a_cancellation_mid_phase_closes_the_session() (+28 more)

### Community 84 - "test_revision_dynamo.py"
Cohesion: 0.08
Nodes (34): RevisionConflictError, can_transition(), predecessors(), revision_id_for(), RevisionStatus, DynamoChangeUnitOfWork, DynamoRevisionStore, _SlotRefused (+26 more)

### Community 85 - "targets.py"
Cohesion: 0.08
Nodes (48): acceptance_criteria(), story_of(), BrowserTarget, extract_targets(), _label_before(), normalize_url(), NormalizedUrl, Outcome (+40 more)

### Community 86 - "DockerWorkspaceRuntime"
Cohesion: 0.08
Nodes (14): decide(), Evidence, OwnershipReader, OwnerState, quarantine_removable(), ReapDecision, ReapPolicy, DockerWorkspaceRuntime (+6 more)

### Community 87 - "test_workspace_reaper.py"
Cohesion: 0.09
Nodes (36): claimed(), JobClaim, JobLease, LeaseState, Attempts, Clock, Docker, ev() (+28 more)

### Community 88 - "ParentStatus"
Cohesion: 0.11
Nodes (27): ParentStatus, parent(), _child_values(), DynamoMultiRepoStore, _in(), _Refused, all_items(), child() (+19 more)

### Community 89 - "release_manifest.py"
Cohesion: 0.07
Nodes (33): docker_client_env(), image_label(), _ImageManifest, _load(), load_node_release_manifest(), load_release_manifest(), ManifestError, _no_duplicates() (+25 more)

### Community 90 - "profile.py"
Cohesion: 0.06
Nodes (32): WorkflowError, WorkflowPreconditionError, ProfileReader, CommandSpec, Indexing, Limits, _Strict, builtin_profile() (+24 more)

### Community 91 - "cli/mappings.py"
Cohesion: 0.09
Nodes (31): _default_store(), _run(), run_mappings(), build_repository_mappings(), RepositoryMapping, DynamoRepositoryMappingStore, MappingExistsError, _MappingKey (+23 more)

### Community 92 - "test_source_coverage.py"
Cohesion: 0.12
Nodes (42): coverage(), delete(), mod(), new(), passing(), run(), plan(), test_a_changed_module_imported_by_a_passing_test_passes() (+34 more)

### Community 93 - "JiraHttpClient"
Cohesion: 0.07
Nodes (23): ADR-017: Jira Story attachments as multimodal agent input, Alternatives rejected, Consequences, Context, Decision, run(), JiraInvalidIssueReferenceError, JiraRateLimitError (+15 more)

### Community 94 - "ArtifactService"
Cohesion: 0.12
Nodes (39): Flow, ArtifactService, encrypted_pdf(), pdf(), png_of_size(), artifacts(), att(), collector() (+31 more)

### Community 95 - "test_lambda_package.py"
Cohesion: 0.08
Nodes (36): application_files(), archive_contents(), build_package(), check_no_secret_names(), collect_site_files(), _install_dependencies(), main(), module_closure() (+28 more)

### Community 96 - "test_jira_webhook_simulator.py"
Cohesion: 0.08
Nodes (32): build_event(), check_repositories(), check_story(), describe_response(), fetch_issue(), main(), printable(), RefusedError (+24 more)

### Community 97 - "canonical_host"
Cohesion: 0.06
Nodes (28): 13. Official documentation checked (and what it changed), _host(), _browser_policy(), canonical_host(), _embedded_ipv4(), endpoint_denials(), is_private(), parse_ip() (+20 more)

### Community 98 - "collector.py"
Cohesion: 0.06
Nodes (26): ArtifactError, ArtifactNotFoundError, ArtifactRedactionError, ArtifactSecretError, ArtifactTooLargeError, prepare_for_storage(), AttachmentInput, _list() (+18 more)

### Community 99 - "BrowserSession"
Cohesion: 0.15
Nodes (41): BrowserCommandError, BrowserSession, connect_via_proxy(), exec_in(), _hits(), _login(), proxy_log(), test_a_browser_crash_is_reported_and_cleaned_up() (+33 more)

### Community 100 - "Settings"
Cohesion: 0.06
Nodes (7): _create_checkout_storage_parent(), _local_endpoint(), repository_root(), resolve_path_setting(), Settings, _split_set(), test_application_clients_list_tables_on_floci()

### Community 101 - "test_reference_hosts.py"
Cohesion: 0.08
Nodes (35): host_allowed(), _hosts(), load_reference_sources(), normalize_host(), ReferenceSources, url_refusal(), _fetchable(), hop() (+27 more)

### Community 102 - "make_client"
Cohesion: 0.09
Nodes (31): JiraServiceUnavailableError, make_client(), _get(), test_backoff_is_capped(), test_connection_error_retried_then_unavailable(), test_logs_never_contain_secrets(), test_malformed_json(), test_non_json_content_type_rejected() (+23 more)

### Community 103 - "test_lambda_handler.py"
Cohesion: 0.15
Nodes (43): http_api_event(), headers(), call(), error_code(), _malformed(), _NoEncode, test_a_re_serialised_body_fails_the_signature(), test_a_reused_delivery_id_with_another_body_is_422_and_changes_nothing() (+35 more)

### Community 104 - "test_llm_provider.py"
Cohesion: 0.09
Nodes (33): require_worker_environment(), _build(), build_chat_model(), _floci_bedrock(), bedrock(), floci_bedrock(), s(), test_an_empty_bedrock_endpoint_means_real_bedrock() (+25 more)

### Community 105 - "test_node_image.py"
Cohesion: 0.08
Nodes (33): _dockerfile(), _fresh_manifest_cache(), _inspect(), _manifests(), Probe, _prod(), _s(), _start() (+25 more)

### Community 106 - "CredentialStore"
Cohesion: 0.08
Nodes (18): 17. Slice 4: credentials, screenshots the model can see, browser evidence (implemented), Credential, CredentialStore, BrowserEvidenceSink, StoredEvidence, ValidatedScreenshot, DockerBrowserProvider, LoginAttempts (+10 more)

### Community 107 - "test_preflight.py"
Cohesion: 0.08
Nodes (25): declarations_for(), safe_detail(), test_children_resumed_after_their_gates_finish_the_parent_once(), test_the_owner_preflight_record_is_stored_without_any_token(), Hub, Changes, durable(), Queue (+17 more)

### Community 108 - "FakeGitHub"
Cohesion: 0.10
Nodes (5): forward_head(), is_upgrade(), Request, MultiHub, FakeGitHub

### Community 109 - "test_linux_sandbox_acceptance.py"
Cohesion: 0.12
Nodes (35): _docker_run(), inspect(), mounts(), networks(), _node_sandbox(), test_a_browser_failure_leaves_nothing_of_either_runtime_behind(), test_a_python_failure_leaves_no_browser_resources_behind(), test_concurrent_browser_sessions_share_nothing_and_repeats_do_not_accumulate() (+27 more)

### Community 110 - "test_dependency_selection.py"
Cohesion: 0.11
Nodes (42): discover(), _names(), _refused(), test_a_conflict_between_requirements_and_pyproject_groups_surfaces(), test_a_dependency_bearing_or_unparseable_setup_cfg_alone_blocks(), test_a_dev_only_requirements_file_keeps_the_pyproject_selection(), test_a_hostile_setup_cfg_line_is_parsed_in_linear_time(), test_a_huge_dotted_key_is_refused_quickly() (+34 more)

### Community 111 - "env_contract.py"
Cohesion: 0.09
Nodes (21): main(), DotenvFile, empty_is_unset_keys(), Entry, _env_name(), EnvFileError, forbidden_when_deployed(), _markers() (+13 more)

### Community 112 - "test_attachment_requests.py"
Cohesion: 0.08
Nodes (22): StoryAttachment, transient_cause(), png(), _att(), _bedrock_error(), _Failing, _Picky, _Reader (+14 more)

### Community 113 - "._run"
Cohesion: 0.06
Nodes (19): 6.5 Model providers, 6.7 Tracing, 6. Agent orchestration, Failure policy, Known live-provider limits (not verified live), Multimodal Jira attachments (design), Not in scope, Provider representation (+11 more)

### Community 114 - "pytest"
Cohesion: 0.12
Nodes (38): discover_repository_dependencies(), discover_dependencies_from_files(), test_a_refused_workspace_root_names_the_setting_in_the_diagnostic(), _reqs(), test_a_constraint_incompatible_with_a_requirement_is_a_conflict(), test_an_unsafe_lock_wins_over_an_unobtainable_target(), test_discover_dependencies_from_files_and_merge(), test_in_memory_mapping_reader_dot_slash_normalization() (+30 more)

### Community 115 - "test_result_capture_fix_wave2.py"
Cohesion: 0.12
Nodes (36): id_hashes(), _baseline(), _collect(), _extract(), _partial(), test_a_baseline_with_collection_errors_keeps_the_files_that_collected(), test_a_change_that_repairs_a_collection_error_passes(), test_a_changed_plugin_file_or_an_incomplete_plugin_list_forces_the_check() (+28 more)

### Community 116 - "aws_lambda_function.webhook"
Cohesion: 0.09
Nodes (43): aws_apigatewayv2_api.webhook, aws_apigatewayv2_integration.webhook, aws_apigatewayv2_route.jira, aws_apigatewayv2_stage.default, aws_cloudwatch_log_group.function, aws_iam_role_policy.webhook, aws_iam_role_policy.webhook_secret, aws_iam_role.webhook (+35 more)

### Community 117 - "test_execution_adapters.py"
Cohesion: 0.13
Nodes (28): single_toolchain(), bound_tests(), check(), Counting, engine_run(), FakeChecks, passed_test(), profile() (+20 more)

### Community 118 - "test_result_capture.py"
Cohesion: 0.11
Nodes (38): extract_frame(), output(), _remove_frames(), _strip_partial_header(), _base(), _focus(), _node(), _raw() (+30 more)

### Community 119 - "test_queue_stubbed.py"
Cohesion: 0.16
Nodes (37): serialize_item(), claimed(), _client(), condition_failed(), FixedClock, job_item(), message(), receive() (+29 more)

### Community 120 - "test_publisher_revision.py"
Cohesion: 0.10
Nodes (27): DeliveryOutcome, commit_identity(), CommitIdentity, PublishRig, test_a_branch_of_any_format_is_delivered_retried_and_revised(), commits(), settings(), test_an_invalid_identity_email_is_refused_without_echoing_it() (+19 more)

### Community 121 - "mapper.py"
Cohesion: 0.10
Nodes (32): JiraProject, JiraUser, _custom_field(), _is_option(), map_attachments(), map_issue(), map_project(), map_user() (+24 more)

### Community 122 - "test_slice4_config.py"
Cohesion: 0.11
Nodes (29): build_browser_provider(), settings(), test_a_deployment_that_configured_no_browser_image_starts_without_a_browser(), test_an_issue_without_a_website_never_needs_the_browser_image(), test_the_browser_is_on_by_default(), clean_environment(), settings(), test_a_credentials_file_with_wrong_permissions_stops_start_up() (+21 more)

### Community 123 - "test_image_identity.py"
Cohesion: 0.07
Nodes (27): require_execution_image(), _require_python_image_state(), _has_digest(), image_identity_state(), _parse(), Docker, _settings(), test_a_different_image_id_is_a_mismatch() (+19 more)

### Community 124 - "FakeDriver"
Cohesion: 0.14
Nodes (26): FakeDriver, one(), req(), run(), test_bad_arguments(), test_bad_ids_are_invalid_request_with_null_id(), test_close_ends_the_loop_and_later_requests_are_not_answered(), test_driver_errors_keep_their_code() (+18 more)

### Community 125 - "AI Code Change Agent: Low-Level Design"
Cohesion: 0.06
Nodes (37): 10. Artifact storage, 11.1 Request lifecycle, 11.2 Job lifecycle (`JobStatus`), 11.3 Attempt lifecycle (`AttemptStatus`), 11.4 Durable Jira report lifecycle (`ReportState`), 11. State machines, 12.1 Fields, 12.2 Cross-field rules (`core/config.py:343-453`) (+29 more)

### Community 126 - "source_coverage.py"
Cohesion: 0.08
Nodes (23): _ancestors(), _beside(), classify(), _computed_import(), evaluate(), Evidence, import_targets(), _imports() (+15 more)

### Community 127 - "DurableJiraReporter"
Cohesion: 0.07
Nodes (4): 5.7 Dead hooks and maintenance, DurableJiraReporter, JiraReportStore, _Missing

### Community 128 - "subprocess"
Cohesion: 0.07
Nodes (21): docker(), main(), docker_ready(), _docker(), docker_ready(), runtime_image(), _requirements(), _ok() (+13 more)

### Community 129 - "prompts.py"
Cohesion: 0.09
Nodes (31): _attachments_text(), _browser_block(), implementation_system(), implementation_task(), _multi_repo_block(), planning_system(), planning_task(), _repository_block() (+23 more)

### Community 130 - "test_intake_resolution.py"
Cohesion: 0.13
Nodes (25): repo_state(), ScriptedAccess, mapping_item(), live_coordinator(), test_children_follow_dependencies_then_the_declared_order(), test_every_child_carries_the_target_the_live_check_authorised(), test_more_repositories_than_the_limit_are_refused_without_extra_requests(), test_one_bad_reference_fails_the_whole_story_before_any_child() (+17 more)

### Community 131 - "safety.py"
Cohesion: 0.12
Nodes (25): AcceptanceError, GitInfo, credentials_are_dummy(), _git(), inspect_safety(), _load(), _place(), _primary() (+17 more)

### Community 132 - "test_reference_search.py"
Cohesion: 0.10
Nodes (24): SearchHit, SearchResult, AnthropicDocumentSearch, _secondary(), FakeMessages, FakeSearcher, provider(), result_block() (+16 more)

### Community 133 - "Result"
Cohesion: 0.10
Nodes (6): BrowserDriver, _dispatch(), _parse_args(), RunnerError, test_a_header_value_is_reduced_to_a_plain_code(), test_the_proxy_refusal_headers_become_clear_errors()

### Community 134 - "JiraIssue"
Cohesion: 0.09
Nodes (13): JiraCustomField, JiraIssue, JiraRichText, _Model, JiraIssueReader, FakeComments, add_tests_fields(), _Jira (+5 more)

### Community 135 - "test_delivery_evidence.py"
Cohesion: 0.12
Nodes (32): honest(), runs_tests(), answer(), on_run(), run(), automatic(), awaiting_final(), kinds() (+24 more)

### Community 136 - "test_makefile.py"
Cohesion: 0.13
Nodes (30): _cli(), _parsed(), _phony(), _recipe(), _repo_make(), _targets(), test_acceptance_cleans_up_on_any_exit(), test_approval_key_prints_a_new_key_and_writes_nothing() (+22 more)

### Community 138 - "aws_local_test.py"
Cohesion: 0.11
Nodes (17): check(), check_instance(), check_resources(), check_sandbox(), check_webhook_to_worker(), post(), check_worker(), Instance (+9 more)

### Community 139 - "json_response"
Cohesion: 0.15
Nodes (30): comment_payload(), comments_page(), json_response(), user(), _reader(), test_bad_comment_page_shape(), test_comment_total_cap_marks_truncation(), handler() (+22 more)

### Community 140 - "test_agent_tools.py"
Cohesion: 0.14
Nodes (35): FakePort, make(), run(), test_a_click_that_leaves_the_story_site_blocks_reading_until_reopened(), test_a_failed_login_is_reported_and_attempts_are_limited(), test_a_failed_navigation_leaves_the_page_untrusted(), test_a_http_to_https_redirect_stays_on_the_story_site(), test_a_page_that_moved_by_itself_is_noticed_before_the_next_command() (+27 more)

### Community 141 - "score.py"
Cohesion: 0.14
Nodes (27): _junit(), _terraform(), GateResult, GateSpec, blocked(), Case, _file_of(), _junit_gate() (+19 more)

### Community 142 - "test_workflow_browser.py"
Cohesion: 0.14
Nodes (26): StoryBrowserTarget, FakeProvider, rig_for(), status(), _StoryJira, test_a_browser_that_cannot_start_also_hides_the_credential_references(), test_a_browser_that_cannot_start_does_not_fail_the_attempt(), test_a_cleanup_failure_after_the_agent_finished_keeps_the_result() (+18 more)

### Community 143 - "frame"
Cohesion: 0.15
Nodes (28): baseline_tests(), BaselineTests, selection_forced(), verify_run(), focus(), frame(), test_baseline_collection_needs_a_complete_collect_only_frame(), _baseline() (+20 more)

### Community 144 - "BudgetGuard"
Cohesion: 0.09
Nodes (14): 6.6 Cost ledger and budget, Capture, Persistence and idempotency, BudgetExceededError, BudgetGuard, extract_usage(), _int(), ReportedUsage (+6 more)

### Community 145 - "Decision"
Cohesion: 0.14
Nodes (25): commit_message(), Decision, check(), compiled(), compiler(), manifest_of(), refusals(), test_a_changed_test_file_fails_before_anything_runs() (+17 more)

### Community 146 - "CommentJira"
Cohesion: 0.13
Nodes (24): marker(), report_text(), CommentJira, Rig, test_a_200_posts_once_with_the_marker_and_settles_posted(), test_a_429_waits_retry_after_then_posts_after_checking_for_the_marker(), test_a_comment_by_someone_else_carrying_the_marker_does_not_suppress_the_report(), test_a_failed_lookup_never_posts_blindly() (+16 more)

### Community 147 - "SubprocessRunner"
Cohesion: 0.11
Nodes (20): build_sandbox_manager(), build_workspace_runtime(), SubprocessRunner, ContainerLimits, workspace_root_label(), assert_hardened(), Box, box() (+12 more)

### Community 148 - "PriceTable"
Cohesion: 0.10
Nodes (12): bedrock_base_model(), CallCost, ModelPricing, PriceTable, TokenUsage, test_bedrock_usage_and_ids_are_understood(), test_haiku_long_prompt_pricing_counts_cache_reads_and_writes_in_the_prompt(), test_haiku_standard_pricing_at_the_100k_boundary() (+4 more)

### Community 149 - "test_resolver_tls.py"
Cohesion: 0.13
Nodes (25): classify_resolver_failure(), ca_file(), _env(), FakeDocker, _mounts(), _pem_certificate(), _preparer(), _req() (+17 more)

### Community 150 - "test_docker_workspace.py"
Cohesion: 0.15
Nodes (23): kill(), _image_missing(), _stale_image(), _docker(), docker_ready(), leftovers(), make(), probe() (+15 more)

### Community 151 - "test_settings.py"
Cohesion: 0.13
Nodes (28): s(), test_a_deployed_worker_or_cli_loads_without_the_webhook_keys(), test_a_shells_aws_variables_never_configure_the_application(), test_aws_defaults_name_the_local_resources(), test_aws_resource_names_are_validated(), test_configured_github_outside_development_and_test_requires_a_manual_final_gate(), test_cost_settings_are_read_from_the_environment(), test_cost_settings_default_to_the_documented_values() (+20 more)

### Community 152 - "test_execution_release_candidate.py"
Cohesion: 0.13
Nodes (23): _browser_runtime(), build_candidate(), CandidateError, _inspect(), main(), _run_chrome(), browser_docker(), docker() (+15 more)

### Community 153 - "test_release_enforcement.py"
Cohesion: 0.17
Nodes (21): execution_adapters(), ReleaseManifest, test_the_composition_image_map_is_python_only(), _fresh_manifest_cache(), _manifest(), _no_manifest(), Probe, _prod() (+13 more)

### Community 154 - "test_browser_release.py"
Cohesion: 0.17
Nodes (23): load_browser_release_manifest(), _fresh_cache(), _image_of(), _manifest(), Probe, _settings(), _start(), test_a_local_image_that_is_not_the_approved_artifact_is_refused() (+15 more)

### Community 155 - "FakeContext"
Cohesion: 0.07
Nodes (7): FakeBrowser, FakeContext, _Loc, __aenter__(), _targets(), test_a_second_submit_url_with_another_or_state_changing_query_is_refused(), test_the_grant_is_for_the_exact_url_query_included()

### Community 156 - "test_blocked_validation.py"
Cohesion: 0.14
Nodes (20): assert_blocked_without_delivery(), bad(), FailingAfterImplementation, implement(), kinds(), on_test(), rig_with(), run() (+12 more)

### Community 157 - "test_graphify_hook.py"
Cohesion: 0.20
Nodes (22): repo(), Repo, runs(), test_added_renamed_and_deleted_files_are_reflected(), test_check_fails_when_graphify_fails(), test_check_passes_when_fresh_and_fails_when_stale(), test_commit_all_flag_includes_the_refreshed_graph(), test_commit_without_source_changes_does_not_rebuild() (+14 more)

### Community 158 - "ConfigurationError"
Cohesion: 0.10
Nodes (19): 7.8.1 Sandbox acceptance and execution image identity, 19. Browser image release identity (implemented; the manifest `release/browser-image.json` is committed), _browser_image(), browser_in_use(), _browser_manifest(), build_dependency_preparer(), build_node_dependency_toolchain(), dependency_root() (+11 more)

### Community 159 - "test_checkpointer_dynamo.py"
Cohesion: 0.11
Nodes (11): _blob_graph(), BlobState, _config(), env(), Env, _payload(), test_checkpoints_expire_after_the_configured_retention(), test_floci_enforces_the_dynamodb_item_size_limit() (+3 more)

### Community 160 - "HostAddresses"
Cohesion: 0.08
Nodes (16): host_name_addresses(), HostAddresses, HostLookupError, log(), main(), _policy(), _policy_parser(), _ports() (+8 more)

### Community 161 - "._call"
Cohesion: 0.12
Nodes (6): resolve_failure(), deserialize_item(), _failure_args(), _single(), on_condition(), on_condition()

### Community 162 - "acca_pytest_launcher.py"
Cohesion: 0.09
Nodes (13): encode_frame(), _fail(), _final(), id_hash(), id_key(), ids_digest(), _inside(), main() (+5 more)

### Community 163 - "test_agent_integration.py"
Cohesion: 0.09
Nodes (18): story(), test_a_multi_repository_run_is_told_what_the_other_repositories_are_for(), test_a_single_repository_run_is_told_what_its_repository_is_for(), test_nothing_is_added_without_a_mapping(), build(), captured(), _Session, settings() (+10 more)

### Community 164 - "execution_references.py"
Cohesion: 0.14
Nodes (17): _aliases(), _argument(), _checked(), _dotted(), _hides_failure(), _ignored(), _literal(), _may_not_pass() (+9 more)

### Community 165 - "test_env_scripts.py"
Cohesion: 0.23
Nodes (25): assert_no_values(), files(), run(), test_a_file_that_is_not_utf8_is_reported_by_path_only(), test_an_advanced_setting_is_known_and_survives_a_sync(), test_an_empty_required_key_counts_as_missing(), test_an_unclosed_quote_never_turns_value_lines_into_key_names(), test_apply_backs_up_and_rewrites_with_the_example_comments() (+17 more)

### Community 166 - "graphify-validation.yml"
Cohesion: 0.08
Nodes (30): concurrency, cancel-in-progress, group, if, runs-on, steps, timeout-minutes, jobs (+22 more)

### Community 167 - "test_model_fallback.py"
Cohesion: 0.14
Nodes (18): tool(), build_fallback_model(), answer(), down(), note(), plan_answer(), provider(), respond() (+10 more)

### Community 168 - "test_local_status.py"
Cohesion: 0.16
Nodes (20): main(), _client(), _default_queue_name(), _missing(), _outbox_client(), _queue_stub(), _queue_with(), _Stub (+12 more)

### Community 169 - "TxBuilder"
Cohesion: 0.12
Nodes (6): expression_args(), _and(), _Entry, TxBuilder, _Write, test_key_of_an_item()

### Community 170 - "test_paths_fs_policy.py"
Cohesion: 0.11
Nodes (20): DirectoryBaseline, base(), cmd(), profile(), test_a_command_id_that_is_not_in_the_profile_is_blocked(), test_a_fifo_in_a_tree_never_blocks_a_read_or_a_write(), test_a_profile_command_becomes_an_approved_command(), test_create_never_overwrites_and_modify_needs_an_existing_file() (+12 more)

### Community 171 - "test_closeout_regressions.py"
Cohesion: 0.08
Nodes (20): test_a_command_that_moves_the_page_off_the_site_returns_no_page_content(), test_a_failed_refresh_never_shrinks_the_known_host_addresses(), test_a_partial_name_cannot_hide_the_real_control_the_runner_matches_exactly(), test_a_secret_cannot_leave_through_a_path_a_click_name_or_a_select(), test_a_secret_typed_after_an_earlier_fill_is_still_caught(), test_a_select_that_would_submit_a_sensitive_choice_is_refused(), test_a_slow_host_lookup_never_blocks_the_event_loop(), test_control_plane_ports_are_denied_by_default() (+12 more)

### Community 172 - "test_costs.py"
Cohesion: 0.16
Nodes (18): anthropic_message(), _error_response(), handler(), MemoryQuery, MemoryStore, result(), _scenario(), test_a_failed_call_without_streamed_usage_is_unknown_and_adds_nothing_known() (+10 more)

### Community 173 - "test_errors.py"
Cohesion: 0.16
Nodes (22): assert_clean(), _Broken, cancelled(), failed(), sleeps(), Sleeps, stubbed(), test_cancellation_for_other_reasons_names_the_reason_only() (+14 more)

### Community 174 - "test_execution_image.py"
Cohesion: 0.14
Nodes (21): _dockerfile(), FakeDocker, LabelledDocker, launcher_protocol(), _run(), test_an_image_built_before_the_result_protocol_is_outdated_and_rebuilt(), test_an_image_with_the_current_protocol_is_present_and_not_rebuilt(), test_build_context_is_only_dockerfile_and_requirements() (+13 more)

### Community 175 - "test_pipeline.py"
Cohesion: 0.16
Nodes (17): checkbox_state(), document_hashes(), h2_status(), test_a_marked_checkbox_is_still_not_granted_by_the_pipeline(), test_a_passing_report_does_not_authorize_anthropic_github_aws_or_h2(), FakeRunner, git_info(), settings() (+9 more)

### Community 176 - "to_rich_text"
Cohesion: 0.17
Nodes (24): _attr(), _blocks(), _children(), _inline(), _list(), _render(), _State, to_rich_text() (+16 more)

### Community 177 - "test_floci_bootstrap_resources.py"
Cohesion: 0.14
Nodes (18): _delete_bucket(), _delete_queues(), _delete_tables(), _describe(), _queue_attributes(), _run(), _script_env(), _snapshot() (+10 more)

### Community 178 - "environment"
Cohesion: 0.07
Nodes (29): name, FLOCI_DEFAULT_REGION, FLOCI_SERVICES_DOCKER_NETWORK, FLOCI_SERVICES_UI_BIND_ADDRESS, FLOCI_SERVICES_UI_IMAGE, FLOCI_STORAGE_MODE, FLOCI_STORAGE_PERSISTENT_PATH, FLOCI_STORAGE_SERVICES_DYNAMODB_ITEM_LAYOUT (+21 more)

### Community 179 - "local_status.py"
Cohesion: 0.12
Nodes (14): Deployment, ngrok_command(), app_table_name(), _depths(), floci(), idle(), infra(), job_queue_name() (+6 more)

### Community 180 - "cost_ledger.py"
Cohesion: 0.11
Nodes (17): CostQuery, _line(), session_summary(), task_report(), Totals, totals(), build_coordinator(), cost_of_issue() (+9 more)

### Community 181 - "test_resolver_tls_docker.py"
Cohesion: 0.13
Nodes (15): EgressViaTestNetwork, Index, Pki, _preparer(), RecordingRunner, _request(), _requirements(), _run() (+7 more)

### Community 182 - "MemoryChangeStore"
Cohesion: 0.09
Nodes (4): MemoryChangeStore, MemoryChangeUow, _State, lost()

### Community 183 - "body_bytes"
Cohesion: 0.18
Nodes (23): adf(), body_bytes(), payload(), make(), reject_code(), test_content_type_must_be_json(), test_delivery_id_missing_or_malformed_rejected(), test_duplicate_delivery_is_reported_duplicate() (+15 more)

### Community 184 - "test_repair_cycles.py"
Cohesion: 0.19
Nodes (20): assert_not_delivered(), automatic(), bad(), kinds(), run(), test_a_change_that_passes_first_time_spends_no_repair_cycle(), test_a_failed_run_still_records_its_usage(), implement() (+12 more)

### Community 185 - "test_delivery_eligibility.py"
Cohesion: 0.22
Nodes (23): _evidence(), passed(), refusals(), _runner(), test_a_blocked_source_coverage_check_is_refused_whatever_the_decision(), test_a_legacy_report_is_refused_first_as_missing_evidence(), test_a_legacy_report_without_evidence_is_never_deliverable(), test_a_report_for_another_changeset_or_base_is_refused() (+15 more)

### Community 186 - "test_aws_terraform.py"
Cohesion: 0.11
Nodes (14): approval_delete_statements(), delete_item_permitted(), allowed(), run_prepare(), setting_names(), statements(), test_artifacts_are_write_once(), test_delete_item_matches_the_application_access_policy() (+6 more)

### Community 187 - "browser-image-release.yml"
Cohesion: 0.07
Nodes (28): concurrency, cancel-in-progress, group, defaults, run, BUILDX_NO_DEFAULT_ATTESTATIONS, REFERENCE, jobs (+20 more)

### Community 188 - "execution-image-release.yml"
Cohesion: 0.07
Nodes (28): concurrency, cancel-in-progress, group, defaults, run, BUILDX_NO_DEFAULT_ATTESTATIONS, REFERENCE, jobs (+20 more)

### Community 189 - "node-image-release.yml"
Cohesion: 0.07
Nodes (28): concurrency, cancel-in-progress, group, defaults, run, BUILDX_NO_DEFAULT_ATTESTATIONS, REFERENCE, jobs (+20 more)

### Community 190 - "launcher_module"
Cohesion: 0.11
Nodes (21): captured(), answer(), _launcher(), launcher_module(), payload(), failing(), leaky(), on_run() (+13 more)

### Community 191 - "GateStatus"
Cohesion: 0.18
Nodes (21): decide(), GateStatus, _filled(), _gate(), _replace(), test_a_blocked_mandatory_gate_is_blocked(), test_a_complete_local_pass_is_approved(), test_a_duplicate_gate_is_incomplete() (+13 more)

### Community 192 - "test_private_policy.py"
Cohesion: 0.13
Nodes (20): target_sites(), test_every_resolved_address_is_checked_so_a_mixed_answer_is_refused(), judged(), parse_policy(), policy_for(), test_a_named_host_cannot_move_to_other_private_addresses_during_the_session(), test_a_private_address_the_issue_does_not_name_is_refused(), test_a_target_of_the_issue_may_resolve_to_any_private_form() (+12 more)

### Community 193 - "ResolverEgress"
Cohesion: 0.13
Nodes (12): egress_hosts(), ResolverEgress, test_the_resolver_egress_proxy_is_bounded_in_cpu_swap_and_open_files(), Docker, PsDocker, test_a_missing_network_is_created_internal_and_proxy_failure_fails_closed(), test_an_empty_allow_list_is_rejected(), test_an_existing_routable_network_is_never_used() (+4 more)

### Community 194 - "InMemoryWebhookRepository"
Cohesion: 0.13
Nodes (17): WebhookHandler, InMemoryWebhookRepository, _Exploding, _FailingRepository, handler(), json_logging(), _LoopRecordingRepository, repo() (+9 more)

### Community 195 - "search_docs"
Cohesion: 0.08
Nodes (24): Architecture (fixed), Browser targets, Code graph, Engineering, Security invariants, Amendments (2026-11-25, owner-approved), 8. Security architecture, 15. Known code findings (+16 more)

### Community 196 - "test_jira_architecture.py"
Cohesion: 0.11
Nodes (16): _imports(), test_application_depends_only_inward(), test_domain_has_no_http_or_web_imports(), test_httpx_is_a_runtime_dependency(), test_no_http_route_exposes_jira_rest(), test_no_http_write_calls_in_jira_integration(), test_the_reporter_only_adds_a_comment(), imports() (+8 more)

### Community 197 - "test_node_dependency_toolchain.py"
Cohesion: 0.15
Nodes (16): canonical_json(), RepositoryDependenciesDoc, test_a_stored_inventory_is_bounded(), test_an_inventory_the_secret_scanner_refuses_is_withheld(), test_an_unaffected_repository_keeps_its_bundle_key(), FakePreparer, project(), tarball() (+8 more)

### Community 198 - "payload.py"
Cohesion: 0.14
Nodes (21): adf_text(), _Comment, comment_content_sha256(), comment_event(), _CommentAuthor, CommentEvent, _CommentEvent, _CommentFields (+13 more)

### Community 199 - "logged_in_driver"
Cohesion: 0.09
Nodes (11): _finish(), Browser, Cdp, Context, Log, logged_in_driver(), _new_page(), _noop() (+3 more)

### Community 200 - "test_revision_webhook.py"
Cohesion: 0.22
Nodes (20): comment_payload(), policy(), send(), story_known(), test_a_comment_event_without_its_issue_or_comment_is_refused(), test_a_comment_in_another_project_is_out_of_scope(), test_a_comment_on_a_story_without_a_request_is_ignored(), test_a_malformed_comment_is_refused() (+12 more)

### Community 201 - "live_repos.py"
Cohesion: 0.11
Nodes (11): annotations(), mappings_of(), selected(), _never(), test_a_blocked_multi_repository_intake_is_reported_once(), get_issue(), test_a_rate_limited_reference_stores_nothing_and_retries_the_intake_job(), get_issue() (+3 more)

### Community 202 - "JiraOutcomeReporter"
Cohesion: 0.11
Nodes (8): 9. Durable Jira reporting, _adf(), _adf_text(), _classify(), JiraOutcomeReporter, _retry_after(), jira_reporter(), test_adf_always_has_a_block_node_even_for_blank_text()

### Community 203 - "RejectionCode"
Cohesion: 0.18
Nodes (16): RejectionCode, VerificationResult, JiraCloudSignatureVerifier, sign(), test_altered_body_mismatch(), test_malformed_signature(), test_missing_signature(), test_rejects_short_secret() (+8 more)

### Community 204 - "test_browser_login_redirect_docker.py"
Cohesion: 0.14
Nodes (13): _requirements(), bodies(), login(), _requirements(), test_a_307_or_308_answer_to_the_login_post_never_repeats_the_password(), test_a_get_redirect_chain_to_a_state_changing_path_never_reaches_it(), test_a_redirect_of_the_login_post_to_a_state_changing_path_is_not_followed(), test_a_second_submit_button_with_a_state_changing_query_makes_it_no_login_form() (+5 more)

### Community 205 - "test_stored_target.py"
Cohesion: 0.17
Nodes (15): RefusingPublisher, run(), test_a_branch_pushed_by_an_earlier_delivery_run_is_still_named(), test_a_failure_after_the_branch_was_pushed_names_the_branch(), test_a_failure_before_any_branch_still_says_no_branch_exists(), test_a_grant_revoked_before_publishing_reaches_no_publisher(), test_a_grant_revoked_before_the_baseline_stops_without_a_workspace(), test_a_missing_write_permission_is_terminal_and_names_the_permission() (+7 more)

### Community 206 - "pipeline.py"
Cohesion: 0.18
Nodes (14): AcceptanceCommandError, CommandResult, _block(), _cases(), CommandRunner, _commands(), _configured(), _ensure_work() (+6 more)

### Community 207 - "test_teardown_shield.py"
Cohesion: 0.15
Nodes (12): drain_teardowns(), tear_down(), _teardown_done(), Runtime, Sandboxes, test_a_second_cancellation_cannot_interrupt_the_teardown(), test_a_teardown_cut_off_by_cancellation_can_be_awaited_before_the_loop_closes(), test_both_steps_run_in_order() (+4 more)

### Community 208 - "_env.sh"
Cohesion: 0.15
Nodes (20): ensure_queue(), queue_attribute(), 10-sqs.sh script, 20-s3.sh script, create_table(), ensure_table(), gsi_layout(), 60-dynamodb.sh script (+12 more)

### Community 209 - "ReportState"
Cohesion: 0.13
Nodes (10): ReportState, rig(), test_a_permanent_failure_is_recorded_once(), test_a_report_is_stored_before_the_post_and_settles_out_of_the_retry_index(), test_a_stale_claim_is_recovered_once_and_concurrent_claims_get_one_winner(), test_cancel_settles_only_a_pending_report(), test_requeue_refuses_a_cancelled_report(), test_requeue_sends_only_a_permanent_failure_back_to_the_retry_index() (+2 more)

### Community 210 - "test_story_and_reporting.py"
Cohesion: 0.16
Nodes (15): CommentStatus, ReportOutcome, reporter(), test_a_permanent_comment_failure_is_reported_as_permanent(), test_a_retryable_comment_failure_is_reported_as_failed_not_raised(), test_comment_post_failures_are_classified(), test_comment_post_returns_the_created_comment_id(), test_comment_post_timeout_is_retryable_and_never_retried_inside() (+7 more)

### Community 211 - "test_verify_cli.py"
Cohesion: 0.17
Nodes (12): hub(), run(), settings(), test_a_missing_or_invalid_pat_fails_without_echoing_it(), test_a_next_page_on_another_host_is_refused(), test_a_transport_failure_is_sanitised(), test_an_unparseable_next_link_is_a_typed_failure_without_a_traceback(), test_json_output_is_one_document_without_the_token() (+4 more)

### Community 212 - "DynamoDB data model, job model and checkpointer"
Cohesion: 0.08
Nodes (24): 10.1 DynamoDB (`docs/services/dynamodb.md` at 2.5.0), 10.2 SQS and S3 (used by the job model and artifact store), 10.3 Bedrock Runtime (`docs/services/bedrock-runtime.md` at 2.5.0), 10.4 Gaps to design and test around, 10. Floci 2.5.0 verification, 11. LLM modes, 12. Where data lives, 13. Cost (+16 more)

### Community 213 - "test_sandbox_docker.py"
Cohesion: 0.11
Nodes (9): current_claim(), BaselineSource, box(), _docker(), docker_ready(), leftovers(), start(), test_the_planning_sandbox_cannot_change_the_workspace() (+1 more)

### Community 214 - "test_node_checks_docker.py"
Cohesion: 0.18
Nodes (13): _check(), _docker(), docker_ready(), _pkg(), test_a_js_file_with_jsx_defers_to_the_repository_script(), test_a_jsx_change_is_judged_by_the_repository_lint_script_in_the_sandbox(), test_a_missing_native_binary_of_an_install_script_package_is_blocked(), test_a_syntax_error_fails_in_each_javascript_extension() (+5 more)

### Community 215 - "test_report_attachment_section.py"
Cohesion: 0.19
Nodes (11): AttachmentNote, attachment_report_section(), _shown_type(), _Attachments, _report(), _rig(), test_an_unreadable_manifest_does_not_block_the_report(), test_an_untrusted_mime_type_is_shown_only_as_a_plain_type() (+3 more)

### Community 217 - "JobFailedError"
Cohesion: 0.13
Nodes (14): JobFailedError, test_a_dead_hook_gets_the_code_and_a_failing_one_is_listed_again(), refused(), test_a_failing_on_dead_hook_never_escapes(), refused(), test_a_job_that_ends_dead_runs_its_kind_on_dead_hook_once(), on_dead(), refused() (+6 more)

### Community 218 - "aws_instance.worker"
Cohesion: 0.16
Nodes (21): aws_iam_instance_profile.worker, aws_iam_role_policy_attachment.worker_ssm, aws_iam_role.worker, aws_instance.worker, aws_s3_object.source, aws_security_group.worker, aws_vpc_security_group_egress_rule.worker, data.aws_iam_policy_document.assume_ec2 (+13 more)

### Community 219 - "doctor.py"
Cohesion: 0.18
Nodes (11): arch_label(), ca_status(), check_docker(), check_uv(), classify_error(), default_run(), find_python(), find_tool() (+3 more)

### Community 220 - "test_architecture.py"
Cohesion: 0.17
Nodes (14): files(), imports(), test_github_adapters_use_rest_only_and_keep_the_token_out_of_urls_and_processes(), test_github_writes_never_merge_force_or_touch_other_verbs(), test_no_redis_and_no_static_allowlist(), test_nothing_imports_a_sql_driver_orm_or_migration_tool(), test_only_the_anthropic_and_bedrock_providers_exist(), test_sdk_imports_are_confined() (+6 more)

### Community 221 - "test_node_image_release_workflow.py"
Cohesion: 0.14
Nodes (16): _steps(), test_checkout_does_not_keep_the_token(), test_every_third_party_action_is_pinned_to_a_full_commit_sha(), test_exactly_one_published_digest_is_required(), test_it_deploys_nothing_approves_nothing_and_writes_to_no_repository(), test_it_runs_the_existing_harness_unchanged_and_requires_linux(), test_only_the_node_image_is_built_tagged_or_pushed(), test_the_evidence_is_kept_even_when_a_step_fails() (+8 more)

### Community 222 - "test_execution_references.py"
Cohesion: 0.20
Nodes (18): check(), run(), test_a_deleted_module_still_loaded_by_name_is_blocked(), test_a_hidden_assertion_or_an_aliased_block_is_not_evidence(), test_a_launch_inside_a_test_that_cannot_pass_is_not_evidence(), test_a_literal_dynamic_reference_links_the_module(), test_a_load_whose_failure_is_expected_or_swallowed_is_not_evidence(), test_a_test_helper_that_runs_the_command_counts() (+10 more)

### Community 223 - "Advanced: the default is fine"
Cohesion: 0.10
Nodes (19): 6.1 Approval gates, Advanced: the default is fine, Agent loop semantics, Branch names, Budgets and limits, Common (all processes), Configuration (environment contract), GitHub (+11 more)

### Community 224 - "Local end-to-end run: one real Jira issue, one command"
Cohesion: 0.10
Nodes (21): Approval signing key, Approvals, reports and failed jobs, Command reference, Dry run, then the real run, Duplicates, `.env` settings for a real run, Issue Summary, Jira issues, runs and results (+13 more)

### Community 225 - "data.tf"
Cohesion: 0.17
Nodes (20): aws_cloudwatch_metric_alarm.jobs_dlq, aws_dynamodb_table.this, aws_iam_role_policy.worker, aws_s3_bucket_lifecycle_configuration.this, aws_s3_bucket_public_access_block.this, aws_s3_bucket_server_side_encryption_configuration.this, aws_s3_bucket.this, aws_secretsmanager_secret.worker (+12 more)

### Community 226 - "RunnerFrame"
Cohesion: 0.13
Nodes (5): attribute(), created_files_status(), FrameOutcomes, _ids_dropped(), RunnerFrame

### Community 227 - "test_bedrock_proxy.py"
Cohesion: 0.17
Nodes (10): _docker(), _image(), MemoryStore, Proxy, proxy(), read_file(), settings(), test_a_stream_is_translated_into_bedrock_events() (+2 more)

### Community 228 - "test_jira_attachments.py"
Cohesion: 0.17
Nodes (11): _att(), _raw(), _reader(), test_attachment_metadata_is_kept_and_urls_are_dropped(), test_download_errors_map_to_jira_errors(), test_download_refuses_a_non_numeric_id_before_any_request(), test_download_timeouts_are_retried_then_raised_as_retryable(), test_download_uses_the_id_path_redirect_false_and_auth() (+3 more)

### Community 229 - "test_login_runner.py"
Cohesion: 0.17
Nodes (12): granted(), post(), PostRoute, test_a_route_decision_that_raises_is_a_refusal_never_a_hang(), test_a_valid_login_reaches_the_driver_with_the_default_timeout(), test_credentials_are_scrubbed_from_every_output_the_page_can_influence(), test_login_arguments_are_validated_and_errors_never_echo_values(), test_no_grant_expired_grant_and_used_grant_mean_read_only() (+4 more)

### Community 230 - "test_doctor.py"
Cohesion: 0.18
Nodes (13): fake_run(), test_ca_status_reports_names_and_never_contents(), test_classify_error(), test_docker_states(), test_main_explain_and_script_runs_with_plain_python(), test_make_doctor_target_exists_and_python_version_pinned(), test_make_guard_reports_missing_uv_instead_of_make_error(), test_python_found_via_uv_then_path_and_wrong_version_rejected() (+5 more)

### Community 231 - "acceptance/report.py"
Cohesion: 0.19
Nodes (13): owner_authorization(), AcceptanceReport, _actual(), build_report(), _focus(), _gate(), _handoff(), _matrix() (+5 more)

### Community 232 - "test_node_image_docker.py"
Cohesion: 0.17
Nodes (12): check_image_present(), _docker(), docker_ready(), _exec(), sandbox(), test_a_python_image_is_never_taken_for_the_node_image(), test_node_options_are_empty_in_the_sandbox(), test_the_effective_controls_are_recorded_for_the_linux_acceptance_run() (+4 more)

### Community 233 - "test_browser_image_release_workflow.py"
Cohesion: 0.15
Nodes (14): _steps(), test_checkout_does_not_keep_the_token(), test_every_third_party_action_is_pinned_to_a_full_commit_sha(), test_exactly_one_published_digest_is_required(), test_it_deploys_nothing_approves_nothing_and_writes_to_no_repository(), test_it_runs_the_existing_harness_unchanged_and_requires_linux(), test_the_evidence_is_kept_even_when_a_step_fails(), test_the_image_is_built_once_and_only_in_the_publish_job() (+6 more)

### Community 234 - "test_execution_image_release_workflow.py"
Cohesion: 0.15
Nodes (14): _steps(), test_checkout_does_not_keep_the_token(), test_every_third_party_action_is_pinned_to_a_full_commit_sha(), test_exactly_one_published_digest_is_required(), test_it_deploys_nothing_approves_nothing_and_writes_to_no_repository(), test_it_runs_the_existing_harness_unchanged_and_requires_linux(), test_the_evidence_is_kept_even_when_a_step_fails(), test_the_image_is_built_once_and_only_in_the_publish_job() (+6 more)

### Community 235 - "test_linux_sandbox_workflow.py"
Cohesion: 0.10
Nodes (4): test_every_approved_image_is_pulled_by_digest_and_never_built(), test_every_third_party_action_is_pinned_to_a_full_commit_sha(), test_it_runs_on_a_hosted_ubuntu_runner_with_a_timeout(), test_it_touches_no_secret_deployment_or_repository_write_path()

### Community 236 - "module.webhook"
Cohesion: 0.14
Nodes (16): aws_cloudwatch_log_group.worker, aws_secretsmanager_secret.webhook, Terraform module: infra/terraform/aws, module.webhook, output.bucket_name, output.webhook_api_id, output.webhook_function_name, output.webhook_secret_name (+8 more)

### Community 237 - "test_checkpointer.py"
Cohesion: 0.18
Nodes (8): _build(), RecordingSaver, test_a_checkpoint_with_an_implementation_plan_round_trips_without_a_warning(), test_the_built_saver_uses_the_allow_listed_serializer_everywhere(), test_the_checkpoint_ttl_follows_acca_checkpoint_ttl_days(), test_the_local_saver_uses_the_app_session_and_the_floci_endpoint_for_s3(), test_without_an_override_s3_offload_has_no_endpoint(), _warnings()

### Community 238 - "test_sandbox_cleanup.py"
Cohesion: 0.19
Nodes (7): _PlantsEntry, _Raises, test_an_agent_created_link_or_special_file_fails_the_attempt_closed(), test_the_sandbox_and_workspace_are_cleaned_when_the_agent_raises(), test_the_sandbox_and_workspace_are_cleaned_when_the_phase_is_cancelled(), _to_implementation(), _workspaces()

### Community 239 - "check_execution_image.py"
Cohesion: 0.21
Nodes (9): build_argv(), ca_file(), _dotenv_value(), expected_protocol(), image_protocol(), inspect_image(), main(), resolve_image() (+1 more)

### Community 240 - "acceptance/runner.py"
Cohesion: 0.15
Nodes (7): guard_argv(), SubprocessRunner, test_a_timeout_is_exit_124(), test_apply_push_and_vendor_hosts_are_refused(), test_catalog_commands_are_allowed_and_do_not_apply(), test_child_processes_see_no_vendor_credentials(), test_terraform_gate_initialises_each_root_without_a_backend_before_validate()

### Community 241 - "test_webhook_ingress_policy.py"
Cohesion: 0.18
Nodes (12): _actions(), _policy(), _statement(), test_dynamodb_grants_exactly_the_intake_actions_on_the_table_only(), test_dynamodb_is_limited_to_the_intake_partitions(), test_logs_are_limited_to_the_function_log_group(), test_no_other_service_is_granted(), test_policy_has_only_the_dynamodb_and_logs_statements() (+4 more)

### Community 242 - "CostReporter"
Cohesion: 0.16
Nodes (6): CostReporter, run(), test_failed_task_report_prints_its_accumulated_cost(), status(), test_paused_attempts_are_not_reported_until_they_finish(), test_worker_restart_recovers_session_and_task_totals_from_persisted_records()

### Community 244 - "JobRetryableError"
Cohesion: 0.16
Nodes (8): 6.2 Refusal, retry and failure paths, 6. End-to-end workflow, 5.4 Retries and failure, Failure, retry and idempotency, JobRetryableError, _OvertakenError, DeliveryOutcomeUnknownError, FailureReportError

### Community 245 - "ADR-010: Dynamic dependency provisioning by trusted infrastructure"
Cohesion: 0.12
Nodes (17): ADR-010: Dynamic dependency provisioning by trusted infrastructure, Alternatives, Amendment: manifest discovery (2026-12-04), Behaviour before this ADR (C2), Context, Decision, Hardening and verified behaviour (2026-11-26), Implemented form (+9 more)

### Community 246 - "with"
Cohesion: 0.15
Nodes (17): GITHUB_TOKEN, IMAGE_PIN_SOURCE, steps, env, id, if, name, run (+9 more)

### Community 247 - "with"
Cohesion: 0.15
Nodes (17): GITHUB_TOKEN, IMAGE_PIN_SOURCE, steps, env, id, if, name, run (+9 more)

### Community 248 - "with"
Cohesion: 0.15
Nodes (17): GITHUB_TOKEN, IMAGE_PIN_SOURCE, steps, env, id, if, name, run (+9 more)

### Community 249 - "floci"
Cohesion: 0.12
Nodes (16): name, name, FLOCI_SERVICES_DOCKER_NETWORK, FLOCI_SERVICES_UI_ENABLED, container_name, environment, networks, ports (+8 more)

### Community 250 - "test_change_retry.py"
Cohesion: 0.21
Nodes (9): assigned(), LosingRaces, Sleeps, test_a_lost_race_reruns_start_attempt_in_a_new_unit_of_work(), test_every_mutation_is_retried(), test_genuine_conflicts_are_not_retried(), conflicting(), conflict() (+1 more)

### Community 251 - "parse_task_options"
Cohesion: 0.27
Nodes (10): parse_task_options(), TaskOptionError, checkboxes(), issue_with(), test_a_value_that_is_not_an_option_list_is_refused(), test_an_unknown_label_is_a_typed_refusal(), test_missing_null_or_empty_is_no_option_so_no_tests(), test_the_add_tests_checkbox_is_the_one_option() (+2 more)

### Community 252 - "main"
Cohesion: 0.18
Nodes (8): run_acceptance(), main(), run(), cli(), _report(), test_a_blocked_report_exits_1(), test_acceptance_without_a_command_exits_2(), test_local_exits_0_only_for_technical_approval()

### Community 253 - "._serve"
Cohesion: 0.20
Nodes (4): _close(), close_response_head(), _Flow, _pipe()

### Community 255 - "good_capture"
Cohesion: 0.13
Nodes (7): good_capture(), test_a_screenshot_that_could_not_be_saved_says_so_and_never_claims_evidence(), test_commands_are_serialised_so_a_click_cannot_race_a_fill(), call(), test_distinct_screenshots_are_capped_per_phase(), test_screenshot_returns_a_real_image_block_and_a_short_text_never_base64_text(), SecretPort

### Community 256 - "test_settings_docs.py"
Cohesion: 0.22
Nodes (13): configuration_rows(), documented_names(), env_name(), example_blocks(), secret_names(), setting_names(), test_env_example_assigns_a_short_list_of_settings_once_each(), test_env_example_offers_the_optional_settings_commented_out() (+5 more)

### Community 257 - "LLM API usage and cost tracking"
Cohesion: 0.13
Nodes (11): Bedrock (staging and production), Limitations, LLM API usage and cost tracking, Pricing, Provider and model, Reports, Runaway-cost guards (any model), Verified run: KAN-7, 2026-11-25 (+3 more)

### Community 258 - "Operations runbook: local commands and troubleshooting"
Cohesion: 0.12
Nodes (16): 1. Daily commands, 3. How to read a failed issue, 4. Issue attachments: skipped files and attachment failures, 5. Why the draft PR line can be empty in `run-issue`, 6. Workspace limits and the workspace reaper, 7. Agent loop: repair cycles, budgets and retries, 8. Review revisions (`/revise`, ADR-022), Commit identity (+8 more)

### Community 259 - "linux-sandbox-acceptance.yml"
Cohesion: 0.12
Nodes (15): runs-on, timeout-minutes, concurrency, cancel-in-progress, group, defaults, run, jobs (+7 more)

### Community 260 - "Page"
Cohesion: 0.30
Nodes (14): collect_pages(), Page, _fetcher(), fetch(), test_collects_all_pages(), test_empty_first_page(), fetch(), test_exact_boundary_is_not_truncated() (+6 more)

### Community 261 - "test_command_policy.py"
Cohesion: 0.26
Nodes (13): check(), test_allowed_commands(), test_bad_cwd(), test_cross_family_executables_are_rejected(), test_cwd_ok(), test_denied_commands(), test_empty_argv(), test_environment_is_allow_listed() (+5 more)

### Community 262 - "Getting started: setup and run"
Cohesion: 0.13
Nodes (15): 10. Local POC demo on Floci, 1. Prerequisites, 2. Install and configure, 3. Local AWS (Floci), images and the webhook Lambda, 4. Jira webhook, 5. Choose repositories (no registration), 6. Run the worker, 7. Create an issue (+7 more)

### Community 263 - "steps"
Cohesion: 0.13
Nodes (15): steps, IMAGE_PIN_SOURCE, REQUIRE_DOCKER, env, if, name, run, uses (+7 more)

### Community 264 - "aws/variables.tf"
Cohesion: 0.24
Nodes (14): data.aws_vpc.worker, local.worker_environment, var.app_env, var.aws_region, var.browser_enabled, var.checkpoint_ttl_days, var.git_commit_identity_email, var.git_commit_identity_name (+6 more)

### Community 265 - "esm/package.json"
Cohesion: 0.15
Nodes (11): yocto-queue, ms, q, dependencies, ms@2.1.3, yocto-queue@1.1.1, ms, name (+3 more)

### Community 266 - "issue_status"
Cohesion: 0.16
Nodes (6): issue_status(), _status_stores(), _StatusTable, test_issue_status_reads_job_attempt_and_report_from_dynamodb(), test_issue_status_shows_the_parent_and_every_child(), test_issue_status_without_a_report_or_request()

### Community 267 - "._child_detail"
Cohesion: 0.15
Nodes (7): blocked_by_validation(), blocked_notice(), clarification_detail(), _blocked_lines(), _option_lines(), test_every_blocking_code_has_a_short_hint(), test_which_blocked_attempts_validation_blocked()

### Community 268 - "build_parser"
Cohesion: 0.13
Nodes (8): add_acceptance_parser(), add_github_parser(), build_parser(), add_mappings_parser(), add_parsers(), _reason(), test_the_json_flag_is_parsed_and_strict_is_gone(), test_the_suggested_verify_command_parses_with_the_real_cli()

### Community 269 - "make_open"
Cohesion: 0.15
Nodes (12): make_open(), test_a_secret_is_never_typed_into_a_page(), test_clicks_on_sensitive_controls_are_refused_for_a_human(), test_invalid_arguments_never_reach_the_browser(), test_login_uses_only_a_listed_reference_and_never_shows_a_value(), test_ordinary_controls_are_not_blocked(), test_runtime_errors_become_fixed_codes(), test_typed_text_has_a_budget_per_phase() (+4 more)

### Community 270 - "Multi-repository issues"
Cohesion: 0.14
Nodes (14): Choosing repositories: Summary keywords, Cross-repository contracts, Declaration format, Description annotations (optional), Failure codes, Failures, retries and idempotency, Jira reporting (parent issue), Lifecycle (+6 more)

### Community 271 - "RepositoryAccessError"
Cohesion: 0.19
Nodes (3): ProviderRepositoryState, RepositoryAccessError, _NoToken

### Community 272 - "AI Code Change Agent: High-Level Design"
Cohesion: 0.15
Nodes (13): 10. Known limitations, 11. Deferred decisions (not implemented), 12. Last verified, 1. Purpose, 2. Scope, 3. System overview, 4. System context, 5. Container and runtime architecture (+5 more)

### Community 273 - "Code graph (Graphify)"
Cohesion: 0.15
Nodes (12): Changing the Graphify version, CI validation (opt-in), Code graph (Graphify), Commands, Limits, Merge conflicts, Normal use, Required check (administrators) (+4 more)

### Community 274 - "test_node_adapter_wiring.py"
Cohesion: 0.24
Nodes (6): accepted_languages(), _settings(), test_a_typecheck_script_is_read_from_package_json(), test_no_or_invalid_package_json_has_no_typecheck_script(), test_with_a_node_image_the_node_adapter_derives_every_part(), test_without_a_node_image_only_python_is_registered()

### Community 275 - "safe_prose"
Cohesion: 0.26
Nodes (9): safe_prose(), test_a_dot_inside_a_name_is_not_a_sentence_end(), test_a_long_text_ends_after_its_last_whole_sentence(), test_a_secret_beyond_the_cut_still_withholds_the_whole_text(), test_a_text_that_fits_is_unchanged_apart_from_its_whitespace(), test_one_unbroken_token_is_cut_where_it_must_be(), test_other_sentence_ends_count(), test_the_limit_is_never_exceeded() (+1 more)

### Community 276 - "Architecture decisions (owner-approved 2026-11-25)"
Cohesion: 0.17
Nodes (12): Architecture decisions (owner-approved 2026-11-25), Execution sandbox acceptance (2026-12-09), Local AWS emulator (2026-11-27), Node.js adapter (2026-12-12), Persistence on DynamoDB, SQS and S3 (2026-11-27), Platform test result capture (2026-12-05), Review feedback (2026-12-04), SDK finding recorded during implementation (+4 more)

### Community 277 - "local/main.tf"
Cohesion: 0.27
Nodes (9): aws_dynamodb_table.local, aws_s3_bucket.artifacts, aws_sqs_queue.jobs, aws_sqs_queue.jobs_dlq, Terraform module: infra/terraform/local, local.dynamodb_tables, local.prefix, provider.aws (+1 more)

### Community 278 - "ts/package.json"
Cohesion: 0.20
Nodes (11): @types/node, typescript, devDependencies, @types/node@22.9.0, typescript@5.6.3, name, private, scripts (+3 more)

### Community 281 - "test_e2e_support.py"
Cohesion: 0.26
Nodes (5): _docker(), ready(), test_a_live_sandbox_is_a_skip_with_a_reason(), test_everything_ready_means_no_skip(), test_missing_prerequisites_are_skips_with_a_reason()

### Community 283 - "test_boundaries.py"
Cohesion: 0.26
Nodes (7): imports(), test_the_agent_package_sees_the_browser_only_through_the_port_and_the_url_rules(), test_the_browser_package_is_confined_to_the_worker_and_the_container(), test_the_code_sandbox_and_the_dependency_proxy_do_not_know_about_the_browser(), test_the_pure_modules_use_only_the_standard_library(), test_the_webhook_path_and_the_agent_package_do_not_import_browser_code(), uses_browser()

### Community 284 - "test_issue_targets.py"
Cohesion: 0.29
Nodes (8): story(), test_a_documentation_link_in_the_environment_field_is_not_a_target(), test_a_url_in_the_environment_field_is_a_target(), test_an_ordinary_international_name_is_still_accepted(), test_every_issue_type_keeps_its_environment_field(), test_targets_of_both_fields_are_merged_and_deduplicated(), test_the_session_is_opened_for_exactly_the_issues_targets(), urls()

### Community 285 - "base64"
Cohesion: 0.29
Nodes (4): BasicAuthenticator, test_basic_header(), test_headers_returns_a_copy(), test_repr_and_str_never_expose_credentials()

### Community 286 - "Docker debugging"
Cohesion: 0.18
Nodes (10): AWS CLI against Floci (read-only checks), Compose: status and logs, ctop (live resource use), dive (image layers), Docker debugging, Floci web console, lazydocker (terminal UI), Sandboxes and other worker containers: safe filters (+2 more)

### Community 287 - "AI Code Change Agent"
Cohesion: 0.18
Nodes (11): AI Code Change Agent, Documentation, End-to-end flow, Features, Not built yet, Opt-in and opt-out, Pending testing, Quick start (+3 more)

### Community 290 - "egress_proxy.py"
Cohesion: 0.33
Nodes (6): decide(), global_addresses(), handle(), log(), main(), pipe()

### Community 291 - "_no_real_github_or_jira"
Cohesion: 0.22
Nodes (6): _isolated_cwd(), _no_real_github_or_jira(), guarded(), guarded_async(), _refuse_vendors(), settings()

### Community 293 - "test_attachment_context.py"
Cohesion: 0.31
Nodes (5): _attachment(), _blocks(), _model(), test_a_pdf_reaches_the_model_unsummarised_on_every_turn(), test_images_and_a_pdf_together_reach_every_turn()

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

### Community 299 - "Automated Jira-to-draft-PR pipeline"
Cohesion: 0.22
Nodes (9): Automated Jira-to-draft-PR pipeline, Automatic policy gates, Configuration (production-like), Flow, Jira reporting, LLM cost, Onboarding a repository (no registration, no redeploy), Several repositories in one issue (+1 more)

### Community 300 - "Jira webhook setup"
Cohesion: 0.22
Nodes (9): Jira webhook setup, Local POC demo on Floci, Reporting (optional), Repository declaration in the Summary, Request contract, Responses and duplicate behaviour, Review revisions (`/revise`), Task option: Add tests (optional) (+1 more)

### Community 301 - "scripts/package.json"
Cohesion: 0.28
Nodes (8): bufferutil, esbuild, dependencies, bufferutil@4.0.8, esbuild@0.24.0, name, private, version

### Community 302 - "docker/__init__.py"
Cohesion: 0.28
Nodes (3): test_ordinary_paths_are_not_state_changing(), test_state_changing_paths_are_recognised_after_percent_decoding(), test_the_small_png_chunks_have_fixed_sizes_so_nothing_hides_in_them()

### Community 303 - "compilerOptions"
Cohesion: 0.22
Nodes (8): compilerOptions, module, noEmit, skipLibCheck, strict, target, types, include

### Community 305 - "Architecture"
Cohesion: 0.25
Nodes (8): Architecture, Attempt states, Components, Flow, Issue attachments, Multi-repository issues and research, State and persistence, Why the agent cannot validate itself

### Community 306 - "Deploy ACCA"
Cohesion: 0.25
Nodes (8): 1. Test the whole stack locally on Floci, 2. What you need for AWS, 3. Apply, 4. Set the secrets, 5. Check, 6. Update and destroy, A real run on the local instance (optional; calls Jira, GitHub and a paid model), Deploy ACCA

### Community 307 - "How the project works (end to end)"
Cohesion: 0.25
Nodes (8): Components, How the project works (end to end), Local run from a fresh clone, Multi-repository issue, Optional: investigate a website the issue names, Safety in one place, Single-repository issue, Where to go next

### Community 308 - "Python execution and documentation research"
Cohesion: 0.25
Nodes (8): Allowed commands, Dependency preparation (ADR-010), Documentation research (harness side), Execution image, Pytest plugins and validation outcomes, Python execution and documentation research, Sandbox, TODO: other languages

### Community 310 - "execution/browser/__init__.py"
Cohesion: 0.32
Nodes (3): make(), test_a_hostile_value_stays_one_argument(), test_deny_additions_become_flag_value_pairs()

### Community 312 - "test_floci_support.py"
Cohesion: 0.36
Nodes (5): require_loopback(), test_loopback_endpoints_are_accepted(), test_non_loopback_endpoints_are_refused(), test_unique_names_differ(), test_wait_until_returns_value_and_times_out()

### Community 314 - "test_unit_of_work_update.py"
Cohesion: 0.46
Nodes (5): publish(), test_one_operation_per_item_after_an_update(), test_update_is_buffered_seen_by_later_reads_and_sent_as_update(), test_update_needs_an_item_read_and_a_matching_image(), uow_with_draft()

### Community 315 - "4. Persistence"
Cohesion: 0.29
Nodes (7): 4.1 Tables, 4.2 Index usage, 4.4 Conditional writes, `row_version` and transactions, 4.5 Idempotency guards, 4.6 Transactional outbox, 4.8 TTL and retention, 4. Persistence

### Community 319 - "test_both_phases_receive_the_validated_attachments_downloaded_once"
Cohesion: 0.33
Nodes (3): _record(), test_both_phases_receive_the_validated_attachments_downloaded_once(), test_without_a_collector_the_story_is_text_only_as_before()

### Community 320 - "Captures"
Cohesion: 0.38
Nodes (5): big(), Captures, test_exactly_the_budget_is_allowed_and_one_byte_more_is_not(), test_images_over_the_phase_byte_budget_are_refused_and_not_counted(), test_the_byte_budget_is_per_tool_set_not_global()

### Community 321 - "test_a_permanently_unreadable_failure_detail_falls_back_to_a_minimal_report"
Cohesion: 0.29
Nodes (3): test_a_permanent_agent_error_is_not_reported_as_temporary(), test_a_permanently_unreadable_failure_detail_falls_back_to_a_minimal_report(), corrupt()

### Community 323 - "AWS deployment readiness"
Cohesion: 0.33
Nodes (6): 1. What is proven locally, 2. Service-to-component map, 3. What a real deployment still needs (needs approval), 4. Floci gaps to remember, AWS deployment readiness, Cost (summary)

### Community 324 - "floci"
Cohesion: 0.33
Nodes (5): FLOCI_SERVICES_EC2_IMAGE_CATALOG_PATH, environment, volumes, services, floci

### Community 326 - "test_check_image_present_reads_the_result_protocol_label"
Cohesion: 0.40
Nodes (3): test_check_image_present_never_pulls(), fake_run(), test_check_image_present_reads_the_result_protocol_label()

### Community 328 - "ADR-012: LLM usage and cost ledger"
Cohesion: 0.40
Nodes (4): ADR-012: LLM usage and cost ledger, Consequences, Context, Decision

### Community 329 - "ADR-014: Floci as the local AWS emulator"
Cohesion: 0.40
Nodes (5): ADR-014: Floci as the local AWS emulator, Consequences, Context, Decision, Rejected alternatives

### Community 330 - "ADR-016: Native Lambda webhook ingress behind an API Gateway HTTP API"
Cohesion: 0.40
Nodes (5): ADR-016: Native Lambda webhook ingress behind an API Gateway HTTP API, Consequences, Context, Decision, Rejected alternatives

### Community 331 - "ADR-020: Repository registry removed"
Cohesion: 0.40
Nodes (4): ADR-020: Repository registry removed, Consequences, Context, Decision

### Community 332 - "ADR-021: Owner-scoped credentials and Jira-field-authoritative repository selection"
Cohesion: 0.40
Nodes (5): ADR-021: Owner-scoped credentials and Jira-field-authoritative repository selection, Consequences, Context, Decision, GitHub App (future, out of scope)

### Community 333 - "ADR-023: The Jira Summary's keywords select repositories through a mapping table"
Cohesion: 0.40
Nodes (5): ADR-023: The Jira Summary's keywords select repositories through a mapping table, Consequences, Context, Decision, Relation to ADR-020

### Community 334 - "ADR-024: Platform-owned test result capture"
Cohesion: 0.40
Nodes (4): ADR-024: Platform-owned test result capture, Consequences, Context, Threat model and what stays open

### Community 335 - "Rates"
Cohesion: 0.40
Nodes (3): _from_doc(), Rates, _rates()

### Community 337 - "reference_sources.yaml"
Cohesion: 0.50
Nodes (3): allowed_hosts, secondary_hosts, version

### Community 338 - "Architecture documentation"
Cohesion: 0.50
Nodes (4): Architecture documentation, Diagrams, Last verified, Regenerating the diagrams

### Community 339 - "ADR-013-multi-repository-fan-out.md"
Cohesion: 0.50
Nodes (3): ADR-013: Multi-repository Stories by parent/child fan-out, Decision, Rejected alternatives

### Community 340 - "ADR-018: Host-bound browser credentials, a single login POST, screenshots the model can see, browser evidence"
Cohesion: 0.50
Nodes (4): ADR-018: Host-bound browser credentials, a single login POST, screenshots the model can see, browser evidence, Consequences, Context, Decision

### Community 341 - "ADR-019: Live PAT repository resolution"
Cohesion: 0.50
Nodes (4): ADR-019: Live PAT repository resolution, Consequences, Context, Decision

### Community 342 - "ADR-022: Same-PR review revisions triggered by a Jira comment"
Cohesion: 0.50
Nodes (4): ADR-022: Same-PR review revisions triggered by a Jira comment, Consequences, Context, Decision

### Community 343 - "S2114-DEPLOYMENT-READINESS-REPORT.md"
Cohesion: 0.50
Nodes (3): Readiness decision, Remaining blockers, S2114 deployment readiness report

### Community 344 - "_in_monitor_thread"
Cohesion: 0.67
Nodes (3): _in_monitor_thread(), body(), settle()

## Knowledge Gaps
- **8 isolated node(s):** `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_DEFAULT_REGION`, `AWS_REGION`, `AWS_CONFIG_FILE` (+3 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 4208 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **98 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Settings` connect `Settings` to `typing`, `Outcome`, `RepositorySelectionError`, `safety.py`, `test_settings_docs.py`, `composition.py`, `attachments.py`, `CodeChangeService`, `test_run_issue.py`, `SubprocessRunner`, `test_node_adapter_wiring.py`, `test_resolver_tls.py`, `ArtifactKind`, `test_settings.py`, `test_release_enforcement.py`, `ArtifactScope`, `test_browser_release.py`, `test_pipeline_floci.py`, `publish_rig`, `ConfigurationError`, `test_checkpointer_dynamo.py`, `MemoryChanges`, `usage_store.py`, `LocalFilesystemArtifactStore`, `publisher.py`, `_no_real_github_or_jira`, `test_coding_agent.py`, `test_agent_integration.py`, `GitHub setup (personal access token)`, `test_model_fallback.py`, `browser_tools.py`, `GitHubTokenAuth`, `test_closeout_regressions.py`, `test_errors.py`, `test_pipeline.py`, `deploy_webhook_lambda_floci.py`, `local_status.py`, `cost_ledger.py`, `dynamo.py`, `test_aws_terraform.py`, `operations.py`, `test_token.py`, `GateStatus`, `test_private_policy.py`, `test_operations.py`, `InMemoryWebhookRepository`, `pipeline.py`, `test_browser_e2e_offline.py`, `test_revision_dynamo.py`, `test_verify_cli.py`, `cli/mappings.py`, `test_acceptance_can_build_no_publisher_and_no_reporter`, `Advanced: the default is fine`, `test_jira_webhook_simulator.py`, `canonical_host`, `collector.py`, `test_bedrock_proxy.py`, `test_reference_hosts.py`, `test_llm_provider.py`, `test_node_image.py`, `test_checkpointer.py`, `env_contract.py`, `test_webhook_ingress_policy.py`, `test_execution_adapters.py`, `test_publisher_revision.py`, `test_slice4_config.py`, `test_image_identity.py`, `AI Code Change Agent: Low-Level Design`?**
  _High betweenness centrality (0.024) - this node is a cross-community bridge._
- **Are the 195 inferred relationships involving `Settings` (e.g. with `2.3 Configuration loading` and `Configuration (environment contract)`) actually correct?**
  _`Settings` has 195 INFERRED edges - model-reasoned connections that need verification._
- **What connects `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_DEFAULT_REGION` to the rest of the system?**
  _8 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `typing` be split into smaller, more focused modules?**
  _Cohesion score 0.02067081399558935 - nodes in this community are weakly interconnected._
- **Why does `DockerWorkspaceRuntime` connect `DockerWorkspaceRuntime` to `json`, `composition.py`, `steps.py`, `DependencyRequest`, `CheckKind`, `validation/schemas.py`, `test_workspace_limits.py`, `SubprocessRunner`, `FileChange`, `test_docker_workspace.py`, `LocalFilesystemArtifactStore`, `ListBaseline`, `test_coding_agent.py`, `browser_tools.py`, `command_policy.py`, `BaselineError`, `DependencyFailureCode`, `CheckStatus`, `DockerSandbox`, `WorkspaceHandle`, `AttemptStatus`, `test_sandbox_docker.py`, `test_node_checks_docker.py`, `test_workspace_reaper.py`, `test_linux_sandbox_acceptance.py`, `pytest`?**
  _High betweenness centrality (0.024) - this node is a cross-community bridge._
- **Are the 16 inferred relationships involving `Table` (e.g. with `DynamoChangeUnitOfWork` and `DynamoJiraReportStore`) actually correct?**
  _`Table` has 16 INFERRED edges - model-reasoned connections that need verification._
- **Should `Outcome` be split into smaller, more focused modules?**
  _Cohesion score 0.02714152012216147 - nodes in this community are weakly interconnected._