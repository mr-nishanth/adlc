# Graph Report - ai-code-change-agent

## Corpus Check
- 726 files · ~686,612 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 23 file(s) not represented in the graph (top: (none) 12, .tftpl 3, .example 2)

## Summary
- 15290 nodes · 51726 edges · 408 communities (316 shown, 92 thin omitted)
- Extraction: 84% EXTRACTED · 16% INFERRED · 0% AMBIGUOUS · INFERRED: 8415 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- typing
- validation/schemas.py
- orchestration/intake.py
- workspaces/models.py
- DependencyPolicyError
- CodeChangeService
- CodeChangeAttempt
- DockerWorkspaceRuntime
- test_coding_agent.py
- agent.py
- composition.py
- test_run_issue.py
- ListBaseline
- httpx
- pytest
- change_store.py
- FileChange
- deploy_webhook_lambda_floci.py
- steps.py
- test_multirepo.py
- CheckStatus
- receive.py
- Coordinator
- S3ArtifactStore
- ImplementationPlan
- Settings
- attachments.py
- test_login_adapter.py
- hashlib
- inventory.py
- MemoryChanges
- StepResult
- Outcome
- DynamoUnitOfWork
- publisher.py
- ProcessResult
- BaselineError
- test_outcome_classification.py
- test_lambda_handler.py
- test_dependency_preparer.py
- GitHubTokenAuth
- make_rig
- ConfigurationError
- test_worker.py
- Decision
- test_linux_sandbox_acceptance_script.py
- DestinationPolicy
- test_session.py
- revision.py
- Table
- ReferenceRefusedError
- source_coverage.py
- test_baseline_reader.py
- keys.py
- Job
- MetadataVerifier
- CommandPolicy
- AttemptStatus
- node_project.py
- test_pipeline_floci.py
- browser/test_evidence.py
- publish_rig
- test_operations.py
- test_browser_e2e_local.py
- test_dependency_inventory.py
- test_browser_e2e_offline.py
- test_slice5_security_fixes.py
- test_proxy.py
- ArtifactScope
- jira/errors.py
- workspaces/errors.py
- DynamoSqsJobQueue
- ResolverEgress
- json
- test_credentials.py
- test_source_coverage.py
- test_dead_jobs.py
- ChangeConflictError
- CodeChangeRequest
- session.py
- ParentStatus
- main.py
- test_linux_sandbox_workflow.py
- browser/runner.py
- BrowserSession
- execution_adapters.py
- workflow.py
- delivered
- test_tool_trace.py
- test_lambda_package.py
- test_revision_slots.py
- targets.py
- run_issue.py
- cli/mappings.py
- test_receive_webhook.py
- usage.py
- ArtifactMeta
- dynamo.py
- cli.py
- LocalFilesystemArtifactStore
- test_aws_clients.py
- test_linux_sandbox_acceptance.py
- test_node_image.py
- test_workspace_limits.py
- argparse
- test_architecture.py
- test_revision_dynamo.py
- ArtifactService
- PlaywrightDriver
- test_review_fixes.py
- repair.py
- test_result_capture.py
- test_dependency_selection.py
- frame_untrusted
- test_llm_provider.py
- test_queue_stubbed.py
- FakeGitHub
- test_workflow_browser.py
- make_client
- test_result_capture_fix_wave2.py
- test_login_runner.py
- TaskOption
- aws_lambda_function.webhook
- github.py
- test_stored_target.py
- test_slice4_config.py
- uuid
- test_intake_resolution.py
- test_transient_step_errors.py
- test_collector.py
- ManifestError
- run_launcher
- FakeDriver
- templates.py
- costs/report.py
- mapper.py
- test_publisher_revision.py
- test_portable_paths.py
- DurableJiraReporter
- test_pytest_env.py
- pipeline.py
- aws_local_test.py
- test_s2125_acceptance_smoke.py
- fs.py
- browser_tools.py
- PriceTable
- test_reference_search.py
- test_costs.py
- test_makefile.py
- test_artifact_service.py
- test_branch_format.py
- browser_proxy.py
- test_change_store_dynamo.py
- json_response
- usage_store.py
- score.py
- test_reference_hosts.py
- test_resolver_tls.py
- test_delivery_and_report_retry.py
- result_frames.py
- test_closeout_regressions.py
- LimitBreach
- test_usage_dynamo.py
- test_delivery_evidence.py
- test_blocked_validation.py
- safety.py
- test_aws_terraform.py
- test_checkpointer_dynamo.py
- test_execution_release_candidate.py
- test_browser_release.py
- FakeContext
- test_graphify_hook.py
- test_checkpointer.py
- CommentJira
- .run_once
- world.py
- test_agent_tools.py
- test_env_scripts.py
- graphify-validation.yml
- test_model_fallback.py
- aws/outputs.tf
- test_local_status.py
- live_repos.py
- test_errors.py
- test_execution_image.py
- lambda_handler.py
- ArtifactKind
- frame
- test_delivery_eligibility.py
- environment
- test_agent_integration.py
- test_resolver_tls_docker.py
- test_repair_cycles.py
- acca_pytest_launcher.py
- browser-image-release.yml
- execution-image-release.yml
- node-image-release.yml
- GateStatus
- credentials.py
- HostAddresses
- support/crash_worker.py
- CliStores
- ResumeHandler
- test_workspace_reaper.py
- logged_in_driver
- test_webhook_items.py
- acceptance/report.py
- test_browser_login_redirect_docker.py
- DockerSandbox
- test_teardown_shield.py
- _env.sh
- test_story_and_reporting.py
- test_node_checks_docker.py
- MemoryReportStore
- aws_instance.worker
- WorkspaceQuota
- JiraOutcomeReporter
- aws/variables.tf
- test_issue_targets.py
- reaper.py
- support/revisions.py
- doctor.py
- test_pipeline.py
- test_node_image_release_workflow.py
- test_execution_references.py
- DynamoDB data model, job model and checkpointer
- Local end-to-end run: one real Jira issue, one command
- to_rich_text
- test_bedrock_proxy.py
- test_jira_attachments.py
- run
- Architecture decisions (owner-approved 2026-11-25)
- AI Code Change Agent: Low-Level Design
- StoreOwnershipReader
- check_execution_image.py
- test_report_attachment_section.py
- test_workspace_reaper_dynamo.py
- test_webhook_ingress_policy.py
- test_node_dependency_toolchain.py
- parse_task_options
- Page
- test_doctor.py
- with
- with
- with
- floci
- _ProcessDuplex
- test_settings_docs.py
- ADR-010: Dynamic dependency provisioning by trusted infrastructure
- Operations runbook: local commands and troubleshooting
- linux-sandbox-acceptance.yml
- Result
- DeliveryOutcomeUnknownError
- Getting started: setup and run
- S2138: dynamic browser access (architecture)
- steps
- esm/package.json
- ReportState
- Ctx
- test_boundaries.py
- ._generate
- Multi-repository issues
- good_capture
- test_table_schema.py
- Code graph (Graphify)
- local/main.tf
- ts/package.json
- egress_proxy.py
- PythonContainerToolchain
- adf.py
- BasicAuthenticator
- tests/conftest.py
- Tally
- AI Code Change Agent: High-Level Design
- Docker debugging
- AI Code Change Agent
- build_reference_tools
- redact_sensitive
- acceptance/test_runner.py
- Node.js execution (JavaScript and TypeScript, npm only)
- GitHub setup (personal access token)
- secret_variants
- images
- scripts/__init__.py
- cjs/package.json
- TraceRecorder
- Clock
- Any
- test_opaque_entries.py
- Architecture
- Automated Jira-to-draft-PR pipeline
- LLM API usage and cost tracking
- Jira webhook setup
- scripts/package.json
- UUID
- end_revision_record
- _SpaceArbiter
- compilerOptions
- test_workflow_attachments.py
- _snap
- Deploy ACCA
- Dynamic dependency provisioning
- test_review_fixes2.py
- NodeContainerToolchain
- _Port
- How the project works (end to end)
- .__init__
- Handler
- AGENTS.md
- floci
- .handle
- test_check_image_present_reads_the_result_protocol_label
- ADR-012: LLM usage and cost ledger
- ADR-014: Floci as the local AWS emulator
- ADR-015: DynamoDB, SQS and S3 as the application's persistence
- ADR-016: Native Lambda webhook ingress behind an API Gateway HTTP API
- ADR-017: Jira Story attachments as multimodal agent input
- ADR-021: Owner-scoped credentials and Jira-field-authoritative repository selection
- ADR-023: The Jira Summary's keywords select repositories through a mapping table
- ADR-024: Platform-owned test result capture
- JobClaim
- JobRetryableError
- retry_delay_seconds
- protocol.py
- apigw.py
- Clock
- Docker
- test_an_overtaken_last_attempt_resumes_the_recorded_attempt
- reference_sources.yaml
- Architecture documentation
- ADR-013-multi-repository-fan-out.md
- ADR-018: Host-bound browser credentials, a single login POST, screenshots the model can see, browser evidence
- ADR-019: Live PAT repository resolution
- ADR-020: Repository registry removed
- ADR-022: Same-PR review revisions triggered by a Jira comment
- _in_monitor_thread
- provider_override.tf
- aws/.terraform.lock.hcl
- acca-prepare.sh
- webhook-ingress/.terraform.lock.hcl
- local/.terraform.lock.hcl
- load-secret.sh
- install-uv-macos.sh
- seccomp_profile.NOTICE.md
- sample_service/README.md
- ai-code-change-agent

## God Nodes (most connected - your core abstractions)
1. `Settings` - 260 edges
2. `Table` - 257 edges
3. `FileChange` - 206 edges
4. `DependencyPolicyError` - 196 edges
5. `ArtifactScope` - 183 edges
6. `CheckStatus` - 166 edges
7. `CodeChangeAttempt` - 154 edges
8. `CodeChangeSteps` - 152 edges
9. `make_rig()` - 147 edges
10. `ChangeOp` - 138 edges

## Surprising Connections (you probably didn't know these)
- `Decision` --references--> `CodingAgent`  [INFERRED]
  docs/decisions/ADR-012-llm-usage-and-cost-ledger.md → src/ai_code_change_agent/agents/coding/agent.py
- `Amendments (2026-11-25, owner-approved)` --references--> `search_docs()`  [INFERRED]
  docs/ARCHITECTURE-DECISIONS.md → src/ai_code_change_agent/agents/coding/tools.py
- `8. Security architecture` --references--> `search_docs()`  [INFERRED]
  docs/architecture/HLD.md → src/ai_code_change_agent/agents/coding/tools.py
- `12.1 Fields` --references--> `search_docs()`  [INFERRED]
  docs/architecture/LLD.md → src/ai_code_change_agent/agents/coding/tools.py
- `Worker: research tools` --references--> `search_docs()`  [INFERRED]
  docs/CONFIGURATION.md → src/ai_code_change_agent/agents/coding/tools.py

## Import Cycles
- None detected.

## Communities (408 total, 92 thin omitted)

### Community 0 - "typing"
Cohesion: 0.02
Nodes (75): _exact(), wrapper(), _has_exact_case(), docker_ready(), _LeaseLost, _ShutdownCancelled, add_parsers(), _hard_exit() (+67 more)

### Community 1 - "validation/schemas.py"
Cohesion: 0.02
Nodes (100): 7.4.2 Outcomes and aggregation, 7.4.3 Repair eligibility and routing, 7.4.5 Platform test result capture, 7.4.6 Source coverage, Decision, storable_text(), TaskOptions, ApprovedCommand (+92 more)

### Community 2 - "orchestration/intake.py"
Cohesion: 0.02
Nodes (85): 3.3 Intake job (`code_change.intake`), 3.4 Repository resolution (live, PAT-authorised; no model), 3. Jira intake, Decision, check_repositories(), resolve_declared(), RepositoryAccess, ReportRetryableError (+77 more)

### Community 3 - "workspaces/models.py"
Cohesion: 0.03
Nodes (73): Future worker deployment (proposed, not implemented), ChangeLimits, CleanupResult, TreeEntry, TreeManifest, WorkspaceHandle, WorkspaceSpec, BaselineSource (+65 more)

### Community 4 - "DependencyPolicyError"
Cohesion: 0.03
Nodes (86): decode_inputs(), encode_inputs(), _names(), PythonDependencyToolchain, DirEntry, _agreeing(), _apply_constraints(), CategorizedDependencies (+78 more)

### Community 5 - "CodeChangeService"
Cohesion: 0.03
Nodes (58): ChangeUnitOfWork, CodeChangeService, retry_concurrent(), wrapper(), retry_delay(), RetryingService, actor_allowed(), _approval_payload() (+50 more)

### Community 6 - "CodeChangeAttempt"
Cohesion: 0.03
Nodes (33): 6.2 Steps (`orchestration/steps.py`), monitor(), MultiRepoBrief, load_verified(), sha256_hex(), store_model(), DeliveryManifest, DependencyToolchain (+25 more)

### Community 7 - "DockerWorkspaceRuntime"
Cohesion: 0.03
Nodes (52): Execution adapters (2026-12-09), 7.1 Image, 7.2 Agent sandbox (one per phase), 7.3 Workspace baseline (no git clone), 7.6 Cleanup, 7.8 Execution adapters, 7. Docker execution, current_claim() (+44 more)

### Community 8 - "test_coding_agent.py"
Cohesion: 0.05
Nodes (75): AgentRunError, CodingAgent, AgentPhase, CodingAgentConfig, StoryAttachment, transient_cause(), test_the_deep_agent_plans_and_implements_inside_the_real_sandbox(), png() (+67 more)

### Community 9 - "agent.py"
Cohesion: 0.03
Nodes (61): _part_size(), request_bytes(), request_size(), task_message(), StoryAttachmentNote, count_tokens(), media_block(), summarization_token_counter() (+53 more)

### Community 10 - "composition.py"
Cohesion: 0.03
Nodes (67): 15. Known code findings, 2.1 Webhook Lambda (`ingress`), 2.2 Worker (`worker_app`, `composition.py:517-664`), 2. Composition, main(), build_artifact_service(), build_baseline_provider(), build_change_service() (+59 more)

### Community 11 - "test_run_issue.py"
Cohesion: 0.04
Nodes (75): check_environment(), gh_check(), main(), preflight(), ProviderRepositoryState, RepositoryAccessError, _NoToken, test_run_issue_preflight_prints_the_live_fix_without_registering() (+67 more)

### Community 12 - "ListBaseline"
Cohesion: 0.04
Nodes (87): CommandStatus, WorkspaceStatus, SubprocessRunner, ContainerLimits, baseline(), box(), assert_hardened(), Box (+79 more)

### Community 13 - "httpx"
Cohesion: 0.04
Nodes (62): _Budget, classify(), gate_key(), GitHubRateLimitedError, GitHubRequestBudgetError, GitHubRequestPolicy, http_date_epoch(), _int_header() (+54 more)

### Community 14 - "pytest"
Cohesion: 0.04
Nodes (88): discover_repository_dependencies(), discover_dependencies_from_files(), DirectoryBaseline, base(), test_a_fifo_in_a_tree_never_blocks_a_read_or_a_write(), test_create_never_overwrites_and_modify_needs_an_existing_file(), test_directory_baseline_refuses_symlinks_and_oversize_trees(), test_directory_baseline_streams_files_and_skips_git() (+80 more)

### Community 15 - "change_store.py"
Cohesion: 0.04
Nodes (51): _approval(), _attempt(), _encode_target(), _listing(), _opt_int(), _opt_str(), _opt_uuid(), _plain() (+43 more)

### Community 16 - "FileChange"
Cohesion: 0.05
Nodes (84): Platform test result capture (ADR-024), ChangeOp, FileChange, _names_changed_file(), changeset(), _changed(), _module_path(), touches_test_config() (+76 more)

### Community 17 - "deploy_webhook_lambda_floci.py"
Cohesion: 0.04
Nodes (58): _code(), delete(), deploy(), DeployError, Deployment, _ensure_api(), _ensure_function(), _ensure_role() (+50 more)

### Community 18 - "steps.py"
Cohesion: 0.03
Nodes (57): commit_message(), build_pull_request(), _option_labels(), pull_request_title(), _result(), safe(), safe_path(), tests_not_run_line() (+49 more)

### Community 19 - "test_multirepo.py"
Cohesion: 0.06
Nodes (82): 11.5 Multi-repository parent and child, MultiRepoBlockedError, ChildStatus, ReportState, CommentResult, declare(), AttemptChanges, begin() (+74 more)

### Community 20 - "CheckStatus"
Cohesion: 0.09
Nodes (81): CheckStatus, FakeRunner, _answer(), test_a_base_run_without_a_verdict_is_blocked_never_passed_or_failed(), test_a_base_tree_that_cannot_be_restored_is_blocked(), broken(), test_a_green_script_never_runs_on_the_base(), test_a_reset_that_leaves_the_tree_different_from_the_base_is_blocked_not_run() (+73 more)

### Community 21 - "receive.py"
Cohesion: 0.05
Nodes (64): 3.1 Webhook verification (Lambda), adf_text(), _Comment, comment_content_sha256(), comment_event(), _CommentAuthor, CommentEvent, _CommentEvent (+56 more)

### Community 22 - "Coordinator"
Cohesion: 0.04
Nodes (16): 8.5 Dead jobs: every DEAD path runs the job kind's hook, _blocked_report(), ChildContext, Coordinator, parent_report_id(), UpstreamContract, Child, ContractDoc (+8 more)

### Community 23 - "S3ArtifactStore"
Cohesion: 0.04
Nodes (41): ArtifactIntegrityError, decode_meta(), encode_meta(), _mapped(), S3ArtifactStore, S3StorageError, _error_code(), list_keys() (+33 more)

### Community 24 - "ImplementationPlan"
Cohesion: 0.03
Nodes (42): 4.7 Checkpoints and S3 offload, 6.4 The Deep Agent, 9.1 Options, 9.2 DynamoDBSaver facts (source at tag 1.3.0), 9.3 Verified on Floci (2026-11-27, scratch venv, no project files changed), 9.4 Configuration (approved), 9. LangGraph checkpointer, Revision slots (2026-12-08) (+34 more)

### Community 25 - "Settings"
Cohesion: 0.03
Nodes (24): _configured(), _settings_for_run(), credentials_are_dummy(), open_change_service(), build_attachment_collector(), _create_checkout_storage_parent(), _local_endpoint(), repository_root() (+16 more)

### Community 26 - "attachments.py"
Cohesion: 0.05
Nodes (68): media_tokens(), Budget, Candidate, check_content(), check_metadata(), context_budget_reason(), _dictionary_top_level(), estimated_tokens() (+60 more)

### Community 27 - "test_login_adapter.py"
Cohesion: 0.06
Nodes (71): 17. Slice 4: credentials, screenshots the model can see, browser evidence (implemented), BrowserEvidenceContext, BrowserToolError, _origin(), SessionPort, OfflineProvider, b64(), BrokenArtifacts (+63 more)

### Community 28 - "hashlib"
Cohesion: 0.05
Nodes (25): project_request(), DependencyBundle, LockedPackage, NodeProjectFiles, DockerDependencyPreparer, _freeze(), ResolverEgressPort, _sha256() (+17 more)

### Community 29 - "inventory.py"
Cohesion: 0.05
Nodes (33): canonical_json(), compact_inventory(), ExcludedPath, _Facts, failed_inventory(), InventoryNotice, InventoryReader, _join() (+25 more)

### Community 30 - "MemoryChanges"
Cohesion: 0.07
Nodes (47): JobFailedError, IntakeHandler, _not_started(), MemoryChanges, live_resolver(), RepositoryJira, FakeMappings, test_a_newer_profile_replaces_a_stale_one_only_when_no_attempt_is_active() (+39 more)

### Community 31 - "StepResult"
Cohesion: 0.06
Nodes (33): build_graph(), Nodes, _out(), checked_thread_id(), GateState, StepResult, WorkflowSteps, after() (+25 more)

### Community 32 - "Outcome"
Cohesion: 0.06
Nodes (53): 3.2 Dedupe and enqueue (one transaction), DeliveryIdReused, Outcome, PersistenceError, ProcessingStatus, ReceivedDelivery, _comment_taken(), _CommentTaken (+45 more)

### Community 33 - "DynamoUnitOfWork"
Cohesion: 0.04
Nodes (25): 4.1 Tables, 4.2 Index usage, 4.4 Conditional writes, `row_version` and transactions, 4.5 Idempotency guards, 4.6 Transactional outbox, 4.8 TTL and retention, 4. Persistence, resolve_failure() (+17 more)

### Community 34 - "publisher.py"
Cohesion: 0.06
Nodes (32): 8. GitHub integration, DeliveryError, DeliveryPublisher, DeliveryPublishers, DeliveryReceipt, DeliveryRequest, DeliveryStep, PullRequestState (+24 more)

### Community 35 - "ProcessResult"
Cohesion: 0.06
Nodes (69): _drain(), ProcessResult, answer(), honest_response(), _launcher(), launcher_module(), payload(), stubborn() (+61 more)

### Community 36 - "BaselineError"
Cohesion: 0.06
Nodes (30): BaselineReaders, opaque_reason(), OpaqueEntry, ProviderRepository, RepositoryBaselineReader, VerifiedBaseline, BaselineError, BaselineFile (+22 more)

### Community 37 - "test_outcome_classification.py"
Cohesion: 0.06
Nodes (78): CommandResult, finish(), _artifacts(), chk(), classify_captured(), classify_run(), _input(), baseline() (+70 more)

### Community 38 - "test_lambda_handler.py"
Cohesion: 0.09
Nodes (70): reset(), WebhookHandler, test_a_signed_webhook_is_one_dynamodb_transaction(), http_api_event(), body_bytes(), headers(), payload(), InMemoryWebhookRepository (+62 more)

### Community 39 - "test_dependency_preparer.py"
Cohesion: 0.06
Nodes (56): WheelVerification, PublishedVerifier, StaticEgress, test_every_dependency_container_shares_the_limits_including_the_ca_reader(), test_resolver_and_installer_carry_cpu_nofile_and_fsize_limits(), test_the_dependency_containers_run_by_the_image_id_they_were_keyed_under(), test_the_installer_may_write_files_larger_than_the_wheel_download_cap(), value_after() (+48 more)

### Community 40 - "GitHubTokenAuth"
Cohesion: 0.04
Nodes (38): GitHubTokenAuth, job_grants(), _body(), _error(), _forbidden(), GitHubRepositoryClient, _grant_page(), _require_scope() (+30 more)

### Community 41 - "make_rig"
Cohesion: 0.06
Nodes (55): FakeReporter, FakeSandbox, FakeSandboxes, make_rig(), _container(), durable(), FakePreparer, jira_reports() (+47 more)

### Community 42 - "ConfigurationError"
Cohesion: 0.04
Nodes (53): 12.2 Cross-field rules (`core/config.py:343-453`), 7.8.1 Sandbox acceptance and execution image identity, Branch names, Configuration (environment contract), Local only: not settings, Repository mapping and the GitHub token, Settings you set, Decision (+45 more)

### Community 43 - "test_worker.py"
Cohesion: 0.05
Nodes (42): BeatScriptQueue, _dead(), FlakyQueue, job(), MemoryQueue, _ok(), _retry(), _RetryAfter (+34 more)

### Community 44 - "Decision"
Cohesion: 0.08
Nodes (57): CheckKind, Decision, python_profile(), bound_tests(), check(), Counting, engine_run(), FakeChecks (+49 more)

### Community 45 - "test_linux_sandbox_acceptance_script.py"
Cohesion: 0.06
Nodes (57): _docker(), engine_facts(), fingerprint(), genuineness_reasons(), image_identity(), main(), _options(), Profile (+49 more)

### Community 46 - "DestinationPolicy"
Cohesion: 0.05
Nodes (46): _browser_policy(), canonical_host(), DestinationPolicy, _embedded_ipv4(), endpoint_denials(), is_private(), parse_ip(), parse_legacy_ipv4() (+38 more)

### Community 47 - "test_session.py"
Cohesion: 0.07
Nodes (59): BrowserSessionError, test_a_network_listing_failure_fails_the_session_closed(), test_deeply_nested_runner_output_is_an_invalid_response_not_a_crash(), test_every_docker_network_gateway_and_the_owner_cidrs_reach_the_proxy(), test_more_than_the_inspect_chunk_of_networks_is_covered_and_a_huge_count_fails(), test_session_ids_are_96_bits_and_tmpfs_is_nodev(), test_the_session_passes_only_this_jobs_targets_to_the_proxy_container(), test_a_cleanup_that_raises_is_logged_by_type_and_still_removes_the_network() (+51 more)

### Community 48 - "revision.py"
Cohesion: 0.06
Nodes (15): 6.2.1 Review revision job (`code_change.revise`, ADR-022), JiraComment, CommentReader, PullRequestReader, RevisionStore, can_transition(), newest_delivered(), Revision (+7 more)

### Community 49 - "Table"
Cohesion: 0.07
Nodes (50): JobStatus, Table, _job(), test_changes_approve_is_hash_bound_and_sends_the_resume_job(), test_reports_and_the_dlq_are_observable_from_the_cli(), item(), job_id_of(), make() (+42 more)

### Community 50 - "ReferenceRefusedError"
Cohesion: 0.05
Nodes (40): ReferenceDocument, ReferenceRefusedError, address_is_public(), HttpReferenceFetcher, _resolve(), _Text, fetcher(), html_to_text() (+32 more)

### Community 51 - "source_coverage.py"
Cohesion: 0.05
Nodes (42): _aliases(), _argument(), _checked(), _dotted(), _hides_failure(), _ignored(), _literal(), _may_not_pass() (+34 more)

### Community 52 - "test_baseline_reader.py"
Cohesion: 0.08
Nodes (60): blob_bytes(), commit(), git(), reader_rig(), ReaderRig, add_member(), run(), copy_all() (+52 more)

### Community 53 - "keys.py"
Cohesion: 0.08
Nodes (52): 4.3 Entities and key patterns, encode_uuid(), DynamoJiraReportStore, _Refused, active_attempt_guard(), agent_thread(), approval(), approval_prefix() (+44 more)

### Community 54 - "Job"
Cohesion: 0.05
Nodes (15): 8.1 State machine, Job, JobQueue, _cancelled_by(), _code(), _correlation_ids(), _lost(), Worker (+7 more)

### Community 55 - "MetadataVerifier"
Cohesion: 0.05
Nodes (34): 7.5 Dependency provisioning and egress proxy, attested_files(), _https_fetch(), _is_tls_failure(), MetadataVerifier, trust_context(), Handler, _redirect() (+26 more)

### Community 56 - "CommandPolicy"
Cohesion: 0.05
Nodes (49): Behaviour before this ADR (C2), authorise_command(), CommandPolicy, bad(), CommandRule, _rule(), ToolchainPolicy, Finding (+41 more)

### Community 57 - "AttemptStatus"
Cohesion: 0.08
Nodes (49): AttemptStatus, Rig, FakeNodePreparer, _node_rig(), _plan(), _sandbox_commands(), test_a_check_already_red_before_the_change_ends_blocked_without_a_repair(), test_a_check_green_before_the_change_is_failed_and_repaired() (+41 more)

### Community 58 - "node_project.py"
Cohesion: 0.07
Nodes (52): _bound(), _check_engines(), detect_node_project(), has_check_script(), install_script_names(), _json_object(), _lower(), _names() (+44 more)

### Community 59 - "test_pipeline_floci.py"
Cohesion: 0.06
Nodes (39): docker(), all_s3_objects(), assert_token_never_stored(), change_items(), child_implementation_script(), cli(), deliver_twice(), depth() (+31 more)

### Community 60 - "browser/test_evidence.py"
Cohesion: 0.08
Nodes (53): BrowserEvidenceSink, _check_pixel_stream(), _check_png(), _chunk_length_ok(), EvidenceStoreError, _one_line(), safe_page_url(), safe_title() (+45 more)

### Community 61 - "publish_rig"
Cohesion: 0.08
Nodes (54): BaselineEntry, DeliveryTarget, Fault, publish_rig(), test_an_open_pull_request_at_another_commit_is_never_taken_over(), test_the_default_branch_is_never_written_even_if_it_looks_like_ours(), base_request(), NoNetwork (+46 more)

### Community 62 - "test_operations.py"
Cohesion: 0.06
Nodes (33): _ExecutorCostQuery, FakeChanges, FakeQueue, FakeStores, local(), run(), _Sts, test_a_decision_wakes_the_workflow_through_the_dynamodb_job_queue() (+25 more)

### Community 63 - "test_browser_e2e_local.py"
Cohesion: 0.10
Nodes (44): tools(), evidence_context(), framed(), non_get(), _nothing_left_behind(), rig_with(), run_agent(), session_tools() (+36 more)

### Community 64 - "test_dependency_inventory.py"
Cohesion: 0.08
Nodes (61): _bytes(), _codes(), _config(), _dump(), _excluded(), inventory_dependency_files(), _lock(), _manifest() (+53 more)

### Community 65 - "test_browser_e2e_offline.py"
Cohesion: 0.07
Nodes (38): credentials_file(), anthropic_over_fake_http(), FakeSession, image_sha(), passwords(), scope_of(), status(), store() (+30 more)

### Community 66 - "test_slice5_security_fixes.py"
Cohesion: 0.05
Nodes (46): 14. Slice 2: the browser runtime (implemented and verified on real Docker), driver(), code_of(), decide(), driver_with_context(), entry(), hop(), _LoginPage (+38 more)

### Community 67 - "test_proxy.py"
Cohesion: 0.08
Nodes (43): BrowserProxy, fake_dns(), fetch(), get(), make_proxy(), make(), ok(), started() (+35 more)

### Community 68 - "ArtifactScope"
Cohesion: 0.06
Nodes (22): StoredArtifact, ArtifactScope, ScopedArtifacts, AttachmentBundle, AttachmentCollector, AttachmentInput, AttachmentNote, _list() (+14 more)

### Community 69 - "jira/errors.py"
Cohesion: 0.06
Nodes (24): run(), JiraAuthenticationError, JiraIntegrationError, JiraInvalidIssueReferenceError, JiraIssueNotFoundError, JiraPermissionError, JiraRateLimitError, JiraResponseError (+16 more)

### Community 70 - "workspaces/errors.py"
Cohesion: 0.05
Nodes (36): 7.4.4 Jira wording, 7.4 Validation, 2. Failure: `validation_failed` with `plan_scope: outside the approved plan: <test file>`, _as_list(), _requirements(), CommandBlockedError, ProtectedPathError, UnsafePathError (+28 more)

### Community 71 - "DynamoSqsJobQueue"
Cohesion: 0.08
Nodes (16): encode_timestamp(), _code(), _Duplicate, DynamoSqsJobQueue, _ids(), _job_id(), job_id_of_message(), _owned_by() (+8 more)

### Community 72 - "ResolverEgress"
Cohesion: 0.06
Nodes (29): NodeDependencyToolchain, NodePreparer, NodeLock, ResolverEgress, ResolverRoute, _ok(), prepared(), preparer() (+21 more)

### Community 73 - "json"
Cohesion: 0.06
Nodes (36): 1. What is proven locally, 2. Service-to-component map, 3. What a real deployment still needs (needs approval), 4. Floci gaps to remember, AWS deployment readiness, Cost (summary), docker(), main() (+28 more)

### Community 74 - "test_credentials.py"
Cohesion: 0.12
Nodes (54): load_credentials(), code_of(), doc(), entry(), load_doc(), test_a_directory_instead_of_a_file_is_refused(), test_a_duplicate_host_inside_one_entry_is_refused(), test_a_fifo_is_not_a_regular_file() (+46 more)

### Community 75 - "test_source_coverage.py"
Cohesion: 0.10
Nodes (48): runs_tests(), answer(), on_run(), run(), run_cli(), coverage(), delete(), mod() (+40 more)

### Community 76 - "test_dead_jobs.py"
Cohesion: 0.07
Nodes (32): 5.6 Job kinds, AttemptRecovery, _uuid(), intake_report_id(), attempt_in(), dead(), durable_intake(), FakeChild (+24 more)

### Community 77 - "ChangeConflictError"
Cohesion: 0.06
Nodes (28): 5.1 Unit of work, AttemptListing, ChangeConflictError, ConcurrentModificationError, _attempt_refused(), failure(), DynamoChangeStore, count_calls() (+20 more)

### Community 78 - "CodeChangeRequest"
Cohesion: 0.05
Nodes (13): ChangeStore, CodeChangeRequest, MemoryChangeStore, MemoryChangeUow, _State, assigned(), LosingRaces, lost() (+5 more)

### Community 79 - "session.py"
Cohesion: 0.05
Nodes (19): DockerBrowserProvider, LoginAttempts, BrowserLimits, _docker(), Duplex, _labels(), reap_orphans(), dead() (+11 more)

### Community 80 - "ParentStatus"
Cohesion: 0.11
Nodes (27): ParentStatus, _child_values(), DynamoMultiRepoStore, _in(), _Refused, all_items(), child(), count_calls() (+19 more)

### Community 81 - "main.py"
Cohesion: 0.06
Nodes (30): add_acceptance_parser(), add_github_parser(), build_parser(), main(), add_mappings_parser(), run(), acli(), cli() (+22 more)

### Community 82 - "test_linux_sandbox_workflow.py"
Cohesion: 0.04
Nodes (33): test_compose_pins_the_console_to_loopback(), _steps(), test_checkout_does_not_keep_the_token(), test_every_third_party_action_is_pinned_to_a_full_commit_sha(), test_exactly_one_published_digest_is_required(), test_it_deploys_nothing_approves_nothing_and_writes_to_no_repository(), test_it_runs_the_existing_harness_unchanged_and_requires_linux(), test_the_evidence_is_kept_even_when_a_step_fails() (+25 more)

### Community 83 - "browser/runner.py"
Cohesion: 0.06
Nodes (25): _changes_state(), _cookie_domain_matches(), _error(), _fixed_point(), _handle(), _host_of(), _key_names(), _line() (+17 more)

### Community 84 - "BrowserSession"
Cohesion: 0.12
Nodes (41): BrowserCommandError, BrowserSession, connect_via_proxy(), exec_in(), _hits(), _login(), proxy_log(), test_a_browser_crash_is_reported_and_cleaned_up() (+33 more)

### Community 85 - "execution_adapters.py"
Cohesion: 0.08
Nodes (33): Node.js adapter (2026-12-12), DependencyPreparer, execution_adapters(), execution_families(), accepted_languages(), ExecutionAdapter, node_adapter(), python_adapter() (+25 more)

### Community 86 - "workflow.py"
Cohesion: 0.07
Nodes (19): JiraCommentList, JiraCustomField, JiraIssue, JiraRichText, JiraUser, _Model, JiraIssueReader, add_tests_fields() (+11 more)

### Community 87 - "delivered"
Cohesion: 0.09
Nodes (43): delivered(), paused_at_final(), test_a_blocked_revision_leaves_the_pull_request_untouched_and_spends_no_repair(), test_a_closed_or_merged_pull_request_is_refused(), test_a_comment_whose_author_differs_from_the_signed_event_is_refused(), test_a_crash_after_the_attempt_started_resumes_it_and_never_starts_another(), test_a_dead_job_after_the_attempt_started_ends_and_reports_it(), test_a_deleted_or_invisible_comment_is_refused() (+35 more)

### Community 88 - "test_tool_trace.py"
Cohesion: 0.06
Nodes (27): 6.5 Model providers, 6.7 Tracing, 6. Agent orchestration, Failure policy, Known live-provider limits (not verified live), Multimodal Jira attachments (design), Not in scope, Provider representation (+19 more)

### Community 89 - "test_lambda_package.py"
Cohesion: 0.08
Nodes (36): application_files(), archive_contents(), build_package(), check_no_secret_names(), collect_site_files(), _install_dependencies(), main(), module_closure() (+28 more)

### Community 90 - "test_revision_slots.py"
Cohesion: 0.09
Nodes (40): before_start(), start(), _crash_naming_the_attempt(), _overlapped(), start_attempt(), _set(), test_a_change_before_the_agent_starts_runs_no_model_and_spends_no_slot(), test_a_crash_before_the_record_names_its_attempt_adopts_that_attempt() (+32 more)

### Community 91 - "targets.py"
Cohesion: 0.09
Nodes (46): acceptance_criteria(), story_of(), BrowserTarget, extract_targets(), _label_before(), normalize_url(), NormalizedUrl, Outcome (+38 more)

### Community 92 - "run_issue.py"
Cohesion: 0.08
Nodes (32): serialize(), attachment_preview(), draft_pr_lines(), final_lines(), issue_status(), Plan, recorded_prs(), RecordedPr (+24 more)

### Community 93 - "cli/mappings.py"
Cohesion: 0.09
Nodes (25): repository_mappings(), _default_store(), _run(), run_mappings(), build_repository_mappings(), RepositoryMapping, RetryPolicy, DynamoRepositoryMappingStore (+17 more)

### Community 94 - "test_receive_webhook.py"
Cohesion: 0.09
Nodes (37): RejectionCode, VerificationResult, JiraCloudSignatureVerifier, adf(), sign(), make(), reject_code(), test_content_type_must_be_json() (+29 more)

### Community 95 - "usage.py"
Cohesion: 0.07
Nodes (19): 6.6 Cost ledger and budget, Capture, Persistence and idempotency, BudgetExceededError, BudgetGuard, extract_usage(), _int(), LlmCallRecord (+11 more)

### Community 96 - "ArtifactMeta"
Cohesion: 0.09
Nodes (7): ArtifactMeta, ArtifactStore, _prefix(), S3Backdoor, TestS3StoreContract, ArtifactBackdoor, ArtifactStoreContract

### Community 97 - "dynamo.py"
Cohesion: 0.07
Nodes (27): _empty_bucket(), resources(), _docker(), docker_ready(), pytest_collection_modifyitems(), _count(), handler(), _items() (+19 more)

### Community 98 - "cli.py"
Cohesion: 0.09
Nodes (28): build_event(), check_story(), describe_response(), fetch_issue(), main(), printable(), RefusedError, require_loopback() (+20 more)

### Community 99 - "LocalFilesystemArtifactStore"
Cohesion: 0.08
Nodes (20): ArtifactStorageError, LocalFilesystemArtifactStore, artifacts(), artifacts(), artifacts(), service(), backdoor(), files_of() (+12 more)

### Community 100 - "test_aws_clients.py"
Cohesion: 0.07
Nodes (27): 8.2 Flows, Advanced: the default is fine, Agent loop semantics, AWS services (DynamoDB, SQS, S3), Budgets and limits, Common (all processes), GitHub, Jira REST (+19 more)

### Community 101 - "test_linux_sandbox_acceptance.py"
Cohesion: 0.11
Nodes (36): _docker_run(), inspect(), mounts(), networks(), _node_sandbox(), test_a_browser_failure_leaves_nothing_of_either_runtime_behind(), test_a_python_failure_leaves_no_browser_resources_behind(), test_concurrent_browser_sessions_share_nothing_and_repeats_do_not_accumulate() (+28 more)

### Community 102 - "test_node_image.py"
Cohesion: 0.08
Nodes (34): _dockerfile(), _fresh_manifest_cache(), _inspect(), _manifests(), Probe, _prod(), _s(), _start() (+26 more)

### Community 103 - "test_workspace_limits.py"
Cohesion: 0.07
Nodes (31): _open_fds(), _sandbox(), _swap_on_open(), test_a_crash_mid_write_leaves_no_partial_file(), test_a_directory_replaced_by_a_file_mid_scan_is_skipped(), test_a_directory_swapped_for_a_symlink_mid_scan_is_never_followed(), test_a_phase_that_finishes_cleanly_returns_its_result(), noop() (+23 more)

### Community 104 - "argparse"
Cohesion: 0.09
Nodes (21): main(), DotenvFile, empty_is_unset_keys(), Entry, _env_name(), EnvFileError, forbidden_when_deployed(), _markers() (+13 more)

### Community 105 - "test_architecture.py"
Cohesion: 0.07
Nodes (30): _imports(), test_application_depends_only_inward(), test_domain_has_no_http_or_web_imports(), test_httpx_is_a_runtime_dependency(), test_no_http_route_exposes_jira_rest(), test_no_http_write_calls_in_jira_integration(), test_the_reporter_only_adds_a_comment(), files() (+22 more)

### Community 106 - "test_revision_dynamo.py"
Cohesion: 0.08
Nodes (24): RevisionConflictError, predecessors(), revision_id_for(), DynamoChangeUnitOfWork, DynamoRevisionStore, _SlotRefused, delivered_attempt(), items() (+16 more)

### Community 107 - "ArtifactService"
Cohesion: 0.15
Nodes (33): ArtifactService, artifacts(), att(), collector(), issue(), limits(), manifest(), Reader (+25 more)

### Community 108 - "PlaywrightDriver"
Cohesion: 0.07
Nodes (4): PlaywrightDriver, RunnerError, test_a_header_value_is_reduced_to_a_plain_code(), test_the_proxy_refusal_headers_become_clear_errors()

### Community 109 - "test_review_fixes.py"
Cohesion: 0.09
Nodes (34): _body_length(), parse_request(), big(), Captures, chunk(), crafted_png(), evidence_records(), png_code() (+26 more)

### Community 110 - "repair.py"
Cohesion: 0.09
Nodes (29): _check_detail(), error_head(), _failed_commands(), failing_tests(), failure_fingerprint(), is_actionable(), _names(), no_progress() (+21 more)

### Community 111 - "test_result_capture.py"
Cohesion: 0.10
Nodes (41): extract_frame(), output(), _remove_frames(), _strip_partial_header(), _base(), _focus(), _node(), _raw() (+33 more)

### Community 112 - "test_dependency_selection.py"
Cohesion: 0.11
Nodes (42): discover(), _names(), _refused(), test_a_conflict_between_requirements_and_pyproject_groups_surfaces(), test_a_dependency_bearing_or_unparseable_setup_cfg_alone_blocks(), test_a_dev_only_requirements_file_keeps_the_pyproject_selection(), test_a_hostile_setup_cfg_line_is_parsed_in_linear_time(), test_a_huge_dotted_key_is_refused_quickly() (+34 more)

### Community 113 - "frame_untrusted"
Cohesion: 0.07
Nodes (30): Multi-repository, research and cost guards (2026-11-26), ADR-011: Harness-side reference fetching for the coding agent, Alternatives, Context, Decision, Security implications, Verification (2026-11-26), External integrations (+22 more)

### Community 114 - "test_llm_provider.py"
Cohesion: 0.10
Nodes (34): 7.1 Local (development and test), 7.2 Staging and production, 7. Infrastructure, require_worker_environment(), build_chat_model(), bedrock(), floci_bedrock(), s() (+26 more)

### Community 115 - "test_queue_stubbed.py"
Cohesion: 0.14
Nodes (38): serialize_item(), claimed(), _client(), condition_failed(), FixedClock, job_item(), message(), receive() (+30 more)

### Community 116 - "FakeGitHub"
Cohesion: 0.11
Nodes (3): Request, MultiHub, FakeGitHub

### Community 117 - "test_workflow_browser.py"
Cohesion: 0.11
Nodes (32): browser_for_phase(), _target_hosts(), _events(), test_a_cleanup_failure_after_the_agent_finished_is_still_closed_and_finished(), test_a_finished_run_logs_started_with_sorted_hosts_then_closed(), test_a_session_that_cannot_start_logs_neither_started_nor_closed(), test_an_agent_failure_is_logged_as_not_finished_and_still_propagates(), test_nothing_is_logged_without_a_provider_or_targets() (+24 more)

### Community 118 - "make_client"
Cohesion: 0.10
Nodes (29): make_client(), _get(), test_backoff_is_capped(), test_connection_error_retried_then_unavailable(), test_logs_never_contain_secrets(), test_malformed_json(), test_non_json_content_type_rejected(), test_non_object_json_rejected() (+21 more)

### Community 119 - "test_result_capture_fix_wave2.py"
Cohesion: 0.12
Nodes (36): id_hashes(), _baseline(), _collect(), _extract(), _partial(), test_a_baseline_with_collection_errors_keeps_the_files_that_collected(), test_a_change_that_repairs_a_collection_error_passes(), test_a_changed_plugin_file_or_an_incomplete_plugin_list_forces_the_check() (+28 more)

### Community 120 - "test_login_runner.py"
Cohesion: 0.06
Nodes (24): granted(), post(), PostRoute, test_a_route_decision_that_raises_is_a_refusal_never_a_hang(), test_a_valid_login_reaches_the_driver_with_the_default_timeout(), test_credentials_are_scrubbed_from_every_output_the_page_can_influence(), test_get_and_head_still_work_while_a_grant_is_open(), test_login_arguments_are_validated_and_errors_never_echo_values() (+16 more)

### Community 121 - "TaskOption"
Cohesion: 0.09
Nodes (34): 7.4.7 Tests are opt-in, _attachments_text(), _browser_block(), implementation_system(), implementation_task(), _multi_repo_block(), planning_system(), planning_task() (+26 more)

### Community 122 - "aws_lambda_function.webhook"
Cohesion: 0.09
Nodes (43): aws_apigatewayv2_api.webhook, aws_apigatewayv2_integration.webhook, aws_apigatewayv2_route.jira, aws_apigatewayv2_stage.default, aws_cloudwatch_log_group.function, aws_iam_role_policy.webhook, aws_iam_role_policy.webhook_secret, aws_iam_role.webhook (+35 more)

### Community 123 - "github.py"
Cohesion: 0.09
Nodes (15): _document(), _load_settings(), run_github(), _text(), _verify(), valid_github_token(), GitHubAuthError, rate_limited() (+7 more)

### Community 124 - "test_stored_target.py"
Cohesion: 0.08
Nodes (22): ArtifactIntegrityError, WorkflowError, _transient(), is_transient_model_error(), test_a_permanent_agent_error_is_not_reported_as_temporary(), test_a_permanently_unreadable_failure_detail_falls_back_to_a_minimal_report(), corrupt(), RefusingPublisher (+14 more)

### Community 125 - "test_slice4_config.py"
Cohesion: 0.10
Nodes (29): build_browser_provider(), settings(), test_a_deployment_that_configured_no_browser_image_starts_without_a_browser(), test_an_issue_without_a_website_never_needs_the_browser_image(), test_the_browser_is_on_by_default(), clean_environment(), settings(), test_a_credentials_file_with_wrong_permissions_stops_start_up() (+21 more)

### Community 126 - "uuid"
Cohesion: 0.10
Nodes (24): declarations_for(), safe_detail(), test_the_owner_preflight_record_is_stored_without_any_token(), Hub, test_every_partition_intake_touches_matches_a_leading_key_prefix(), Changes, durable(), Queue (+16 more)

### Community 127 - "test_intake_resolution.py"
Cohesion: 0.11
Nodes (26): repo_state(), ScriptedAccess, mapping_item(), live_coordinator(), test_children_follow_dependencies_then_the_declared_order(), test_every_child_carries_the_target_the_live_check_authorised(), test_more_repositories_than_the_limit_are_refused_without_extra_requests(), test_one_bad_reference_fails_the_whole_story_before_any_child() (+18 more)

### Community 128 - "test_transient_step_errors.py"
Cohesion: 0.09
Nodes (30): agent_error(), anthropic_status(), at_deliver_github_read(), at_implement_model(), at_implement_store(), at_plan_jira(), at_plan_model(), at_prepare() (+22 more)

### Community 129 - "test_collector.py"
Cohesion: 0.11
Nodes (26): model_supports_attachments(), JiraAttachment, artifacts(), _att(), _Broken, _collector(), _issue(), _Reader (+18 more)

### Community 130 - "ManifestError"
Cohesion: 0.10
Nodes (28): _load(), load_node_release_manifest(), load_release_manifest(), ManifestError, _no_duplicates(), gone(), test_the_committed_browser_manifest_is_valid_digest_pinned_and_matches_the_client(), test_the_committed_manifest_is_valid_and_digest_pinned() (+20 more)

### Community 131 - "run_launcher"
Cohesion: 0.14
Nodes (38): LauncherRun, node_hash(), run_launcher(), frame_of(), test_a_collect_only_configuration_executes_nothing(), test_a_fabricated_summary_after_the_session_is_ignored(), test_a_hookwrapper_rewriting_reports_is_a_known_forgery(), test_a_large_output_cannot_push_the_frame_away() (+30 more)

### Community 132 - "FakeDriver"
Cohesion: 0.14
Nodes (27): FakeDriver, one(), req(), run(), go(), test_bad_arguments(), test_bad_ids_are_invalid_request_with_null_id(), test_close_ends_the_loop_and_later_requests_are_not_answered() (+19 more)

### Community 133 - "templates.py"
Cohesion: 0.07
Nodes (27): Tests are opt-in (2026-12-11, replaces the 2026-12-09 task options), When it runs, ProfileReader, builtin_profile_document(), node_profile(), node_profile_document(), profile_version_id_for_language(), standard_profile() (+19 more)

### Community 134 - "costs/report.py"
Cohesion: 0.09
Nodes (20): CostQuery, CostRow, _line(), session_summary(), task_report(), Totals, totals(), CostReporter (+12 more)

### Community 135 - "mapper.py"
Cohesion: 0.10
Nodes (33): JiraProject, _full_jitter(), _custom_field(), _is_option(), map_attachments(), map_issue(), map_project(), map_user() (+25 more)

### Community 136 - "test_publisher_revision.py"
Cohesion: 0.10
Nodes (28): DeliveryOutcome, client(), handle(), PublishRig, test_a_branch_of_any_format_is_delivered_retried_and_revised(), commits(), settings(), test_an_invalid_identity_email_is_refused_without_echoing_it() (+20 more)

### Community 137 - "test_portable_paths.py"
Cohesion: 0.11
Nodes (31): find_repository_root(), ensure_private_root(), _refuse(), storage_root_diagnostic(), checkout(), make_checkout(), notes(), settings() (+23 more)

### Community 138 - "DurableJiraReporter"
Cohesion: 0.07
Nodes (4): 5.7 Dead hooks and maintenance, DurableJiraReporter, JiraReportStore, _Missing

### Community 139 - "test_pytest_env.py"
Cohesion: 0.13
Nodes (32): 7.4.1 Pytest plugins, pytest_env(), _repository_mentions(), install(), addopts(), async_project(), container_env(), dist() (+24 more)

### Community 140 - "pipeline.py"
Cohesion: 0.10
Nodes (19): AcceptanceCommandError, AcceptanceError, CommandResult, checkbox_state(), document_hashes(), _block(), _cases(), CommandRunner (+11 more)

### Community 141 - "aws_local_test.py"
Cohesion: 0.10
Nodes (20): check(), check_instance(), check_resources(), check_sandbox(), check_webhook_to_worker(), post(), check_worker(), Instance (+12 more)

### Community 142 - "test_s2125_acceptance_smoke.py"
Cohesion: 0.07
Nodes (18): 6.3 Approvals, _actor(), _approver(), ApproverIdentityError, caller_arn(), CallerIdentityError, e2e_ready(), skip_reason() (+10 more)

### Community 143 - "fs.py"
Cohesion: 0.09
Nodes (19): 7.7 Workspace limits, meta.json and the reaper, InvalidChangeError, UnsupportedEntryError, _chmod_dir_nofollow(), delete_file(), _disk_bytes(), exists_regular(), free_bytes() (+11 more)

### Community 144 - "browser_tools.py"
Cohesion: 0.10
Nodes (32): Optional: investigate a website the issue names, 15. Slice 3: agent tools, Story targets and worker wiring (implemented), 20. Combined Python + browser boundary review (policy changes), 7. Agent tools (smallest surface), Browser destinations (S2138, in progress), Browser tools in the agent (S2138 slice 3, security close-out), allowed_origins(), build_browser_tools() (+24 more)

### Community 145 - "PriceTable"
Cohesion: 0.09
Nodes (15): bedrock_base_model(), CallCost, _from_doc(), ModelPricing, PriceTable, Rates, _rates(), TokenUsage (+7 more)

### Community 146 - "test_reference_search.py"
Cohesion: 0.11
Nodes (23): SearchHit, SearchResult, AnthropicDocumentSearch, FakeMessages, FakeSearcher, provider(), result_block(), test_a_billed_search_error_is_recorded_and_refused_to_the_agent() (+15 more)

### Community 147 - "test_costs.py"
Cohesion: 0.11
Nodes (22): AcceptingStore, anthropic_message(), _error_response(), handler(), MemoryQuery, MemoryStore, result(), _scenario() (+14 more)

### Community 148 - "test_makefile.py"
Cohesion: 0.13
Nodes (30): _cli(), _parsed(), _phony(), _recipe(), _repo_make(), _targets(), test_acceptance_cleans_up_on_any_exit(), test_approval_key_prints_a_new_key_and_writes_nothing() (+22 more)

### Community 150 - "test_artifact_service.py"
Cohesion: 0.09
Nodes (20): ArtifactError, ArtifactNotFoundError, ArtifactRedactionError, ArtifactTooLargeError, redact_text(), prepare_for_storage(), _Doc, test_a_fine_grained_pat_is_redacted_from_artifact_text() (+12 more)

### Community 151 - "test_branch_format.py"
Cohesion: 0.11
Nodes (25): branch_name(), checked_branch_format(), _fill(), is_delivery_branch(), _valid_ref(), valid_default_branch(), name(), settings() (+17 more)

### Community 152 - "browser_proxy.py"
Cohesion: 0.09
Nodes (15): _close(), close_response_head(), default_gateways(), _Flow, forward_head(), is_upgrade(), log(), main() (+7 more)

### Community 153 - "test_change_store_dynamo.py"
Cohesion: 0.13
Nodes (26): attempt_at_plan_approval(), calls(), collection(), seed_request(), service(), StepClock, test_a_base_commit_change_is_refused(), test_a_lost_race_on_the_attempt_is_a_concurrent_modification() (+18 more)

### Community 154 - "json_response"
Cohesion: 0.15
Nodes (30): comment_payload(), comments_page(), json_response(), user(), _reader(), test_bad_comment_page_shape(), test_comment_total_cap_marks_truncation(), handler() (+22 more)

### Community 155 - "usage_store.py"
Cohesion: 0.10
Nodes (18): encode_decimal(), _AttemptInfo, _bool(), _cost_text(), _Joins, _opt_str(), _order(), _record() (+10 more)

### Community 156 - "score.py"
Cohesion: 0.13
Nodes (26): _junit(), _terraform(), GateSpec, blocked(), Case, _file_of(), _junit_gate(), parse_junit() (+18 more)

### Community 157 - "test_reference_hosts.py"
Cohesion: 0.12
Nodes (30): _hosts(), load_reference_sources(), ReferenceSources, hop(), _public(), site(), handler(), test_a_chain_of_listed_hosts_is_followed() (+22 more)

### Community 158 - "test_resolver_tls.py"
Cohesion: 0.13
Nodes (26): classify_resolver_failure(), corporate_ca_certificates(), ca_file(), _env(), FakeDocker, _mounts(), _pem_certificate(), _preparer() (+18 more)

### Community 159 - "test_delivery_and_report_retry.py"
Cohesion: 0.12
Nodes (15): recovery_for(), RetryQueue, worker_for(), automatic_rig(), failing_validation(), FailingReporter, status(), test_a_dead_hook_whose_failure_report_cannot_be_saved_is_listed_again() (+7 more)

### Community 160 - "result_frames.py"
Cohesion: 0.10
Nodes (22): raw_frame(), test_a_failing_pytest_subtest_fails_its_test(), test_a_failing_unittest_subtest_fails_its_test(), test_a_node_id_over_500_characters_is_hashed(), test_a_path_mode_that_is_not_a_boolean_is_refused(), test_a_test_that_closes_the_frame_descriptor_leaves_no_frame_and_keeps_its_exit(), test_every_collected_file_has_collected_and_passed_counts(), test_more_than_1000_focus_tests_are_listed_as_hashes() (+14 more)

### Community 161 - "test_closeout_regressions.py"
Cohesion: 0.07
Nodes (24): test_a_failed_refresh_never_shrinks_the_known_host_addresses(), test_a_https_story_does_not_accept_a_downgrade_to_http(), test_a_longer_word_in_a_path_is_not_a_state_change(), test_a_partial_name_cannot_hide_the_real_control_the_runner_matches_exactly(), test_a_run_together_action_value_is_refused(), test_a_secret_cannot_leave_through_a_path_a_click_name_or_a_select(), test_a_secret_typed_after_an_earlier_fill_is_still_caught(), test_a_select_that_would_submit_a_sensitive_choice_is_refused() (+16 more)

### Community 162 - "LimitBreach"
Cohesion: 0.09
Nodes (6): LimitBreach, WorkspaceMonitor, test_a_failing_kill_still_stops_the_phase(), broken(), test_an_unexpected_error_in_a_scan_fails_closed(), test_the_monitor_uses_an_injected_clock_and_measurement()

### Community 163 - "test_usage_dynamo.py"
Cohesion: 0.11
Nodes (18): AttemptPointers, _AlreadyRecorded, DynamoUsageStore, test_the_pointer_cache_is_bounded(), all_items(), call(), count_calls(), ledger() (+10 more)

### Community 164 - "test_delivery_evidence.py"
Cohesion: 0.15
Nodes (26): captured(), honest(), automatic(), awaiting_final(), kinds(), _legacy(), on_test(), _other_attempt() (+18 more)

### Community 165 - "test_blocked_validation.py"
Cohesion: 0.13
Nodes (21): assert_blocked_without_delivery(), bad(), FailingAfterImplementation, implement(), kinds(), on_test(), run(), rig_with() (+13 more)

### Community 166 - "safety.py"
Cohesion: 0.15
Nodes (23): GitInfo, _git(), inspect_safety(), _load(), _place(), _primary(), read_git(), Safety (+15 more)

### Community 167 - "test_aws_terraform.py"
Cohesion: 0.09
Nodes (20): approval_delete_statements(), delete_item_permitted(), allowed(), run_prepare(), setting_names(), statements(), test_artifacts_are_write_once(), test_delete_item_matches_the_application_access_policy() (+12 more)

### Community 168 - "test_checkpointer_dynamo.py"
Cohesion: 0.11
Nodes (11): _blob_graph(), BlobState, _config(), env(), Env, _payload(), test_checkpoints_expire_after_the_configured_retention(), test_floci_enforces_the_dynamodb_item_size_limit() (+3 more)

### Community 169 - "test_execution_release_candidate.py"
Cohesion: 0.13
Nodes (23): _browser_runtime(), build_candidate(), CandidateError, _inspect(), main(), _run_chrome(), browser_docker(), docker() (+15 more)

### Community 170 - "test_browser_release.py"
Cohesion: 0.17
Nodes (23): load_browser_release_manifest(), _fresh_cache(), _image_of(), _manifest(), Probe, _settings(), _start(), test_a_local_image_that_is_not_the_approved_artifact_is_refused() (+15 more)

### Community 171 - "FakeContext"
Cohesion: 0.07
Nodes (7): FakeBrowser, FakeContext, FakeGuard, _Loc, __aenter__(), _targets(), test_a_second_submit_url_with_another_or_state_changing_query_is_refused()

### Community 172 - "test_graphify_hook.py"
Cohesion: 0.20
Nodes (22): repo(), Repo, runs(), test_added_renamed_and_deleted_files_are_reflected(), test_check_fails_when_graphify_fails(), test_check_passes_when_fresh_and_fails_when_stale(), test_commit_all_flag_includes_the_refreshed_graph(), test_commit_without_source_changes_does_not_rebuild() (+14 more)

### Community 173 - "test_checkpointer.py"
Cohesion: 0.09
Nodes (15): checkpoint_serde(), checkpoint_ttl_seconds(), dynamodb_checkpointer(), use_checkpoint_serde(), _build(), _plan(), RecordingSaver, test_a_checkpoint_with_an_implementation_plan_round_trips_without_a_warning() (+7 more)

### Community 174 - "CommentJira"
Cohesion: 0.15
Nodes (24): marker(), report_text(), CommentJira, Rig, test_a_200_posts_once_with_the_marker_and_settles_posted(), test_a_429_waits_retry_after_then_posts_after_checking_for_the_marker(), test_a_comment_by_someone_else_carrying_the_marker_does_not_suppress_the_report(), test_a_failed_lookup_never_posts_blindly() (+16 more)

### Community 175 - ".run_once"
Cohesion: 0.08
Nodes (19): HangingBeatQueue, test_a_dead_hook_gets_the_code_and_a_failing_one_is_listed_again(), refused(), test_a_failing_on_dead_hook_never_escapes(), refused(), test_a_handler_that_finishes_after_a_heartbeat_timeout_is_not_completed(), test_a_hung_heartbeat_does_not_delay_a_job_that_finishes_in_time(), quick() (+11 more)

### Community 176 - "world.py"
Cohesion: 0.11
Nodes (16): Resources, KillOnFirstCall, main(), rig(), build_world(), dump(), implementation_script(), install() (+8 more)

### Community 177 - "test_agent_tools.py"
Cohesion: 0.13
Nodes (28): FakePort, make(), test_a_click_that_leaves_the_story_site_blocks_reading_until_reopened(), test_a_failed_login_is_reported_and_attempts_are_limited(), test_a_http_to_https_redirect_stays_on_the_story_site(), test_a_page_the_proxy_refused_is_reported_with_its_reason_not_hidden(), test_a_redirect_off_the_story_site_is_caught_by_open_itself(), test_an_invalid_or_failed_capture_is_a_fixed_code_not_an_image() (+20 more)

### Community 178 - "test_env_scripts.py"
Cohesion: 0.23
Nodes (25): assert_no_values(), files(), run(), test_a_file_that_is_not_utf8_is_reported_by_path_only(), test_an_advanced_setting_is_known_and_survives_a_sync(), test_an_empty_required_key_counts_as_missing(), test_an_unclosed_quote_never_turns_value_lines_into_key_names(), test_apply_backs_up_and_rewrites_with_the_example_comments() (+17 more)

### Community 179 - "graphify-validation.yml"
Cohesion: 0.08
Nodes (30): concurrency, cancel-in-progress, group, if, runs-on, steps, timeout-minutes, jobs (+22 more)

### Community 180 - "test_model_fallback.py"
Cohesion: 0.14
Nodes (18): tool(), build_fallback_model(), answer(), down(), note(), plan_answer(), provider(), respond() (+10 more)

### Community 181 - "aws/outputs.tf"
Cohesion: 0.11
Nodes (30): aws_cloudwatch_log_group.worker, aws_cloudwatch_metric_alarm.jobs_dlq, aws_dynamodb_table.this, aws_iam_role_policy.worker, aws_s3_bucket_lifecycle_configuration.this, aws_s3_bucket_public_access_block.this, aws_s3_bucket_server_side_encryption_configuration.this, aws_s3_bucket.this (+22 more)

### Community 182 - "test_local_status.py"
Cohesion: 0.16
Nodes (20): main(), _client(), _default_queue_name(), _missing(), _outbox_client(), _queue_stub(), _queue_with(), _Stub (+12 more)

### Community 183 - "live_repos.py"
Cohesion: 0.09
Nodes (12): annotations(), mappings_of(), selected(), _never(), Resolver, test_a_blocked_multi_repository_intake_is_reported_once(), get_issue(), test_a_rate_limited_reference_stores_nothing_and_retries_the_intake_job() (+4 more)

### Community 184 - "test_errors.py"
Cohesion: 0.16
Nodes (22): assert_clean(), _Broken, cancelled(), failed(), sleeps(), Sleeps, stubbed(), test_cancellation_for_other_reasons_names_the_reason_only() (+14 more)

### Community 185 - "test_execution_image.py"
Cohesion: 0.14
Nodes (21): _dockerfile(), FakeDocker, LabelledDocker, launcher_protocol(), _run(), test_an_image_built_before_the_result_protocol_is_outdated_and_rebuilt(), test_an_image_with_the_current_protocol_is_present_and_not_rebuilt(), test_build_context_is_only_dockerfile_and_requirements() (+13 more)

### Community 186 - "lambda_handler.py"
Cohesion: 0.12
Nodes (15): 1.1 Package tree, 1.2 Entry points, 1. Repository and module architecture, error_body(), result_body(), _event_parts(), _headers(), lambda_handler() (+7 more)

### Community 187 - "ArtifactKind"
Cohesion: 0.12
Nodes (16): ArtifactKind, FailingOn, artifact_service(), complete_with_report(), entry(), fail_with_artifact(), make_real(), run_dependent_with() (+8 more)

### Community 188 - "frame"
Cohesion: 0.19
Nodes (24): verify_run(), focus(), frame(), _baseline(), _extract(), test_1001_created_tests_and_a_600_character_id_pass(), test_a_baseline_frame_keeps_per_file_counts_ids_and_deselection(), test_a_config_change_that_deselects_more_is_blocked() (+16 more)

### Community 189 - "test_delivery_eligibility.py"
Cohesion: 0.21
Nodes (24): _evidence(), passed(), baseline(), refusals(), _runner(), test_a_blocked_source_coverage_check_is_refused_whatever_the_decision(), test_a_legacy_report_is_refused_first_as_missing_evidence(), test_a_legacy_report_without_evidence_is_never_deliverable() (+16 more)

### Community 190 - "environment"
Cohesion: 0.07
Nodes (29): name, FLOCI_DEFAULT_REGION, FLOCI_SERVICES_DOCKER_NETWORK, FLOCI_SERVICES_UI_BIND_ADDRESS, FLOCI_SERVICES_UI_IMAGE, FLOCI_STORAGE_MODE, FLOCI_STORAGE_PERSISTENT_PATH, FLOCI_STORAGE_SERVICES_DYNAMODB_ITEM_LAYOUT (+21 more)

### Community 191 - "test_agent_integration.py"
Cohesion: 0.11
Nodes (15): story(), test_a_multi_repository_run_is_told_what_the_other_repositories_are_for(), test_a_single_repository_run_is_told_what_its_repository_is_for(), test_nothing_is_added_without_a_mapping(), build(), captured(), _Session, settings() (+7 more)

### Community 192 - "test_resolver_tls_docker.py"
Cohesion: 0.13
Nodes (15): EgressViaTestNetwork, Index, Pki, _preparer(), RecordingRunner, _request(), _requirements(), _run() (+7 more)

### Community 193 - "test_repair_cycles.py"
Cohesion: 0.19
Nodes (20): assert_not_delivered(), automatic(), bad(), kinds(), run(), test_a_change_that_passes_first_time_spends_no_repair_cycle(), test_a_failed_run_still_records_its_usage(), implement() (+12 more)

### Community 194 - "acca_pytest_launcher.py"
Cohesion: 0.11
Nodes (11): encode_frame(), _fail(), id_hash(), id_key(), ids_digest(), _inside(), main(), node_hash() (+3 more)

### Community 195 - "browser-image-release.yml"
Cohesion: 0.07
Nodes (28): concurrency, cancel-in-progress, group, defaults, run, BUILDX_NO_DEFAULT_ATTESTATIONS, REFERENCE, jobs (+20 more)

### Community 196 - "execution-image-release.yml"
Cohesion: 0.07
Nodes (28): concurrency, cancel-in-progress, group, defaults, run, BUILDX_NO_DEFAULT_ATTESTATIONS, REFERENCE, jobs (+20 more)

### Community 197 - "node-image-release.yml"
Cohesion: 0.07
Nodes (28): concurrency, cancel-in-progress, group, defaults, run, BUILDX_NO_DEFAULT_ATTESTATIONS, REFERENCE, jobs (+20 more)

### Community 198 - "GateStatus"
Cohesion: 0.18
Nodes (21): decide(), GateStatus, _filled(), _gate(), _replace(), test_a_blocked_mandatory_gate_is_blocked(), test_a_complete_local_pass_is_approved(), test_a_duplicate_gate_is_incomplete() (+13 more)

### Community 199 - "credentials.py"
Cohesion: 0.13
Nodes (14): Credential, CredentialError, CredentialStore, _host(), _parse(), _ports(), _text(), test_an_empty_store_resolves_nothing() (+6 more)

### Community 200 - "HostAddresses"
Cohesion: 0.11
Nodes (11): host_name_addresses(), HostAddresses, HostLookupError, failing(), test_a_failing_lookup_keeps_the_proxy_refusing(), test_a_host_name_that_does_not_exist_is_skipped(), test_an_unanswered_host_name_lookup_is_a_failure_not_an_empty_answer(), test_main_reports_ready_only_after_the_host_lookup_completed() (+3 more)

### Community 201 - "support/crash_worker.py"
Cohesion: 0.15
Nodes (16): entries(), recover(), root(), run_worker(), test_a_crash_after_publication_is_reused_after_verification(), test_a_crash_before_publication_leaves_nothing_usable(), test_a_crashed_partial_bundle_never_verifies_as_a_cache_entry(), test_two_worker_processes_prepare_the_same_set_concurrently() (+8 more)

### Community 202 - "CliStores"
Cohesion: 0.15
Nodes (11): 2.3 Configuration loading, _changes(), _costs(), _jobs(), _line_buffered_output(), _reports(), run(), _worker() (+3 more)

### Community 203 - "ResumeHandler"
Cohesion: 0.12
Nodes (12): 6.1 LangGraph workflow graph, ResumeHandler, CheckpointExpiredError, handler(), FakeGraph, paused_rig(), resume_job(), test_a_successful_resume_posts_no_failure_report() (+4 more)

### Community 204 - "test_workspace_reaper.py"
Cohesion: 0.29
Nodes (21): home(), Ownership, runtime(), test_a_directory_vanishing_mid_scan_never_stops_the_pass(), test_a_failed_claimed_deletion_is_quarantined_with_its_attempt_and_releasable(), test_a_new_run_of_the_attempt_kills_and_confirms_before_deleting(), test_a_running_container_without_meta_is_kept(), test_a_suffixed_quarantine_entry_checks_containers_by_its_workspace_id() (+13 more)

### Community 205 - "logged_in_driver"
Cohesion: 0.09
Nodes (11): _finish(), Browser, Cdp, Context, Log, logged_in_driver(), _new_page(), _noop() (+3 more)

### Community 206 - "test_webhook_items.py"
Cohesion: 0.12
Nodes (14): new_job(), NewJob, accepted(), FixedClock, issue_taken(), _no_sleep(), stubbed(), test_a_missing_guard_after_a_cancellation_is_a_persistence_error() (+6 more)

### Community 207 - "acceptance/report.py"
Cohesion: 0.15
Nodes (15): GateResult, h2_status(), owner_authorization(), AcceptanceReport, _actual(), build_report(), _focus(), _gate() (+7 more)

### Community 208 - "test_browser_login_redirect_docker.py"
Cohesion: 0.14
Nodes (13): _requirements(), bodies(), login(), _requirements(), test_a_307_or_308_answer_to_the_login_post_never_repeats_the_password(), test_a_get_redirect_chain_to_a_state_changing_path_never_reaches_it(), test_a_redirect_of_the_login_post_to_a_state_changing_path_is_not_followed(), test_a_second_submit_button_with_a_state_changing_query_makes_it_no_login_form() (+5 more)

### Community 209 - "DockerSandbox"
Cohesion: 0.12
Nodes (3): DockerSandbox, _run_capped(), test_only_workspace_paths_are_accepted()

### Community 210 - "test_teardown_shield.py"
Cohesion: 0.15
Nodes (12): drain_teardowns(), tear_down(), _teardown_done(), Runtime, Sandboxes, test_a_second_cancellation_cannot_interrupt_the_teardown(), test_a_teardown_cut_off_by_cancellation_can_be_awaited_before_the_loop_closes(), test_both_steps_run_in_order() (+4 more)

### Community 211 - "_env.sh"
Cohesion: 0.15
Nodes (20): ensure_queue(), queue_attribute(), 10-sqs.sh script, 20-s3.sh script, create_table(), ensure_table(), gsi_layout(), 60-dynamodb.sh script (+12 more)

### Community 212 - "test_story_and_reporting.py"
Cohesion: 0.16
Nodes (15): CommentStatus, ReportOutcome, reporter(), test_a_permanent_comment_failure_is_reported_as_permanent(), test_a_retryable_comment_failure_is_reported_as_failed_not_raised(), test_comment_post_failures_are_classified(), test_comment_post_returns_the_created_comment_id(), test_comment_post_timeout_is_retryable_and_never_retried_inside() (+7 more)

### Community 213 - "test_node_checks_docker.py"
Cohesion: 0.18
Nodes (15): _check(), baseline(), _docker(), docker_ready(), _pkg(), test_a_failing_lint_is_blamed_on_the_change_only_when_the_base_passes(), test_a_js_file_with_jsx_defers_to_the_repository_script(), test_a_jsx_change_is_judged_by_the_repository_lint_script_in_the_sandbox() (+7 more)

### Community 214 - "MemoryReportStore"
Cohesion: 0.10
Nodes (6): _final(), ReportClaim, ReportRecord, _report_row(), when(), MemoryReportStore

### Community 215 - "aws_instance.worker"
Cohesion: 0.15
Nodes (23): aws_iam_instance_profile.worker, aws_iam_role_policy_attachment.worker_ssm, aws_iam_role.worker, aws_instance.worker, aws_s3_object.source, aws_security_group.worker, aws_vpc_security_group_egress_rule.worker, data.aws_iam_policy_document.assume_ec2 (+15 more)

### Community 216 - "WorkspaceQuota"
Cohesion: 0.12
Nodes (13): WorkspaceDiskSpaceLowError, WorkspaceFileCountError, WorkspaceLimitError, evaluate(), measure(), WorkspaceQuota, TreeUsage, test_bytes_are_blocks_on_disk_and_below_at_above_the_limit() (+5 more)

### Community 217 - "JiraOutcomeReporter"
Cohesion: 0.12
Nodes (7): _adf(), _adf_text(), _classify(), JiraOutcomeReporter, _retry_after(), jira_reporter(), test_adf_always_has_a_block_node_even_for_blank_text()

### Community 218 - "aws/variables.tf"
Cohesion: 0.16
Nodes (20): data.aws_vpc.worker, Terraform module: infra/terraform/aws, local.worker_environment, module.webhook, provider.aws, var.app_env, var.aws_region, var.browser_enabled (+12 more)

### Community 219 - "test_issue_targets.py"
Cohesion: 0.13
Nodes (11): StoryBrowserTarget, BrowserProvider, with_browser_targets(), story(), test_a_documentation_link_in_the_environment_field_is_not_a_target(), test_a_url_in_the_environment_field_is_a_target(), test_an_ordinary_international_name_is_still_accepted(), test_every_issue_type_keeps_its_environment_field() (+3 more)

### Community 220 - "reaper.py"
Cohesion: 0.15
Nodes (12): Clock, decide(), Evidence, LeaseState, OwnerState, quarantine_removable(), ReapDecision, ev() (+4 more)

### Community 221 - "support/revisions.py"
Cohesion: 0.14
Nodes (3): FakePullRequests, MemoryRevisionStore, RecordingReporter

### Community 222 - "doctor.py"
Cohesion: 0.18
Nodes (11): arch_label(), ca_status(), check_docker(), check_uv(), classify_error(), default_run(), find_python(), find_tool() (+3 more)

### Community 223 - "test_pipeline.py"
Cohesion: 0.27
Nodes (14): test_a_marked_checkbox_is_still_not_granted_by_the_pipeline(), test_a_passing_report_does_not_authorize_anthropic_github_aws_or_h2(), FakeRunner, git_info(), settings(), test_a_changed_owner_document_blocks_the_run(), test_a_failing_suite_stays_blocked_and_owner_stays_unauthorized(), test_a_green_local_run_approves_only_the_technical_gate() (+6 more)

### Community 224 - "test_node_image_release_workflow.py"
Cohesion: 0.14
Nodes (16): _steps(), test_checkout_does_not_keep_the_token(), test_every_third_party_action_is_pinned_to_a_full_commit_sha(), test_exactly_one_published_digest_is_required(), test_it_deploys_nothing_approves_nothing_and_writes_to_no_repository(), test_it_runs_the_existing_harness_unchanged_and_requires_linux(), test_only_the_node_image_is_built_tagged_or_pushed(), test_the_evidence_is_kept_even_when_a_step_fails() (+8 more)

### Community 225 - "test_execution_references.py"
Cohesion: 0.20
Nodes (18): check(), run(), test_a_deleted_module_still_loaded_by_name_is_blocked(), test_a_hidden_assertion_or_an_aliased_block_is_not_evidence(), test_a_launch_inside_a_test_that_cannot_pass_is_not_evidence(), test_a_literal_dynamic_reference_links_the_module(), test_a_load_whose_failure_is_expected_or_swallowed_is_not_evidence(), test_a_test_helper_that_runs_the_command_counts() (+10 more)

### Community 226 - "DynamoDB data model, job model and checkpointer"
Cohesion: 0.10
Nodes (21): 10.1 DynamoDB (`docs/services/dynamodb.md` at 2.5.0), 10.2 SQS and S3 (used by the job model and artifact store), 10.3 Bedrock Runtime (`docs/services/bedrock-runtime.md` at 2.5.0), 10.4 Gaps to design and test around, 10. Floci 2.5.0 verification, 11. LLM modes, 12. Where data lives, 13. Cost (+13 more)

### Community 227 - "Local end-to-end run: one real Jira issue, one command"
Cohesion: 0.10
Nodes (21): Approval signing key, Approvals, reports and failed jobs, Command reference, Dry run, then the real run, Duplicates, `.env` settings for a real run, Issue Summary, Jira issues, runs and results (+13 more)

### Community 228 - "to_rich_text"
Cohesion: 0.26
Nodes (18): to_rich_text(), adf(), _doc(), _p(), _t(), test_depth_limit_does_not_recurse_forever(), test_injection_text_is_plain_data(), test_inline_nodes() (+10 more)

### Community 229 - "test_bedrock_proxy.py"
Cohesion: 0.17
Nodes (10): _docker(), _image(), MemoryStore, Proxy, proxy(), read_file(), settings(), test_a_stream_is_translated_into_bedrock_events() (+2 more)

### Community 230 - "test_jira_attachments.py"
Cohesion: 0.17
Nodes (11): _att(), _raw(), _reader(), test_attachment_metadata_is_kept_and_urls_are_dropped(), test_download_errors_map_to_jira_errors(), test_download_refuses_a_non_numeric_id_before_any_request(), test_download_timeouts_are_retried_then_raised_as_retryable(), test_download_uses_the_id_path_redirect_false_and_auth() (+3 more)

### Community 231 - "run"
Cohesion: 0.17
Nodes (18): make_open(), run(), test_a_failed_navigation_leaves_the_page_untrusted(), test_a_page_that_moved_by_itself_is_noticed_before_the_next_command(), test_a_secret_is_never_typed_into_a_page(), test_a_secret_split_over_several_fills_is_caught(), test_click_fill_select_scroll_pass_their_arguments_and_the_action_timeout(), test_login_uses_only_a_listed_reference_and_never_shows_a_value() (+10 more)

### Community 232 - "Architecture decisions (owner-approved 2026-11-25)"
Cohesion: 0.09
Nodes (20): Amendments (2026-11-25, owner-approved), Architecture decisions (owner-approved 2026-11-25), Execution sandbox acceptance (2026-12-09), Local AWS emulator (2026-11-27), Persistence on DynamoDB, SQS and S3 (2026-11-27), Platform test result capture (2026-12-05), Review feedback (2026-12-04), SDK finding recorded during implementation (+12 more)

### Community 233 - "AI Code Change Agent: Low-Level Design"
Cohesion: 0.10
Nodes (20): 10. Artifact storage, 11.1 Request lifecycle, 11.2 Job lifecycle (`JobStatus`), 11.3 Attempt lifecycle (`AttemptStatus`), 11.4 Durable Jira report lifecycle (`ReportState`), 11. State machines, 12.1 Fields, 12. Configuration reference (+12 more)

### Community 234 - "StoreOwnershipReader"
Cohesion: 0.14
Nodes (7): JobLease, JobLeaseReader, StoreOwnershipReader, Attempts, Leases, test_the_store_reader_compares_lease_expiry_itself(), reader()

### Community 235 - "check_execution_image.py"
Cohesion: 0.21
Nodes (9): build_argv(), ca_file(), _dotenv_value(), expected_protocol(), image_protocol(), inspect_image(), main(), resolve_image() (+1 more)

### Community 236 - "test_report_attachment_section.py"
Cohesion: 0.23
Nodes (10): attachment_report_section(), _shown_type(), _Attachments, _report(), _rig(), test_an_unreadable_manifest_does_not_block_the_report(), test_an_untrusted_mime_type_is_shown_only_as_a_plain_type(), test_the_attachment_section_starts_on_its_own_line() (+2 more)

### Community 237 - "test_workspace_reaper_dynamo.py"
Cohesion: 0.27
Nodes (8): ServiceAttemptStatus, now(), test_a_completed_job_removes_and_an_unreadable_state_skips(), test_a_lease_held_by_another_worker_is_kept(), test_an_active_lease_keeps_and_an_expired_one_removes(), test_an_expired_lease_within_the_grace_is_kept(), World, world()

### Community 238 - "test_webhook_ingress_policy.py"
Cohesion: 0.18
Nodes (12): _actions(), _policy(), _statement(), test_dynamodb_grants_exactly_the_intake_actions_on_the_table_only(), test_dynamodb_is_limited_to_the_intake_partitions(), test_logs_are_limited_to_the_function_log_group(), test_no_other_service_is_granted(), test_policy_has_only_the_dynamodb_and_logs_statements() (+4 more)

### Community 239 - "test_node_dependency_toolchain.py"
Cohesion: 0.23
Nodes (11): FakePreparer, project(), tarball(), test_a_bundle_without_a_preparer_is_unavailable_and_nothing_is_a_no_op(), test_an_unsupported_project_is_refused_with_a_fixed_code(), test_every_ecosystem_takes_the_same_discovery_and_bundle_path(), test_no_lockfile_is_refused(), test_nothing_discovered_means_nothing_to_bundle() (+3 more)

### Community 240 - "parse_task_options"
Cohesion: 0.25
Nodes (11): parse_task_options(), TaskOptionError, checkboxes(), issue_with(), test_a_value_that_is_not_an_option_list_is_refused(), test_an_unknown_label_is_a_typed_refusal(), test_free_text_in_the_description_is_never_an_option(), test_missing_null_or_empty_is_no_option_so_no_tests() (+3 more)

### Community 241 - "Page"
Cohesion: 0.26
Nodes (14): collect_pages(), Page, _fetcher(), fetch(), test_collects_all_pages(), test_empty_first_page(), fetch(), test_exact_boundary_is_not_truncated() (+6 more)

### Community 242 - "test_doctor.py"
Cohesion: 0.22
Nodes (12): fake_run(), test_ca_status_reports_names_and_never_contents(), test_classify_error(), test_docker_states(), test_main_explain_and_script_runs_with_plain_python(), test_make_doctor_target_exists_and_python_version_pinned(), test_python_found_via_uv_then_path_and_wrong_version_rejected(), test_run_doctor_exit_codes_and_arch() (+4 more)

### Community 243 - "with"
Cohesion: 0.15
Nodes (17): GITHUB_TOKEN, IMAGE_PIN_SOURCE, steps, env, id, if, name, run (+9 more)

### Community 244 - "with"
Cohesion: 0.15
Nodes (17): GITHUB_TOKEN, IMAGE_PIN_SOURCE, steps, env, id, if, name, run (+9 more)

### Community 245 - "with"
Cohesion: 0.15
Nodes (17): GITHUB_TOKEN, IMAGE_PIN_SOURCE, steps, env, id, if, name, run (+9 more)

### Community 246 - "floci"
Cohesion: 0.12
Nodes (16): name, name, FLOCI_SERVICES_DOCKER_NETWORK, FLOCI_SERVICES_UI_ENABLED, container_name, environment, networks, ports (+8 more)

### Community 247 - "_ProcessDuplex"
Cohesion: 0.14
Nodes (4): _ProcessDuplex, SubprocessSpawner, test_subprocess_spawner_exchanges_lines_with_a_real_process(), test_no_docker_client_environment_holds_the_token()

### Community 248 - "test_settings_docs.py"
Cohesion: 0.22
Nodes (13): configuration_rows(), documented_names(), env_name(), example_blocks(), secret_names(), setting_names(), test_env_example_assigns_a_short_list_of_settings_once_each(), test_env_example_offers_the_optional_settings_commented_out() (+5 more)

### Community 249 - "ADR-010: Dynamic dependency provisioning by trusted infrastructure"
Cohesion: 0.12
Nodes (16): ADR-010: Dynamic dependency provisioning by trusted infrastructure, Alternatives, Amendment: manifest discovery (2026-12-04), Context, Decision, Hardening and verified behaviour (2026-11-26), Implemented form, Interim change already made (within current C2) (+8 more)

### Community 250 - "Operations runbook: local commands and troubleshooting"
Cohesion: 0.12
Nodes (16): 1. Daily commands, 3. How to read a failed issue, 4. Issue attachments: skipped files and attachment failures, 5. Why the draft PR line can be empty in `run-issue`, 6. Workspace limits and the workspace reaper, 7. Agent loop: repair cycles, budgets and retries, 8. Review revisions (`/revise`, ADR-022), Commit identity (+8 more)

### Community 251 - "linux-sandbox-acceptance.yml"
Cohesion: 0.12
Nodes (15): runs-on, timeout-minutes, concurrency, cancel-in-progress, group, defaults, run, jobs (+7 more)

### Community 253 - "DeliveryOutcomeUnknownError"
Cohesion: 0.15
Nodes (8): 6.1 Approval gates, 6.2 Refusal, retry and failure paths, 6. End-to-end workflow, 5.4 Retries and failure, Failure, retry and idempotency, DeliveryOutcomeUnknownError, FailureReportError, test_an_unreadable_failure_text_is_not_swallowed()

### Community 254 - "Getting started: setup and run"
Cohesion: 0.13
Nodes (15): 10. Local POC demo on Floci, 1. Prerequisites, 2. Install and configure, 3. Local AWS (Floci), images and the webhook Lambda, 4. Jira webhook, 5. Choose repositories (no registration), 6. Run the worker, 7. Create an issue (+7 more)

### Community 255 - "S2138: dynamic browser access (architecture)"
Cohesion: 0.13
Nodes (15): 10. Downloads and uploads, 11. Events, 12. Limitations (stated up front), 13. Official documentation checked (and what it changed), 16. Security close-out (read-only browsing and denied host addresses), 18. AWS deployment notes (browser), 1. Goal and non-goals, 2. Three execution responsibilities (+7 more)

### Community 256 - "steps"
Cohesion: 0.13
Nodes (15): steps, IMAGE_PIN_SOURCE, REQUIRE_DOCKER, env, if, name, run, uses (+7 more)

### Community 257 - "esm/package.json"
Cohesion: 0.15
Nodes (11): yocto-queue, ms, q, dependencies, ms@2.1.3, yocto-queue@1.1.1, ms, name (+3 more)

### Community 258 - "ReportState"
Cohesion: 0.24
Nodes (9): ReportState, rig(), test_a_permanent_failure_is_recorded_once(), test_a_report_is_stored_before_the_post_and_settles_out_of_the_retry_index(), test_a_stale_claim_is_recovered_once_and_concurrent_claims_get_one_winner(), test_cancel_settles_only_a_pending_report(), test_requeue_refuses_a_cancelled_report(), test_requeue_sends_only_a_permanent_failure_back_to_the_retry_index() (+1 more)

### Community 259 - "Ctx"
Cohesion: 0.16
Nodes (4): FakeComments, Ctx, _failing_release(), _refused_start()

### Community 260 - "test_boundaries.py"
Cohesion: 0.22
Nodes (9): imports(), test_the_agent_package_sees_the_browser_only_through_the_port_and_the_url_rules(), test_the_browser_package_is_confined_to_the_worker_and_the_container(), test_the_code_sandbox_and_the_dependency_proxy_do_not_know_about_the_browser(), test_the_proxy_script_starts_with_only_the_two_mounted_files(), test_the_pure_modules_use_only_the_standard_library(), test_the_runner_starts_with_only_the_two_mounted_files(), test_the_webhook_path_and_the_agent_package_do_not_import_browser_code() (+1 more)

### Community 261 - "._generate"
Cohesion: 0.15
Nodes (3): _bedrock_error(), _generate(), _generate()

### Community 262 - "Multi-repository issues"
Cohesion: 0.14
Nodes (14): Choosing repositories: Summary keywords, Cross-repository contracts, Declaration format, Description annotations (optional), Failure codes, Failures, retries and idempotency, Jira reporting (parent issue), Lifecycle (+6 more)

### Community 263 - "good_capture"
Cohesion: 0.20
Nodes (10): good_capture(), test_a_screenshot_that_could_not_be_saved_says_so_and_never_claims_evidence(), test_distinct_screenshots_are_capped_per_phase(), test_screenshot_returns_a_real_image_block_and_a_short_text_never_base64_text(), test_a_different_screenshot_is_logged_with_the_next_image_number(), capture(), test_a_screenshot_logs_which_image_went_to_the_model_and_where_it_was_kept(), test_an_identical_screenshot_is_not_logged_as_sent_twice() (+2 more)

### Community 264 - "test_table_schema.py"
Cohesion: 0.21
Nodes (8): _index_keys(), projections(), schema(), test_both_tables_are_on_demand_standard_class(), test_indexes_are_sparse(), test_no_index_projects_all_attributes(), test_terraform_and_bootstrap_enable_the_same_ttl_attributes(), test_terraform_decodes_the_same_schema_files()

### Community 265 - "Code graph (Graphify)"
Cohesion: 0.15
Nodes (12): Changing the Graphify version, CI validation (opt-in), Code graph (Graphify), Commands, Limits, Merge conflicts, Normal use, Required check (administrators) (+4 more)

### Community 266 - "local/main.tf"
Cohesion: 0.27
Nodes (9): aws_dynamodb_table.local, aws_s3_bucket.artifacts, aws_sqs_queue.jobs, aws_sqs_queue.jobs_dlq, Terraform module: infra/terraform/local, local.dynamodb_tables, local.prefix, provider.aws (+1 more)

### Community 267 - "ts/package.json"
Cohesion: 0.20
Nodes (11): @types/node, typescript, devDependencies, @types/node@22.9.0, typescript@5.6.3, name, private, scripts (+3 more)

### Community 268 - "egress_proxy.py"
Cohesion: 0.30
Nodes (6): decide(), global_addresses(), handle(), log(), main(), pipe()

### Community 269 - "PythonContainerToolchain"
Cohesion: 0.21
Nodes (4): container_env(), launcher_argv(), PythonContainerToolchain, runs_pytest()

### Community 270 - "adf.py"
Cohesion: 0.41
Nodes (7): _attr(), _blocks(), _children(), _inline(), _list(), _render(), _State

### Community 271 - "BasicAuthenticator"
Cohesion: 0.24
Nodes (4): BasicAuthenticator, test_basic_header(), test_headers_returns_a_copy(), test_repr_and_str_never_expose_credentials()

### Community 272 - "tests/conftest.py"
Cohesion: 0.24
Nodes (6): _isolated_cwd(), _no_real_github_or_jira(), guarded(), guarded_async(), _refuse_vendors(), settings()

### Community 274 - "AI Code Change Agent: High-Level Design"
Cohesion: 0.18
Nodes (11): 10. Known limitations, 11. Deferred decisions (not implemented), 12. Last verified, 1. Purpose, 2. Scope, 3. System overview, 4. System context, 5. Container and runtime architecture (+3 more)

### Community 275 - "Docker debugging"
Cohesion: 0.18
Nodes (10): AWS CLI against Floci (read-only checks), Compose: status and logs, ctop (live resource use), dive (image layers), Docker debugging, Floci web console, lazydocker (terminal UI), Sandboxes and other worker containers: safe filters (+2 more)

### Community 276 - "AI Code Change Agent"
Cohesion: 0.18
Nodes (11): AI Code Change Agent, Documentation, End-to-end flow, Features, Not built yet, Opt-in and opt-out, Pending testing, Quick start (+3 more)

### Community 278 - "redact_sensitive"
Cohesion: 0.24
Nodes (6): redact_sensitive(), _scrub(), test_a_token_in_any_logged_value_is_masked(), test_every_sensitive_key_family_is_redacted(), test_github_token_and_authorization_log_fields_are_redacted(), test_redacts_sensitive_keys()

### Community 279 - "acceptance/test_runner.py"
Cohesion: 0.22
Nodes (4): test_a_timeout_is_exit_124(), test_apply_push_and_vendor_hosts_are_refused(), test_child_processes_see_no_vendor_credentials(), test_terraform_gate_initialises_each_root_without_a_backend_before_validate()

### Community 280 - "Node.js execution (JavaScript and TypeScript, npm only)"
Cohesion: 0.20
Nodes (10): Acceptance, Command selection (deterministic, nothing invented), Deferred and known limits, Dependencies: `npm ci --ignore-scripts`, never in the sandbox, Image (Node 24), Node.js execution (JavaScript and TypeScript, npm only), Scope, Security (+2 more)

### Community 281 - "GitHub setup (personal access token)"
Cohesion: 0.20
Nodes (10): Classic tokens, Create the token, Diagnosing GitHub permission errors, GitHub setup (personal access token), Give it to the worker, How the platform uses the token, Limitations, Live authorisation (how a repository becomes allowed) (+2 more)

### Community 282 - "secret_variants"
Cohesion: 0.20
Nodes (7): secret_variants(), published_hashes(), encoded_forms(), test_a_long_encoded_form_cut_at_the_limit_leaves_no_prefix(), test_console_text_is_kept_long_enough_to_scrub_a_long_encoded_form(), test_the_variants_cover_raw_percent_form_json_and_html_forms(), test_published_hashes_ignores_malformed_entries()

### Community 283 - "images"
Cohesion: 0.20
Nodes (9): defaultDockerImage, images, architecture, creationDate, description, dockerImage, guestRuntime, imageId (+1 more)

### Community 285 - "cjs/package.json"
Cohesion: 0.22
Nodes (9): dependencies, ms@2.1.3, ms, main, name, private, scripts, lint (+1 more)

### Community 288 - "Any"
Cohesion: 0.20
Nodes (3): test_commands_are_serialised_so_a_click_cannot_race_a_fill(), call(), test_invalid_arguments_never_reach_the_browser()

### Community 289 - "test_opaque_entries.py"
Cohesion: 0.36
Nodes (5): _plan(), _run(), test_a_plan_test_path_under_an_opaque_entry_fails_before_any_agent_work(), test_a_plan_touching_an_opaque_path_fails_before_any_agent_work(), test_a_repository_with_opaque_entries_is_worked_on_and_reaches_final_approval()

### Community 290 - "Architecture"
Cohesion: 0.22
Nodes (9): Architecture, Attempt states, Components, Components, Flow, Issue attachments, Multi-repository issues and research, State and persistence (+1 more)

### Community 291 - "Automated Jira-to-draft-PR pipeline"
Cohesion: 0.22
Nodes (9): Automated Jira-to-draft-PR pipeline, Automatic policy gates, Configuration (production-like), Flow, Jira reporting, LLM cost, Onboarding a repository (no registration, no redeploy), Several repositories in one issue (+1 more)

### Community 292 - "LLM API usage and cost tracking"
Cohesion: 0.22
Nodes (9): Bedrock (staging and production), Bedrock through Floci (local only): provider `bedrock-floci`, Limitations, LLM API usage and cost tracking, Pricing, Provider and model, Reports, Runaway-cost guards (any model) (+1 more)

### Community 293 - "Jira webhook setup"
Cohesion: 0.22
Nodes (9): Jira webhook setup, Local POC demo on Floci, Reporting (optional), Repository declaration in the Summary, Request contract, Responses and duplicate behaviour, Review revisions (`/revise`), Task option: Add tests (optional) (+1 more)

### Community 294 - "scripts/package.json"
Cohesion: 0.28
Nodes (8): bufferutil, esbuild, dependencies, bufferutil@4.0.8, esbuild@0.24.0, name, private, version

### Community 298 - "compilerOptions"
Cohesion: 0.22
Nodes (8): compilerOptions, module, noEmit, skipLibCheck, strict, target, types, include

### Community 299 - "test_workflow_attachments.py"
Cohesion: 0.31
Nodes (3): _record(), test_both_phases_receive_the_validated_attachments_downloaded_once(), test_without_a_collector_the_story_is_text_only_as_before()

### Community 300 - "_snap"
Cohesion: 0.28
Nodes (7): _snap(), test_monitor_prints_changes_and_stops_at_a_terminal_state(), no_sleep(), test_monitor_stops_at_the_timeout_and_on_a_refused_intake(), blocked(), planning(), monitor()

### Community 301 - "Deploy ACCA"
Cohesion: 0.25
Nodes (8): 1. Test the whole stack locally on Floci, 2. What you need for AWS, 3. Apply, 4. Set the secrets, 5. Check, 6. Update and destroy, A real run on the local instance (optional; calls Jira, GitHub and a paid model), Deploy ACCA

### Community 302 - "Dynamic dependency provisioning"
Cohesion: 0.25
Nodes (8): Container lifecycle, Dynamic dependency provisioning, Failure codes, Flow, Opaque manifests, Packages that cannot be obtained, Supply chain, Workspace cleanup is a different mechanism

### Community 303 - "test_review_fixes2.py"
Cohesion: 0.32
Nodes (3): test_ordinary_paths_are_not_state_changing(), test_state_changing_paths_are_recognised_after_percent_decoding(), test_the_small_png_chunks_have_fixed_sizes_so_nothing_hides_in_them()

### Community 306 - "How the project works (end to end)"
Cohesion: 0.29
Nodes (7): Components, How the project works (end to end), Local run from a fresh clone, Multi-repository issue, Safety in one place, Single-repository issue, Where to go next

### Community 309 - "AGENTS.md"
Cohesion: 0.33
Nodes (5): Architecture (fixed), Browser targets, Code graph, Engineering, Security invariants

### Community 310 - "floci"
Cohesion: 0.33
Nodes (5): FLOCI_SERVICES_EC2_IMAGE_CATALOG_PATH, environment, volumes, services, floci

### Community 312 - "test_check_image_present_reads_the_result_protocol_label"
Cohesion: 0.40
Nodes (3): test_check_image_present_never_pulls(), fake_run(), test_check_image_present_reads_the_result_protocol_label()

### Community 313 - "ADR-012: LLM usage and cost ledger"
Cohesion: 0.40
Nodes (4): ADR-012: LLM usage and cost ledger, Consequences, Context, Decision

### Community 314 - "ADR-014: Floci as the local AWS emulator"
Cohesion: 0.40
Nodes (5): ADR-014: Floci as the local AWS emulator, Consequences, Context, Decision, Rejected alternatives

### Community 315 - "ADR-015: DynamoDB, SQS and S3 as the application's persistence"
Cohesion: 0.40
Nodes (5): ADR-015: DynamoDB, SQS and S3 as the application's persistence, Bedrock through Floci: canary (2026-11-27, owner-approved), Consequences, Context, Rejected alternatives

### Community 316 - "ADR-016: Native Lambda webhook ingress behind an API Gateway HTTP API"
Cohesion: 0.40
Nodes (5): ADR-016: Native Lambda webhook ingress behind an API Gateway HTTP API, Consequences, Context, Decision, Rejected alternatives

### Community 317 - "ADR-017: Jira Story attachments as multimodal agent input"
Cohesion: 0.40
Nodes (5): ADR-017: Jira Story attachments as multimodal agent input, Alternatives rejected, Consequences, Context, Decision

### Community 318 - "ADR-021: Owner-scoped credentials and Jira-field-authoritative repository selection"
Cohesion: 0.40
Nodes (5): ADR-021: Owner-scoped credentials and Jira-field-authoritative repository selection, Consequences, Context, Decision, GitHub App (future, out of scope)

### Community 319 - "ADR-023: The Jira Summary's keywords select repositories through a mapping table"
Cohesion: 0.40
Nodes (5): ADR-023: The Jira Summary's keywords select repositories through a mapping table, Consequences, Context, Decision, Relation to ADR-020

### Community 320 - "ADR-024: Platform-owned test result capture"
Cohesion: 0.40
Nodes (4): ADR-024: Platform-owned test result capture, Consequences, Context, Threat model and what stays open

### Community 321 - "JobClaim"
Cohesion: 0.50
Nodes (3): claimed(), JobClaim, one()

### Community 323 - "retry_delay_seconds"
Cohesion: 0.40
Nodes (3): backoff_seconds(), retry_delay_seconds(), test_backoff_is_exponential_and_capped()

### Community 329 - "reference_sources.yaml"
Cohesion: 0.50
Nodes (3): allowed_hosts, secondary_hosts, version

### Community 330 - "Architecture documentation"
Cohesion: 0.50
Nodes (4): Architecture documentation, Diagrams, Last verified, Regenerating the diagrams

### Community 331 - "ADR-013-multi-repository-fan-out.md"
Cohesion: 0.50
Nodes (3): ADR-013: Multi-repository Stories by parent/child fan-out, Decision, Rejected alternatives

### Community 332 - "ADR-018: Host-bound browser credentials, a single login POST, screenshots the model can see, browser evidence"
Cohesion: 0.50
Nodes (4): ADR-018: Host-bound browser credentials, a single login POST, screenshots the model can see, browser evidence, Consequences, Context, Decision

### Community 333 - "ADR-019: Live PAT repository resolution"
Cohesion: 0.50
Nodes (4): ADR-019: Live PAT repository resolution, Consequences, Context, Decision

### Community 334 - "ADR-020: Repository registry removed"
Cohesion: 0.50
Nodes (3): ADR-020: Repository registry removed, Consequences, Context

### Community 335 - "ADR-022: Same-PR review revisions triggered by a Jira comment"
Cohesion: 0.50
Nodes (4): ADR-022: Same-PR review revisions triggered by a Jira comment, Consequences, Context, Decision

### Community 336 - "_in_monitor_thread"
Cohesion: 0.67
Nodes (3): _in_monitor_thread(), body(), settle()

## Knowledge Gaps
- **8 isolated node(s):** `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_DEFAULT_REGION`, `AWS_REGION`, `AWS_CONFIG_FILE` (+3 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 4247 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **92 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Settings` connect `Settings` to `typing`, `orchestration/intake.py`, `test_coding_agent.py`, `test_publisher_revision.py`, `composition.py`, `test_run_issue.py`, `pipeline.py`, `test_portable_paths.py`, `test_s2125_acceptance_smoke.py`, `pytest`, `tests/conftest.py`, `deploy_webhook_lambda_floci.py`, `build_reference_tools`, `receive.py`, `test_branch_format.py`, `S3ArtifactStore`, `GitHub setup (personal access token)`, `attachments.py`, `usage_store.py`, `test_reference_hosts.py`, `test_resolver_tls.py`, `test_closeout_regressions.py`, `safety.py`, `test_lambda_handler.py`, `test_checkpointer_dynamo.py`, `GitHubTokenAuth`, `ConfigurationError`, `test_browser_release.py`, `test_aws_terraform.py`, `test_checkpointer.py`, `DestinationPolicy`, `Decision`, `world.py`, `test_model_fallback.py`, `test_errors.py`, `lambda_handler.py`, `test_pipeline_floci.py`, `test_operations.py`, `test_agent_integration.py`, `test_browser_e2e_offline.py`, `GateStatus`, `CliStores`, `test_webhook_items.py`, `main.py`, `execution_adapters.py`, `run_issue.py`, `cli/mappings.py`, `test_pipeline.py`, `dynamo.py`, `cli.py`, `test_aws_clients.py`, `test_bedrock_proxy.py`, `test_node_image.py`, `argparse`, `test_webhook_ingress_policy.py`, `test_llm_provider.py`, `test_settings_docs.py`, `github.py`, `test_slice4_config.py`?**
  _High betweenness centrality (0.022) - this node is a cross-community bridge._
- **Are the 196 inferred relationships involving `Settings` (e.g. with `2.3 Configuration loading` and `Configuration (environment contract)`) actually correct?**
  _`Settings` has 196 INFERRED edges - model-reasoned connections that need verification._
- **What connects `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_DEFAULT_REGION` to the rest of the system?**
  _8 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `typing` be split into smaller, more focused modules?**
  _Cohesion score 0.019445827111332338 - nodes in this community are weakly interconnected._
- **Why does `DependencyPolicyError` connect `DependencyPolicyError` to `typing`, `test_resolver_tls_docker.py`, `test_revision_slots.py`, `CodeChangeAttempt`, `test_dependency_preparer.py`, `ResolverEgress`, `make_rig`, `composition.py`, `pytest`, `test_node_dependency_toolchain.py`, `test_dependency_selection.py`, `steps.py`, `MetadataVerifier`, `AttemptStatus`, `node_project.py`, `hashlib`, `inventory.py`, `test_resolver_tls.py`?**
  _High betweenness centrality (0.021) - this node is a cross-community bridge._
- **Are the 16 inferred relationships involving `Table` (e.g. with `DynamoChangeUnitOfWork` and `DynamoJiraReportStore`) actually correct?**
  _`Table` has 16 INFERRED edges - model-reasoned connections that need verification._
- **Should `validation/schemas.py` be split into smaller, more focused modules?**
  _Cohesion score 0.02006618909974446 - nodes in this community are weakly interconnected._