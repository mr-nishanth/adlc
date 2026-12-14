# Graph Report - ai-code-change-agent

## Corpus Check
- 724 files · ~682,993 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 23 file(s) not represented in the graph (top: (none) 12, .tftpl 3, .example 2)

## Summary
- 15224 nodes · 51495 edges · 401 communities (320 shown, 81 thin omitted)
- Extraction: 84% EXTRACTED · 16% INFERRED · 0% AMBIGUOUS · INFERRED: 8375 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- DependencyPolicyError
- validation/test_runner.py
- CheckKind
- CodeChangeService
- CodeChangeAttempt
- test_run_issue.py
- test_multirepo.py
- pathlib
- composition.py
- steps.py
- test_coding_agent.py
- CheckStatus
- test_workspace_limits.py
- Outcome
- FileChange
- Coordinator
- StepResult
- test_transient_step_errors.py
- JobFailedError
- run
- DestinationPolicy
- ProcessResult
- typing
- make_rig
- orchestration/intake.py
- test_preflight.py
- BaselineError
- Rejection
- uuid
- ChangeOp
- dynamodb/__init__.py
- test_session.py
- keys.py
- test_dependency_preparer.py
- agent.py
- ReferenceRefusedError
- workflow.py
- re
- test_linux_sandbox_acceptance_script.py
- main.py
- MemoryChanges
- test_lambda_handler.py
- test_login_adapter.py
- collections_abc
- metadata_verifier.py
- subprocess
- ListBaseline
- Table
- sandbox.py
- targets.py
- publisher.py
- ArtifactKind
- ArtifactScope
- inventory.py
- AttemptStatus
- test_browser_e2e_local.py
- AwsClients
- source_coverage.py
- test_credentials.py
- Settings
- dataclasses
- test_browser_e2e_offline.py
- test_operations.py
- node_project.py
- test_baseline_reader.py
- test_slice5_security_fixes.py
- PlaywrightDriver
- httpx
- DynamoSqsJobQueue
- StoryContext
- browser/test_evidence.py
- runtime.py
- test_source_coverage.py
- revision.py
- os
- DockerWorkspaceRuntime
- BrowserSession
- usage_store.py
- dynamo.py
- ARCHITECTURE-DECISIONS.md
- test_revision_slots.py
- test_job_queue_dynamo.py
- operations.py
- test_pytest_env.py
- json
- DynamoMultiRepoStore
- test_review_fixes.py
- transactions.py
- PriceTable
- test_node_image.py
- test_dependency_inventory.py
- Worker
- collector.py
- attachments.py
- usage.py
- .build
- test_execution_adapters.py
- test_story_and_reporting.py
- delivered
- change_store.py
- table.py
- test_llm_provider.py
- destinations.py
- JiraIssue
- test_result_capture.py
- test_linux_sandbox_acceptance.py
- publish_rig
- node_checks.py
- make_client
- DockerDependencyPreparer
- test_jira_webhook_simulator.py
- test_publisher_revision.py
- ValidationReport
- receive.py
- GitHubTokenAuth
- ArtifactService
- costs/report.py
- test_branch_format.py
- test_dependency_selection.py
- credentials.py
- env_contract.py
- mapper.py
- test_slice4_config.py
- test_queue_stubbed.py
- CodeChangeRequest
- test_reference_hosts.py
- test_workflow_browser.py
- test_pipeline_floci.py
- aws_lambda_function.webhook
- Job
- stores.py
- test_reference_search.py
- revision_store.py
- test_dependency_bundle_docker.py
- test_intake_resolution.py
- run_launcher
- issues.py
- ManifestError
- FakeDriver
- test_result_capture_fix_wave2.py
- build_browser_tools
- pytest
- fs.py
- redaction.py
- test_checkpointer_dynamo.py
- test_collector.py
- browser_proxy.py
- DurableJiraReporter
- TaskOptions
- repositories.py
- queue.py
- NodeDependencyPreparer
- test_login_runner.py
- test_workspace_reaper.py
- test_makefile.py
- lambda_handler.py
- jira/errors.py
- test_node_dependency_bundle_docker.py
- WorkspaceHandle
- test_lambda_package.py
- workspaces/models.py
- FakeGitHub
- json_response
- unit/test_composition.py
- ReportState
- test_portable_paths.py
- test_resolver_tls.py
- safety.py
- smoke
- verify_run
- test_blocked_validation.py
- pipeline.py
- templates.py
- test_image_identity.py
- test_delivery_evidence.py
- Ctx
- test_aws_terraform.py
- test_browser_release.py
- ResolverEgress
- test_graphify_hook.py
- result_frames.py
- test_settings.py
- test_artifact_service.py
- test_jira_attachments.py
- test_paths_fs_policy.py
- test_revision_webhook.py
- FakeContext
- acca_pytest_launcher.py
- test_env_scripts.py
- graphify-validation.yml
- aws/outputs.tf
- Result
- test_local_status.py
- world.py
- test_release_enforcement.py
- test_errors.py
- test_execution_image.py
- test_delivery_without_tests.py
- test_revision_dynamo.py
- test_agent_integration.py
- .run_once
- test_live_repository_check.py
- to_rich_text
- test_delivery_eligibility.py
- test_model_fallback.py
- environment
- browser-image-release.yml
- execution-image-release.yml
- node-image-release.yml
- browser/runner.py
- GateStatus
- payload.py
- Duplex
- test_jira_architecture.py
- AI Code Change Agent: Low-Level Design
- test_report_attachment_section.py
- test_resolver_tls_docker.py
- test_repair_cycles.py
- Architecture decisions (owner-approved 2026-11-25)
- test_a_multi_repository_story_in_manual_mode_completes_its_parent_once
- test_workspace_limits_docker.py
- test_receive_webhook.py
- test_webhook_signature.py
- test_browser_login_redirect_docker.py
- DynamoDB data model, job model and checkpointer
- test_teardown_shield.py
- test_pipeline.py
- _env.sh
- test_node_checks_docker.py
- MemoryReportStore
- MemoryQueue
- aws_instance.worker
- test_table_schema.py
- aws/variables.tf
- test_checkpointer.py
- doctor.py
- test_architecture.py
- test_execution_references.py
- Local end-to-end run: one real Jira issue, one command
- test_score.py
- RepositoryInventory
- test_webhook_ingress_policy.py
- test_doctor.py
- acceptance/report.py
- test_node_dependency_toolchain.py
- test_node_image_docker.py
- test_composition_floci.py
- check_execution_image.py
- score.py
- acceptance/runner.py
- CommentJira
- test_private_policy.py
- ADR-010: Dynamic dependency provisioning by trusted infrastructure
- with
- with
- with
- floci
- pricing.py
- logged_in_driver
- HangingBeatQueue
- test_settings_docs.py
- Operations runbook: local commands and troubleshooting
- linux-sandbox-acceptance.yml
- execution/browser/__init__.py
- reap_orphans
- test_a_dead_hook_gets_the_code_and_a_failing_one_is_listed_again
- test_command_policy.py
- steps
- test_worker_crash_dynamo.py
- esm/package.json
- test_boundaries.py
- test_plan_test_paths.py
- ._generate
- Getting started: setup and run
- Multi-repository issues
- worker.py
- capacity.py
- test_attachments_s3.py
- Advanced: the default is fine
- Code graph (Graphify)
- test_node_command_policy.py
- local/main.tf
- ts/package.json
- egress_proxy.py
- Request
- tests/conftest.py
- test_sandbox_docker.py
- TraceRecorder
- AI Code Change Agent: High-Level Design
- Docker debugging
- AI Code Change Agent
- transient.py
- Browser
- Node.js execution (JavaScript and TypeScript, npm only)
- GitHub setup (personal access token)
- images
- DeliveryPublishers
- cjs/package.json
- Architecture
- Automated Jira-to-draft-PR pipeline
- Jira webhook setup
- scripts/package.json
- compilerOptions
- Deploy ACCA
- LLM API usage and cost tracking
- How the project works (end to end)
- BrowserPort
- build_attachment_collector
- NodeContainerToolchain
- _Port
- Dynamic dependency provisioning
- sitecustomize.py
- BrowserProvider
- secret_variants
- Handler
- AGENTS.md
- AWS deployment readiness
- floci
- test_check_image_present_reads_the_result_protocol_label
- ADR-012: LLM usage and cost ledger
- ADR-014: Floci as the local AWS emulator
- ADR-015: DynamoDB, SQS and S3 as the application's persistence
- ADR-017: Jira Story attachments as multimodal agent input
- test_a_failed_refresh_never_shrinks_the_known_host_addresses
- reference_sources.yaml
- Architecture documentation
- ADR-018: Host-bound browser credentials, a single login POST, screenshots the model can see, browser evidence
- ADR-024: Platform-owned test result capture
- _in_monitor_thread
- ADR-013: Multi-repository Stories by parent/child fan-out
- provider_override.tf
- aws/.terraform.lock.hcl
- acca-prepare.sh
- webhook-ingress/.terraform.lock.hcl
- local/.terraform.lock.hcl
- load-secret.sh
- install-uv-macos.sh
- seccomp_profile.NOTICE.md
- sample_service/README.md
- test_review_revisions_have_one_bounded_setting
- ai-code-change-agent

## God Nodes (most connected - your core abstractions)
1. `Settings` - 260 edges
2. `Table` - 257 edges
3. `FileChange` - 204 edges
4. `DependencyPolicyError` - 195 edges
5. `ArtifactScope` - 183 edges
6. `CheckStatus` - 166 edges
7. `CodeChangeAttempt` - 153 edges
8. `CodeChangeSteps` - 150 edges
9. `make_rig()` - 143 edges
10. `ChangeOp` - 136 edges

## Surprising Connections (you probably didn't know these)
- `Decision` --references--> `CodingAgent`  [INFERRED]
  docs/decisions/ADR-012-llm-usage-and-cost-ledger.md → src/ai_code_change_agent/agents/coding/agent.py
- `Optional: investigate a website the issue names` --references--> `browser_login()`  [INFERRED]
  docs/PROJECT-FLOW.md → src/ai_code_change_agent/agents/coding/browser_tools.py
- `Amendments (2026-11-25, owner-approved)` --references--> `search_docs()`  [INFERRED]
  docs/ARCHITECTURE-DECISIONS.md → src/ai_code_change_agent/agents/coding/tools.py
- `8. Security architecture` --references--> `search_docs()`  [INFERRED]
  docs/architecture/HLD.md → src/ai_code_change_agent/agents/coding/tools.py
- `12.1 Fields` --references--> `search_docs()`  [INFERRED]
  docs/architecture/LLD.md → src/ai_code_change_agent/agents/coding/tools.py

## Import Cycles
- None detected.

## Communities (401 total, 81 thin omitted)

### Community 0 - "DependencyPolicyError"
Cohesion: 0.03
Nodes (84): _names(), DependencyBundle, DependencyPreparer, PythonDependencyToolchain, DependencyToolchain, DirEntry, InventoryReader, _scan() (+76 more)

### Community 1 - "validation/test_runner.py"
Cohesion: 0.02
Nodes (91): storable_text(), CommandBlockedError, ProtectedPathError, WorkspaceError, WorkspaceExistsError, WorkspaceNotFoundError, ApprovedCommand, CommandStatus (+83 more)

### Community 2 - "CheckKind"
Cohesion: 0.03
Nodes (92): 7.4.2 Outcomes and aggregation, 7.4.3 Repair eligibility and routing, 7.4.4 Jira wording, 7.4.5 Platform test result capture, 7.4.6 Source coverage, 7.4 Validation, 7.8 Execution adapters, Decision (+84 more)

### Community 3 - "CodeChangeService"
Cohesion: 0.03
Nodes (57): 5.1 Unit of work, ChangeUnitOfWork, CodeChangeService, retry_concurrent(), wrapper(), retry_delay(), RetryingService, actor_allowed() (+49 more)

### Community 4 - "CodeChangeAttempt"
Cohesion: 0.04
Nodes (27): 6.2 Steps (`orchestration/steps.py`), 7.5 Dependency provisioning and egress proxy, MultiRepoBrief, load_verified(), BaselineEntry, CodeChangeAttempt, untestable(), _code() (+19 more)

### Community 5 - "test_run_issue.py"
Cohesion: 0.04
Nodes (77): check_environment(), issue_status(), main(), preflight(), ProviderRepositoryState, RepositoryAccessError, _NoToken, keyword_for() (+69 more)

### Community 6 - "test_multirepo.py"
Cohesion: 0.05
Nodes (101): 11.5 Multi-repository parent and child, ChildStatus, ParentStatus, ReportState, CommentResult, test_children_resumed_after_their_gates_finish_the_parent_once(), handler(), declare() (+93 more)

### Community 7 - "pathlib"
Cohesion: 0.04
Nodes (68): application_files(), build_package(), check_no_secret_names(), collect_site_files(), _install_dependencies(), main(), PackageError, PackageResult (+60 more)

### Community 8 - "composition.py"
Cohesion: 0.03
Nodes (70): Node.js adapter (2026-12-12), 2.2 Worker (`worker_app`, `composition.py:517-664`), 7.8.1 Sandbox acceptance and execution image identity, Decision, 19. Browser image release identity (implemented; the manifest `release/browser-image.json` is committed), main(), JobLeaseReader, _browser_image() (+62 more)

### Community 9 - "steps.py"
Cohesion: 0.03
Nodes (64): 7.4.7 Tests are opt-in, Packages that cannot be obtained, canonical_json(), sha256_hex(), store_model(), StoredArtifact, DeliveryManifest, commit_message() (+56 more)

### Community 10 - "test_coding_agent.py"
Cohesion: 0.06
Nodes (72): AgentRunError, CodingAgent, AgentPhase, CodingAgentConfig, StoryAttachment, transient_cause(), test_the_deep_agent_plans_and_implements_inside_the_real_sandbox(), png() (+64 more)

### Community 11 - "CheckStatus"
Cohesion: 0.08
Nodes (92): decide(), _inconsistent(), _record_inconsistent(), _untested_inconsistent(), CheckStatus, Decision, FakeRunner, test_only_unrequested_tests_make_the_not_validated_decision() (+84 more)

### Community 12 - "test_workspace_limits.py"
Cohesion: 0.04
Nodes (51): WorkspaceDiskSpaceLowError, WorkspaceFileCountError, WorkspaceLimitError, evaluate(), _key(), LimitBreach, measure(), _SpaceArbiter (+43 more)

### Community 13 - "Outcome"
Cohesion: 0.05
Nodes (63): 3.2 Dedupe and enqueue (one transaction), revision_id_for(), DeliveryIdReused, Outcome, PersistenceError, ProcessingStatus, ReceivedDelivery, _comment_taken() (+55 more)

### Community 14 - "FileChange"
Cohesion: 0.05
Nodes (88): FileChange, classify(), _code(), _explain(), _explained(), _first_party_names(), is_test_file(), _names_changed_file() (+80 more)

### Community 15 - "Coordinator"
Cohesion: 0.04
Nodes (17): 5.6 Job kinds, 8.5 Dead jobs: every DEAD path runs the job kind's hook, ChildContext, Coordinator, parent_report_id(), ReportRetryableError, UpstreamContract, Child (+9 more)

### Community 16 - "StepResult"
Cohesion: 0.05
Nodes (39): build_graph(), Nodes, _out(), checked_thread_id(), GateState, StepResult, WorkflowSteps, _config() (+31 more)

### Community 17 - "test_transient_step_errors.py"
Cohesion: 0.04
Nodes (59): 6.1 Approval gates, 6.2 Refusal, retry and failure paths, 6. End-to-end workflow, 5.4 Retries and failure, Failure, retry and idempotency, DeliveryOutcomeUnknownError, FailureReportError, TransientStepError (+51 more)

### Community 18 - "JobFailedError"
Cohesion: 0.05
Nodes (46): 6.1 LangGraph workflow graph, JobFailedError, intake_report_id(), IntakeHandler, CheckpointExpiredError, RepositoryJira, test_a_newer_profile_replaces_a_stale_one_only_when_no_attempt_is_active(), test_a_refused_intake_blocks_only_a_request_that_never_started() (+38 more)

### Community 19 - "run"
Cohesion: 0.05
Nodes (79): FakePort, good_capture(), make(), make_open(), run(), test_a_click_that_leaves_the_story_site_blocks_reading_until_reopened(), test_a_failed_login_is_reported_and_attempts_are_limited(), test_a_failed_navigation_leaves_the_page_untrusted() (+71 more)

### Community 20 - "DestinationPolicy"
Cohesion: 0.05
Nodes (58): _browser_policy(), DestinationPolicy, BrowserProxy, default_gateways(), HostAddresses, main(), _policy(), _ports() (+50 more)

### Community 21 - "ProcessResult"
Cohesion: 0.06
Nodes (76): ProcessResult, captured(), answer(), honest_response(), _launcher(), launcher_module(), payload(), fill() (+68 more)

### Community 22 - "typing"
Cohesion: 0.04
Nodes (38): valid_github_token(), local_session(), valid_token(), test_application_clients_list_tables_on_floci(), acli(), cli(), cli_env(), _env() (+30 more)

### Community 23 - "make_rig"
Cohesion: 0.06
Nodes (62): complete_plan_scope(), FakeReporter, make_rig(), _container(), durable(), FakePreparer, kinds(), plan_with() (+54 more)

### Community 24 - "orchestration/intake.py"
Cohesion: 0.04
Nodes (44): 3.3 Intake job (`code_change.intake`), 3.4 Repository resolution (live, PAT-authorised; no model), 3. Jira intake, Decision, check_repositories(), repository_mappings(), resolve_declared(), RepositoryAccess (+36 more)

### Community 25 - "test_preflight.py"
Cohesion: 0.04
Nodes (50): MultiRepoBlockedError, RepositoryMappingReader, resolve_summary(), _clean_ref(), declarations_for(), _match_name(), _parse(), safe_detail() (+42 more)

### Community 26 - "BaselineError"
Cohesion: 0.05
Nodes (30): BaselineReaders, ProviderRepository, RepositoryBaselineReader, VerifiedBaseline, BaselineError, UnsafePathError, BaselineFile, validate_relative_path() (+22 more)

### Community 27 - "Rejection"
Cohesion: 0.04
Nodes (63): Failure policy, Reason codes (prompt and Jira report show the code as is), Rejection, encrypted_pdf(), gif(), jpeg(), objstm_pdf(), png_of_size() (+55 more)

### Community 28 - "uuid"
Cohesion: 0.04
Nodes (43): _docker(), _image(), Proxy, proxy(), read_file(), settings(), test_a_stream_is_translated_into_bedrock_events(), test_the_proxy_url_is_loopback_so_nothing_leaves_the_machine() (+35 more)

### Community 29 - "ChangeOp"
Cohesion: 0.07
Nodes (68): Platform test result capture (ADR-024), ChangeOp, _docker(), docker_ready(), _left(), new_test_file(), outcome(), _plan() (+60 more)

### Community 30 - "dynamodb/__init__.py"
Cohesion: 0.05
Nodes (36): Clock, SystemClock, decode_decimal(), decode_enum(), decode_int(), decode_json(), decode_timestamp(), decode_uuid() (+28 more)

### Community 31 - "test_session.py"
Cohesion: 0.06
Nodes (64): BrowserLimits, BrowserSessionError, test_a_network_listing_failure_fails_the_session_closed(), test_deeply_nested_runner_output_is_an_invalid_response_not_a_crash(), test_every_docker_network_gateway_and_the_owner_cidrs_reach_the_proxy(), test_more_than_the_inspect_chunk_of_networks_is_covered_and_a_huge_count_fails(), test_session_ids_are_96_bits_and_tmpfs_is_nodev(), test_the_session_passes_only_this_jobs_targets_to_the_proxy_container() (+56 more)

### Community 32 - "keys.py"
Cohesion: 0.06
Nodes (59): 4.1 Tables, 4.2 Index usage, 4.3 Entities and key patterns, 4.5 Idempotency guards, 4.6 Transactional outbox, 4.8 TTL and retention, 4. Persistence, ReportClaim (+51 more)

### Community 33 - "test_dependency_preparer.py"
Cohesion: 0.07
Nodes (56): PublishedVerifier, StaticEgress, test_every_dependency_container_shares_the_limits_including_the_ca_reader(), test_resolver_and_installer_carry_cpu_nofile_and_fsize_limits(), test_the_dependency_containers_run_by_the_image_id_they_were_keyed_under(), test_the_installer_may_write_files_larger_than_the_wheel_download_cap(), test_the_resolver_egress_proxy_is_bounded_in_cpu_swap_and_open_files(), value_after() (+48 more)

### Community 34 - "agent.py"
Cohesion: 0.04
Nodes (32): _part_size(), request_bytes(), request_size(), task_message(), count_tokens(), media_block(), summarization_token_counter(), document_name() (+24 more)

### Community 35 - "ReferenceRefusedError"
Cohesion: 0.04
Nodes (41): ReferenceDocument, ReferenceFetcher, ReferenceRefusedError, address_is_public(), HttpReferenceFetcher, _resolve(), _Text, fetcher() (+33 more)

### Community 36 - "workflow.py"
Cohesion: 0.04
Nodes (34): 4.7 Checkpoints and S3 offload, 9.4 Configuration (approved), Compatibility test, AgentRunUsage, _as_list(), ImplementationPlan, ImplementationReport, PlannedChange (+26 more)

### Community 37 - "re"
Cohesion: 0.04
Nodes (50): test_compose_pins_the_console_to_loopback(), test_terraform_and_bootstrap_enable_the_same_ttl_attributes(), _steps(), test_checkout_does_not_keep_the_token(), test_every_third_party_action_is_pinned_to_a_full_commit_sha(), test_exactly_one_published_digest_is_required(), test_it_deploys_nothing_approves_nothing_and_writes_to_no_repository(), test_it_runs_the_existing_harness_unchanged_and_requires_linux() (+42 more)

### Community 38 - "test_linux_sandbox_acceptance_script.py"
Cohesion: 0.06
Nodes (57): _docker(), engine_facts(), fingerprint(), genuineness_reasons(), image_identity(), main(), _options(), Profile (+49 more)

### Community 39 - "main.py"
Cohesion: 0.05
Nodes (36): add_acceptance_parser(), add_github_parser(), _document(), run_github(), _text(), _verify(), build_parser(), main() (+28 more)

### Community 40 - "MemoryChanges"
Cohesion: 0.06
Nodes (44): MemoryChanges, MemoryChangeUow, live_resolver(), UnregisteredRepositoryJira, assigned(), LosingRaces, lost(), Sleeps (+36 more)

### Community 41 - "test_lambda_handler.py"
Cohesion: 0.09
Nodes (66): reset(), http_api_event(), body_bytes(), headers(), InMemoryWebhookRepository, call(), error_code(), _Exploding (+58 more)

### Community 42 - "test_login_adapter.py"
Cohesion: 0.08
Nodes (64): BrowserEvidenceContext, BrowserToolError, b64(), BrokenArtifacts, corrupted(), FakeSession, new_scope(), opened() (+56 more)

### Community 43 - "collections_abc"
Cohesion: 0.05
Nodes (23): _check_pixel_stream(), _check_png(), _chunk_length_ok(), ScreenshotInvalidError, configure_logging(), get_logger(), redact_sensitive(), _scrub() (+15 more)

### Community 44 - "metadata_verifier.py"
Cohesion: 0.05
Nodes (36): LockedPackage, attested_files(), _https_fetch(), _is_tls_failure(), MetadataVerifier, published_hashes(), trust_context(), WheelVerification (+28 more)

### Community 45 - "subprocess"
Cohesion: 0.05
Nodes (47): docker(), main(), build_event(), attachment_preview(), docker_ready(), draft_pr_lines(), final_lines(), gh_check() (+39 more)

### Community 46 - "ListBaseline"
Cohesion: 0.06
Nodes (55): WorkspaceStatus, baseline(), created(), ListBaseline, make_runtime(), spec(), test_a_bundle_under_the_root_is_mounted_read_only_for_validation(), test_other_directories_are_refused() (+47 more)

### Community 47 - "Table"
Cohesion: 0.07
Nodes (59): ChangeConflictError, ConcurrentModificationError, _attempt_refused(), failure(), DynamoChangeUnitOfWork, Table, attempt_at_plan_approval(), calls() (+51 more)

### Community 48 - "sandbox.py"
Cohesion: 0.04
Nodes (18): Execution adapters (2026-12-09), _reap_browser_orphans(), SubprocessRunner, ContainerLimits, workspace_root_label(), DockerSandbox, _run_capped(), sandbox_run_argv() (+10 more)

### Community 49 - "targets.py"
Cohesion: 0.06
Nodes (57): allowed_origins(), _origin(), _sensitive_path(), StoryBrowserTarget, BrowserTarget, _canonical_target_host(), decode_percent(), extract_targets() (+49 more)

### Community 50 - "publisher.py"
Cohesion: 0.07
Nodes (25): DeliveryError, DeliveryReceipt, DeliveryRequest, DeliveryStep, PullRequestState, is_protected(), tree_hash(), blob_sha() (+17 more)

### Community 51 - "ArtifactKind"
Cohesion: 0.05
Nodes (29): 15. Known code findings, ArtifactKind, S3ArtifactStore, S3StorageError, aws(), backdoor(), bucket(), _keys() (+21 more)

### Community 52 - "ArtifactScope"
Cohesion: 0.07
Nodes (11): ArtifactMeta, ArtifactScope, ArtifactStore, ScopedArtifacts, _prefix(), S3Backdoor, ArtifactBackdoor, ArtifactStoreContract (+3 more)

### Community 53 - "inventory.py"
Cohesion: 0.06
Nodes (20): ExcludedPath, _Facts, InventoryNotice, _join(), load_ini(), _load_json(), _load_toml(), LockfileRecord (+12 more)

### Community 54 - "AttemptStatus"
Cohesion: 0.08
Nodes (52): AttemptStatus, Rig, _patch_baseline_files(), _node_rig(), _plan(), _sandbox_commands(), test_a_check_already_red_before_the_change_ends_blocked_without_a_repair(), test_a_check_green_before_the_change_is_failed_and_repaired() (+44 more)

### Community 55 - "test_browser_e2e_local.py"
Cohesion: 0.09
Nodes (45): tools(), DockerBrowserProvider, evidence_context(), framed(), non_get(), _nothing_left_behind(), rig_with(), run_agent() (+37 more)

### Community 56 - "AwsClients"
Cohesion: 0.05
Nodes (31): 2.1 Webhook Lambda (`ingress`), 8.2 Flows, AWS services (DynamoDB, SQS, S3), credentials_are_dummy(), build_artifact_service(), build_change_service(), build_job_queue(), build_usage_store() (+23 more)

### Community 57 - "source_coverage.py"
Cohesion: 0.06
Nodes (39): _aliases(), _argument(), _checked(), _dotted(), _hides_failure(), _ignored(), _literal(), _may_not_pass() (+31 more)

### Community 58 - "test_credentials.py"
Cohesion: 0.10
Nodes (59): load_credentials(), code_of(), doc(), entry(), load_doc(), test_a_directory_instead_of_a_file_is_refused(), test_a_duplicate_host_inside_one_entry_is_refused(), test_a_fifo_is_not_a_regular_file() (+51 more)

### Community 59 - "Settings"
Cohesion: 0.04
Nodes (18): 14. Observability, Branch names, Configuration (environment contract), Local only: not settings, Repository mapping and the GitHub token, Settings you set, _configured(), open_change_service() (+10 more)

### Community 60 - "dataclasses"
Cohesion: 0.06
Nodes (23): normalise_keyword(), parse_declaration(), map_keywords(), MappedRepository, _reference(), RepositoryMapping, RepositoryResolution, _text() (+15 more)

### Community 61 - "test_browser_e2e_offline.py"
Cohesion: 0.07
Nodes (38): anthropic_over_fake_http(), FakeSession, image_sha(), OfflineProvider, passwords(), RealPlanner, scope_of(), status() (+30 more)

### Community 62 - "test_operations.py"
Cohesion: 0.06
Nodes (33): _ExecutorCostQuery, FakeChanges, FakeQueue, FakeStores, local(), run(), _Sts, test_a_decision_wakes_the_workflow_through_the_dynamodb_job_queue() (+25 more)

### Community 63 - "node_project.py"
Cohesion: 0.07
Nodes (52): _bound(), _check_engines(), detect_node_project(), has_check_script(), install_script_names(), _json_object(), _lower(), _names() (+44 more)

### Community 64 - "test_baseline_reader.py"
Cohesion: 0.08
Nodes (56): commit(), git(), reader_rig(), ReaderRig, add_member(), run(), copy_all(), run() (+48 more)

### Community 65 - "test_slice5_security_fixes.py"
Cohesion: 0.06
Nodes (47): 14. Slice 2: the browser runtime (implemented and verified on real Docker), test_credentials_are_scrubbed_from_every_output_the_page_can_influence(), driver(), code_of(), decide(), driver_with_context(), entry(), FakeGuard (+39 more)

### Community 66 - "PlaywrightDriver"
Cohesion: 0.05
Nodes (15): redact(), _changes_state(), _cookie_domain_matches(), _host_of(), log(), _LoginGrant, _origin_of(), _origin_path() (+7 more)

### Community 67 - "httpx"
Cohesion: 0.08
Nodes (38): classify(), GitHubRateLimitedError, _int_header(), RateLimit, requests_left(), body(), Clock, http_date() (+30 more)

### Community 68 - "DynamoSqsJobQueue"
Cohesion: 0.08
Nodes (15): encode_timestamp(), _code(), _Duplicate, DynamoSqsJobQueue, _ids(), _job_id(), job_id_of_message(), _owned_by() (+7 more)

### Community 69 - "StoryContext"
Cohesion: 0.06
Nodes (44): Revision slots (2026-12-08), Review revisions (ADR-022), _without(), StoryAttachmentNote, StoryContext, _attachments_text(), _browser_block(), implementation_system() (+36 more)

### Community 70 - "browser/test_evidence.py"
Cohesion: 0.08
Nodes (51): BrowserEvidenceSink, EvidenceStoreError, _one_line(), safe_page_url(), safe_title(), StoredEvidence, _utc_now(), validate_screenshot_b64() (+43 more)

### Community 71 - "runtime.py"
Cohesion: 0.06
Nodes (23): AttemptGetter, AttemptStatusReader, Clock, decide(), Evidence, LeaseState, OwnershipReader, OwnerState (+15 more)

### Community 72 - "test_source_coverage.py"
Cohesion: 0.10
Nodes (49): runs_tests(), answer(), on_run(), run(), run(), run_cli(), coverage(), delete() (+41 more)

### Community 73 - "revision.py"
Cohesion: 0.07
Nodes (13): 6.2.1 Review revision job (`code_change.revise`, ADR-022), JobRetryableError, CommentReader, PullRequestReader, newest_delivered(), Revision, RevisionLink, RevisionRejection (+5 more)

### Community 74 - "os"
Cohesion: 0.07
Nodes (25): ArtifactStorageError, _is_regular_file(), encode_meta(), ensure_private_root(), _refuse(), storage_root_diagnostic(), LocalFilesystemArtifactStore, _private_dir() (+17 more)

### Community 75 - "DockerWorkspaceRuntime"
Cohesion: 0.08
Nodes (26): WorkspaceRuntimeError, DockerWorkspaceRuntime, kill(), kill(), _lexists(), _docker(), docker_ready(), leftovers() (+18 more)

### Community 76 - "BrowserSession"
Cohesion: 0.11
Nodes (43): BrowserCommandError, BrowserSession, _finish(), connect_via_proxy(), exec_in(), _hits(), _login(), proxy_log() (+35 more)

### Community 77 - "usage_store.py"
Cohesion: 0.07
Nodes (31): AttemptPointers, _AlreadyRecorded, _AttemptInfo, _bool(), _cost_text(), DynamoUsageStore, _Joins, _opt_str() (+23 more)

### Community 78 - "dynamo.py"
Cohesion: 0.06
Nodes (30): e2e_ready(), _empty_bucket(), pytest_collection_modifyitems(), resources(), skip_reason(), _docker(), docker_ready(), pytest_collection_modifyitems() (+22 more)

### Community 79 - "ARCHITECTURE-DECISIONS.md"
Cohesion: 0.12
Nodes (21): ADR-019: Live PAT repository resolution, Consequences, Context, Decision, ADR-020: Repository registry removed, Consequences, Context, ADR-021: Owner-scoped credentials and Jira-field-authoritative repository selection (+13 more)

### Community 80 - "test_revision_slots.py"
Cohesion: 0.07
Nodes (43): before_start(), start(), _crash_naming_the_attempt(), _overlapped(), _refused_start(), start_attempt(), _set(), test_a_change_before_the_agent_starts_runs_no_model_and_spends_no_slot() (+35 more)

### Community 81 - "test_job_queue_dynamo.py"
Cohesion: 0.09
Nodes (38): JobStatus, item(), job_id_of(), make(), messages(), _NoSend, _outbox_only(), _RetryAfter (+30 more)

### Community 82 - "operations.py"
Cohesion: 0.06
Nodes (23): 6.3 Approvals, _actor(), add_parsers(), _approver(), ApproverIdentityError, _changes(), _costs(), _hard_exit() (+15 more)

### Community 83 - "test_pytest_env.py"
Cohesion: 0.08
Nodes (39): 7.4.1 Pytest plugins, _bundled_plugins(), _pytest11(), pytest_env(), _release(), _repository_mentions(), container_env(), launcher_argv() (+31 more)

### Community 84 - "json"
Cohesion: 0.07
Nodes (30): _browser_runtime(), build_candidate(), CandidateError, _inspect(), main(), _run_chrome(), _parse(), docker_client_env() (+22 more)

### Community 85 - "DynamoMultiRepoStore"
Cohesion: 0.10
Nodes (27): ReportClaim, parent(), _child_values(), DynamoMultiRepoStore, _in(), _Refused, all_items(), child() (+19 more)

### Community 86 - "test_review_fixes.py"
Cohesion: 0.07
Nodes (36): _body_length(), parse_request(), SecretPort, artifacts(), big(), Captures, chunk(), crafted_png() (+28 more)

### Community 87 - "transactions.py"
Cohesion: 0.07
Nodes (12): 4.4 Conditional writes, `row_version` and transactions, TransactionTooLargeError, _and(), DynamoUnitOfWork, _Entry, TxBuilder, _Write, publish() (+4 more)

### Community 88 - "PriceTable"
Cohesion: 0.09
Nodes (32): bedrock_base_model(), CallCost, PriceTable, TokenUsage, UsageTracker, anthropic_message(), _error_response(), handler() (+24 more)

### Community 89 - "test_node_image.py"
Cohesion: 0.07
Nodes (36): dependency_args(), load_node_release_manifest(), _dockerfile(), _fresh_manifest_cache(), _inspect(), _manifests(), Probe, _prod() (+28 more)

### Community 90 - "test_dependency_inventory.py"
Cohesion: 0.09
Nodes (50): _codes(), _config(), _dump(), _lock(), _manifest(), scan(), test_a_truncated_scan_never_claims_absence(), test_absent_manifest_is_explicit() (+42 more)

### Community 91 - "Worker"
Cohesion: 0.07
Nodes (7): 8.1 State machine, JobQueue, _cancelled_by(), _code(), _lost(), Worker, test_the_dispatcher_relays_on_its_interval_and_sweeps_on_its_own()

### Community 92 - "collector.py"
Cohesion: 0.06
Nodes (21): ArtifactError, ArtifactIntegrityError, ArtifactNotFoundError, AttachmentCollector, _list(), model_supports_attachments(), _records(), JiraAttachmentReader (+13 more)

### Community 93 - "attachments.py"
Cohesion: 0.07
Nodes (31): media_tokens(), _note(), Budget, Candidate, check_content(), check_metadata(), context_budget_reason(), _dictionary_top_level() (+23 more)

### Community 94 - "usage.py"
Cohesion: 0.07
Nodes (19): 6.6 Cost ledger and budget, Capture, Persistence and idempotency, Runaway-cost guards (any model), BudgetExceededError, BudgetGuard, extract_usage(), _int() (+11 more)

### Community 95 - ".build"
Cohesion: 0.05
Nodes (20): 6.4 The Deep Agent, 6.5 Model providers, 6.7 Tracing, 6. Agent orchestration, Known live-provider limits (not verified live), Multimodal Jira attachments (design), Not in scope, Provider representation (+12 more)

### Community 96 - "test_execution_adapters.py"
Cohesion: 0.10
Nodes (32): dependency_preparation(), ChecksBlocked, python_profile(), test_dependencies_that_need_network_are_reported_not_enabled(), bound_tests(), check(), Counting, engine_run() (+24 more)

### Community 97 - "test_story_and_reporting.py"
Cohesion: 0.07
Nodes (24): 9. Durable Jira reporting, JiraAuthenticator, _adf(), _adf_text(), _classify(), CommentStatus, JiraOutcomeReporter, ReportOutcome (+16 more)

### Community 98 - "delivered"
Cohesion: 0.09
Nodes (41): delivered(), paused_at_final(), test_a_blocked_revision_leaves_the_pull_request_untouched_and_spends_no_repair(), test_a_closed_or_merged_pull_request_is_refused(), test_a_comment_whose_author_differs_from_the_signed_event_is_refused(), test_a_crash_after_the_attempt_started_resumes_it_and_never_starts_another(), test_a_dead_job_after_the_attempt_started_ends_and_reports_it(), test_a_deleted_or_invisible_comment_is_refused() (+33 more)

### Community 99 - "change_store.py"
Cohesion: 0.09
Nodes (17): _approval(), _attempt(), DynamoChangeStore, _encode_target(), _listing(), _opt_int(), _opt_str(), _opt_uuid() (+9 more)

### Community 100 - "table.py"
Cohesion: 0.07
Nodes (13): Classified, classify(), _classify_cancellation(), resolve_failure(), RetryPolicy, terminal_error(), transport_error(), deserialize_item() (+5 more)

### Community 101 - "test_llm_provider.py"
Cohesion: 0.08
Nodes (36): 7.1 Local (development and test), 7.2 Staging and production, 7. Infrastructure, require_worker_environment(), _build(), build_chat_model(), _floci_bedrock(), bedrock() (+28 more)

### Community 102 - "destinations.py"
Cohesion: 0.07
Nodes (24): canonical_host(), _embedded_ipv4(), endpoint_denials(), is_private(), parse_ip(), parse_legacy_ipv4(), target_sites(), valid_host_name() (+16 more)

### Community 103 - "JiraIssue"
Cohesion: 0.08
Nodes (24): JiraAttachment, JiraCustomField, JiraIssue, JiraProject, JiraRichText, _Model, acceptance_criteria(), Story (+16 more)

### Community 104 - "test_result_capture.py"
Cohesion: 0.10
Nodes (43): extract_frame(), output(), _remove_frames(), _strip_partial_header(), frame(), _base(), _focus(), _node() (+35 more)

### Community 105 - "test_linux_sandbox_acceptance.py"
Cohesion: 0.11
Nodes (37): _docker_run(), inspect(), mounts(), networks(), _node_sandbox(), _requirements(), test_a_browser_failure_leaves_nothing_of_either_runtime_behind(), test_a_python_failure_leaves_no_browser_resources_behind() (+29 more)

### Community 106 - "publish_rig"
Cohesion: 0.11
Nodes (40): Fault, publish_rig(), test_an_open_pull_request_at_another_commit_is_never_taken_over(), posts(), test_a_branch_that_exists_with_another_commit_is_never_overwritten(), test_a_changed_file_whose_remote_bytes_differ_is_refused(), test_a_closed_or_merged_pull_request_for_the_branch_is_a_conflict(), test_a_commit_response_with_another_tree_is_a_tree_mismatch() (+32 more)

### Community 107 - "node_checks.py"
Cohesion: 0.07
Nodes (19): TreeManifest, ChecksContext, ChecksRun, _approved(), _blocked(), _changed(), _edited_judge(), _executed() (+11 more)

### Community 108 - "make_client"
Cohesion: 0.09
Nodes (31): JiraServiceUnavailableError, make_client(), _get(), test_backoff_is_capped(), test_connection_error_retried_then_unavailable(), test_logs_never_contain_secrets(), test_malformed_json(), test_non_json_content_type_rejected() (+23 more)

### Community 109 - "DockerDependencyPreparer"
Cohesion: 0.08
Nodes (9): _reap_dependency_orphans(), DockerDependencyPreparer, _freeze(), ResolverEgressPort, _sha256(), _tree_digest(), WheelVerifierPort, ResolverRoute (+1 more)

### Community 110 - "test_jira_webhook_simulator.py"
Cohesion: 0.09
Nodes (28): check_story(), describe_response(), fetch_issue(), main(), printable(), RefusedError, require_loopback(), serialize() (+20 more)

### Community 111 - "test_publisher_revision.py"
Cohesion: 0.09
Nodes (28): DeliveryOutcome, blob_bytes(), client(), handle(), PublishRig, commits(), settings(), test_an_invalid_identity_email_is_refused_without_echoing_it() (+20 more)

### Community 112 - "ValidationReport"
Cohesion: 0.09
Nodes (29): _check_detail(), error_head(), _failed_commands(), failing_tests(), failure_fingerprint(), is_actionable(), _names(), no_progress() (+21 more)

### Community 113 - "receive.py"
Cohesion: 0.09
Nodes (23): 3.1 Webhook verification (Lambda), _printable(), ReceiveJiraWebhook, _retry_count(), CommentRef, IgnoreReason, IssueRef, EventKind (+15 more)

### Community 114 - "GitHubTokenAuth"
Cohesion: 0.05
Nodes (15): 8. GitHub integration, build_baseline_provider(), build_github_auth(), build_github_policy(), build_jira_reader(), build_jira_reporter(), _jira_authenticator(), GitHubTokenAuth (+7 more)

### Community 115 - "ArtifactService"
Cohesion: 0.15
Nodes (33): ArtifactService, artifacts(), att(), collector(), issue(), limits(), manifest(), Reader (+25 more)

### Community 116 - "costs/report.py"
Cohesion: 0.08
Nodes (22): CostQuery, CostRow, _line(), session_summary(), task_report(), Totals, totals(), CostReporter (+14 more)

### Community 117 - "test_branch_format.py"
Cohesion: 0.09
Nodes (33): DeliveryTarget, branch_name(), checked_branch_format(), _fill(), is_delivery_branch(), _valid_ref(), name(), settings() (+25 more)

### Community 118 - "test_dependency_selection.py"
Cohesion: 0.11
Nodes (42): discover(), _names(), _refused(), test_a_conflict_between_requirements_and_pyproject_groups_surfaces(), test_a_dependency_bearing_or_unparseable_setup_cfg_alone_blocks(), test_a_dev_only_requirements_file_keeps_the_pyproject_selection(), test_a_hostile_setup_cfg_line_is_parsed_in_linear_time(), test_a_huge_dotted_key_is_refused_quickly() (+34 more)

### Community 119 - "credentials.py"
Cohesion: 0.08
Nodes (17): 17. Slice 4: credentials, screenshots the model can see, browser evidence (implemented), Credential, CredentialError, CredentialStore, _host(), _parse(), _ports(), _text() (+9 more)

### Community 120 - "env_contract.py"
Cohesion: 0.09
Nodes (21): main(), DotenvFile, empty_is_unset_keys(), Entry, _env_name(), EnvFileError, forbidden_when_deployed(), _markers() (+13 more)

### Community 121 - "mapper.py"
Cohesion: 0.09
Nodes (35): JiraComment, JiraUser, _custom_field(), _internal_note(), _is_option(), map_attachments(), map_comment(), map_issue() (+27 more)

### Community 122 - "test_slice4_config.py"
Cohesion: 0.10
Nodes (29): build_browser_provider(), settings(), test_a_deployment_that_configured_no_browser_image_starts_without_a_browser(), test_an_issue_without_a_website_never_needs_the_browser_image(), test_the_browser_is_on_by_default(), clean_environment(), settings(), test_a_credentials_file_with_wrong_permissions_stops_start_up() (+21 more)

### Community 123 - "test_queue_stubbed.py"
Cohesion: 0.14
Nodes (38): serialize_item(), claimed(), _client(), condition_failed(), FixedClock, job_item(), message(), receive() (+30 more)

### Community 124 - "CodeChangeRequest"
Cohesion: 0.07
Nodes (5): AttemptListing, ChangeStore, CodeChangeRequest, MemoryChangeStore, _State

### Community 125 - "test_reference_hosts.py"
Cohesion: 0.10
Nodes (34): host_allowed(), _hosts(), load_reference_sources(), normalize_host(), ReferenceSources, url_refusal(), hop(), _public() (+26 more)

### Community 126 - "test_workflow_browser.py"
Cohesion: 0.11
Nodes (32): browser_for_phase(), _target_hosts(), _events(), test_a_cleanup_failure_after_the_agent_finished_is_still_closed_and_finished(), test_a_finished_run_logs_started_with_sorted_hosts_then_closed(), test_a_session_that_cannot_start_logs_neither_started_nor_closed(), test_an_agent_failure_is_logged_as_not_finished_and_still_propagates(), test_nothing_is_logged_without_a_provider_or_targets() (+24 more)

### Community 127 - "test_pipeline_floci.py"
Cohesion: 0.09
Nodes (25): all_s3_objects(), assert_token_never_stored(), change_items(), child_implementation_script(), deliver_twice(), depth(), _fresh_cli_settings(), refused_at_intake() (+17 more)

### Community 128 - "aws_lambda_function.webhook"
Cohesion: 0.09
Nodes (43): aws_apigatewayv2_api.webhook, aws_apigatewayv2_integration.webhook, aws_apigatewayv2_route.jira, aws_apigatewayv2_stage.default, aws_cloudwatch_log_group.function, aws_iam_role_policy.webhook, aws_iam_role_policy.webhook_secret, aws_iam_role.webhook (+35 more)

### Community 129 - "Job"
Cohesion: 0.10
Nodes (31): Job, _dead(), job(), _ok(), _retry(), _RetryAfter, _slow(), test_a_claimed_job_is_logged_with_its_attempt_and_never_its_payload() (+23 more)

### Community 130 - "stores.py"
Cohesion: 0.11
Nodes (22): _default_store(), _run(), run_mappings(), build_repository_mappings(), DynamoRepositoryMappingStore, MappingExistsError, _MappingKey, MappingNotFoundError (+14 more)

### Community 131 - "test_reference_search.py"
Cohesion: 0.09
Nodes (25): SearchHit, SearchResult, AnthropicDocumentSearch, _fetchable(), _secondary(), FakeMessages, FakeSearcher, provider() (+17 more)

### Community 132 - "revision_store.py"
Cohesion: 0.08
Nodes (14): RevisionConflictError, RevisionStore, can_transition(), predecessors(), RevisionStatus, end_revision_record(), revision_outcome(), _opt_str() (+6 more)

### Community 133 - "test_dependency_bundle_docker.py"
Cohesion: 0.09
Nodes (26): validate_requests(), entries(), recover(), root(), run_worker(), test_a_crash_after_publication_is_reused_after_verification(), test_a_crash_before_publication_leaves_nothing_usable(), test_a_crashed_partial_bundle_never_verifies_as_a_cache_entry() (+18 more)

### Community 134 - "test_intake_resolution.py"
Cohesion: 0.12
Nodes (26): repo_state(), ScriptedAccess, mapping_item(), live_coordinator(), test_children_follow_dependencies_then_the_declared_order(), test_every_child_carries_the_target_the_live_check_authorised(), test_more_repositories_than_the_limit_are_refused_without_extra_requests(), test_one_bad_reference_fails_the_whole_story_before_any_child() (+18 more)

### Community 135 - "run_launcher"
Cohesion: 0.14
Nodes (38): LauncherRun, node_hash(), run_launcher(), frame_of(), test_a_collect_only_configuration_executes_nothing(), test_a_fabricated_summary_after_the_session_is_ignored(), test_a_hookwrapper_rewriting_reports_is_a_known_forgery(), test_a_large_output_cannot_push_the_frame_away() (+30 more)

### Community 136 - "issues.py"
Cohesion: 0.09
Nodes (23): Flow, JiraInvalidIssueReferenceError, JiraCommentList, JiraIssueReader, JiraCloudIssueReader, fetch(), comment_page_items(), collect_pages() (+15 more)

### Community 137 - "ManifestError"
Cohesion: 0.10
Nodes (27): _load(), load_release_manifest(), ManifestError, _no_duplicates(), gone(), test_the_committed_browser_manifest_is_valid_digest_pinned_and_matches_the_client(), test_the_committed_manifest_is_valid_and_digest_pinned(), gone() (+19 more)

### Community 138 - "FakeDriver"
Cohesion: 0.14
Nodes (26): FakeDriver, one(), req(), run(), test_bad_arguments(), test_bad_ids_are_invalid_request_with_null_id(), test_close_ends_the_loop_and_later_requests_are_not_answered(), test_driver_errors_keep_their_code() (+18 more)

### Community 139 - "test_result_capture_fix_wave2.py"
Cohesion: 0.13
Nodes (35): _baseline(), _collect(), _extract(), _partial(), test_a_baseline_with_collection_errors_keeps_the_files_that_collected(), test_a_change_that_repairs_a_collection_error_passes(), test_a_changed_plugin_file_or_an_incomplete_plugin_list_forces_the_check(), test_a_config_file_or_rootdir_that_differs_from_the_baselines_forces_the_check() (+27 more)

### Community 140 - "build_browser_tools"
Cohesion: 0.08
Nodes (40): 10. Downloads and uploads, 11. Events, 12. Limitations (stated up front), 13. Official documentation checked (and what it changed), 15. Slice 3: agent tools, Story targets and worker wiring (implemented), 16. Security close-out (read-only browsing and denied host addresses), 18. AWS deployment notes (browser), 1. Goal and non-goals (+32 more)

### Community 141 - "pytest"
Cohesion: 0.14
Nodes (36): discover_repository_dependencies(), discover_dependencies_from_files(), _reqs(), test_a_constraint_incompatible_with_a_requirement_is_a_conflict(), test_an_unsafe_lock_wins_over_an_unobtainable_target(), test_discover_dependencies_from_files_and_merge(), test_in_memory_mapping_reader_dot_slash_normalization(), test_in_memory_mapping_reader_limits_utf8_and_missing_include() (+28 more)

### Community 142 - "fs.py"
Cohesion: 0.08
Nodes (20): 7.7 Workspace limits, meta.json and the reaper, InvalidChangeError, UnsupportedEntryError, TreeEntry, _chmod_dir_nofollow(), delete_file(), _disk_bytes(), exists_regular() (+12 more)

### Community 143 - "redaction.py"
Cohesion: 0.08
Nodes (28): ADR-011: Harness-side reference fetching for the coding agent, Alternatives, Context, Decision, Security implications, Verification (2026-11-26), External integrations, AWS access (IAM) (+20 more)

### Community 144 - "test_checkpointer_dynamo.py"
Cohesion: 0.08
Nodes (13): after(), after_validate(), _blob_graph(), BlobState, _config(), env(), Env, _payload() (+5 more)

### Community 145 - "test_collector.py"
Cohesion: 0.13
Nodes (24): artifacts(), _att(), _Broken, _collector(), _issue(), _Reader, scope(), test_a_blob_that_cannot_be_fetched_again_is_reported_not_retried_forever() (+16 more)

### Community 146 - "browser_proxy.py"
Cohesion: 0.07
Nodes (15): _close(), close_response_head(), _Flow, forward_head(), host_name_addresses(), HostLookupError, is_upgrade(), log() (+7 more)

### Community 147 - "DurableJiraReporter"
Cohesion: 0.08
Nodes (4): 5.7 Dead hooks and maintenance, DurableJiraReporter, JiraReportStore, _Missing

### Community 148 - "TaskOptions"
Cohesion: 0.09
Nodes (21): parse_task_options(), TaskOptionError, TaskOptions, add(), _report_options(), changeset_violations(), is_test_path(), plan_violations() (+13 more)

### Community 149 - "repositories.py"
Cohesion: 0.08
Nodes (16): valid_default_branch(), GitHubRequestBudgetError, job_grants(), response_message(), _body(), _error(), _forbidden(), GitHubRepositoryClient (+8 more)

### Community 150 - "queue.py"
Cohesion: 0.10
Nodes (18): claimed(), current_claim(), JobClaim, JobLease, StoreOwnershipReader, now(), test_a_completed_job_removes_and_an_unreadable_state_skips(), test_a_lease_held_by_another_worker_is_kept() (+10 more)

### Community 151 - "NodeDependencyPreparer"
Cohesion: 0.11
Nodes (17): project_request(), NodeProjectFiles, classify_npm_failure(), NodeDependencyPreparer, _tree_digest(), FakeDocker, preparer(), test_a_bundle_root_below_a_symlinked_directory_still_verifies() (+9 more)

### Community 152 - "test_login_runner.py"
Cohesion: 0.08
Nodes (20): granted(), post(), PostRoute, test_a_route_decision_that_raises_is_a_refusal_never_a_hang(), test_a_valid_login_reaches_the_driver_with_the_default_timeout(), test_get_and_head_still_work_while_a_grant_is_open(), test_login_arguments_are_validated_and_errors_never_echo_values(), test_no_grant_expired_grant_and_used_grant_mean_read_only() (+12 more)

### Community 153 - "test_workspace_reaper.py"
Cohesion: 0.15
Nodes (24): Attempts, Clock, Docker, home(), Ownership, runtime(), test_a_directory_vanishing_mid_scan_never_stops_the_pass(), test_a_failed_claimed_deletion_is_quarantined_with_its_attempt_and_releasable() (+16 more)

### Community 154 - "test_makefile.py"
Cohesion: 0.13
Nodes (30): _cli(), _parsed(), _phony(), _recipe(), _repo_make(), _targets(), test_acceptance_cleans_up_on_any_exit(), test_approval_key_prints_a_new_key_and_writes_nothing() (+22 more)

### Community 155 - "lambda_handler.py"
Cohesion: 0.09
Nodes (22): 1.1 Package tree, 1.2 Entry points, 1. Repository and module architecture, ADR-016: Native Lambda webhook ingress behind an API Gateway HTTP API, Consequences, Context, Decision, Rejected alternatives (+14 more)

### Community 156 - "jira/errors.py"
Cohesion: 0.11
Nodes (14): run(), JiraAuthenticationError, JiraIntegrationError, JiraIssueNotFoundError, JiraPermissionError, JiraRateLimitError, JiraResponseError, JiraTimeoutError (+6 more)

### Community 157 - "test_node_dependency_bundle_docker.py"
Cohesion: 0.10
Nodes (17): encode_inputs(), NodeDependencyToolchain, NodePreparer, NodeLock, _ok(), prepared(), preparer(), recording() (+9 more)

### Community 158 - "WorkspaceHandle"
Cohesion: 0.09
Nodes (7): Future worker deployment (proposed, not implemented), WorkspaceHandle, _ids(), Reporter, Runtime, SandboxStarter, Tree

### Community 159 - "test_lambda_package.py"
Cohesion: 0.09
Nodes (27): archive_contents(), module_closure(), strip_console_script_records(), write_deterministic_zip(), _contents(), fake_site(), install(), FakeInstall (+19 more)

### Community 160 - "workspaces/models.py"
Cohesion: 0.08
Nodes (11): ChangeLimits, CleanupResult, CommandResult, ResultCapture, WorkspaceSpec, BaselineSource, WorkspaceRuntime, finish() (+3 more)

### Community 162 - "json_response"
Cohesion: 0.15
Nodes (30): comment_payload(), comments_page(), json_response(), user(), _reader(), test_bad_comment_page_shape(), test_comment_total_cap_marks_truncation(), handler() (+22 more)

### Community 163 - "unit/test_composition.py"
Cohesion: 0.10
Nodes (18): describe(), floci_settings(), stub_tables(), test_a_failing_workspace_reaper_does_not_abort_worker_startup(), test_intake_builds_the_dynamodb_webhook_repository_and_no_sqs_or_s3_client(), test_startup_warns_when_automatic_mode_cannot_approve_final(), test_the_jira_reader_fetches_the_task_options_field_when_configured(), test_the_resume_handler_reports_through_the_cleanup_step_and_knows_the_coordinator() (+10 more)

### Community 164 - "ReportState"
Cohesion: 0.11
Nodes (24): marker(), report_text(), ReportState, Rig, test_a_200_posts_once_with_the_marker_and_settles_posted(), test_a_429_waits_retry_after_then_posts_after_checking_for_the_marker(), test_a_comment_by_someone_else_carrying_the_marker_does_not_suppress_the_report(), test_a_failed_lookup_never_posts_blindly() (+16 more)

### Community 165 - "test_portable_paths.py"
Cohesion: 0.13
Nodes (28): find_repository_root(), checkout(), make_checkout(), notes(), settings(), test_a_dangling_var_symlink_is_not_replaced(), test_a_fresh_clone_gets_a_private_var_and_a_usable_workspace_root(), test_a_relative_root_reaching_the_check_is_still_refused() (+20 more)

### Community 166 - "test_resolver_tls.py"
Cohesion: 0.13
Nodes (26): classify_resolver_failure(), corporate_ca_certificates(), ca_file(), _env(), FakeDocker, _mounts(), _pem_certificate(), _preparer() (+18 more)

### Community 167 - "safety.py"
Cohesion: 0.14
Nodes (23): GitInfo, _git(), inspect_safety(), _load(), _place(), _primary(), read_git(), Safety (+15 more)

### Community 168 - "smoke"
Cohesion: 0.10
Nodes (17): check(), check_instance(), check_resources(), check_sandbox(), check_webhook_to_worker(), post(), check_worker(), Instance (+9 more)

### Community 169 - "verify_run"
Cohesion: 0.14
Nodes (24): ChangeFocus, verify_run(), focus(), _baseline(), _extract(), test_1001_created_tests_and_a_600_character_id_pass(), test_a_baseline_frame_keeps_per_file_counts_ids_and_deselection(), test_a_config_change_that_deselects_more_is_blocked() (+16 more)

### Community 170 - "test_blocked_validation.py"
Cohesion: 0.13
Nodes (21): assert_blocked_without_delivery(), bad(), FailingAfterImplementation, implement(), kinds(), on_test(), rig_with(), run() (+13 more)

### Community 171 - "pipeline.py"
Cohesion: 0.12
Nodes (16): AcceptanceCommandError, AcceptanceError, CommandResult, checkbox_state(), document_hashes(), _cases(), CommandRunner, _commands() (+8 more)

### Community 172 - "templates.py"
Cohesion: 0.11
Nodes (23): WorkflowPreconditionError, ProfileReader, builtin_profile(), builtin_profile_document(), node_profile(), node_profile_document(), profile_version_id_for_language(), standard_profile() (+15 more)

### Community 173 - "test_image_identity.py"
Cohesion: 0.09
Nodes (20): _has_digest(), image_identity_state(), Docker, _settings(), test_a_different_image_id_is_a_mismatch(), test_a_digest_reference_must_be_among_the_local_image_repo_digests(), test_a_matching_image_id_is_verified_by_inspecting_the_id_itself(), test_a_null_repo_digest_list_is_an_empty_list_not_a_mismatch_for_an_id_pin() (+12 more)

### Community 174 - "test_delivery_evidence.py"
Cohesion: 0.15
Nodes (26): honest(), automatic(), awaiting_final(), forge(), kinds(), _legacy(), on_test(), _other_attempt() (+18 more)

### Community 175 - "Ctx"
Cohesion: 0.09
Nodes (6): FakeComments, FakePullRequests, MemoryRevisionStore, RecordingReporter, Ctx, _failing_release()

### Community 176 - "test_aws_terraform.py"
Cohesion: 0.09
Nodes (20): approval_delete_statements(), delete_item_permitted(), allowed(), run_prepare(), setting_names(), statements(), test_artifacts_are_write_once(), test_delete_item_matches_the_application_access_policy() (+12 more)

### Community 177 - "test_browser_release.py"
Cohesion: 0.17
Nodes (23): load_browser_release_manifest(), _fresh_cache(), _image_of(), _manifest(), Probe, _settings(), _start(), test_a_local_image_that_is_not_the_approved_artifact_is_refused() (+15 more)

### Community 178 - "ResolverEgress"
Cohesion: 0.11
Nodes (16): ResolverEgress, _index_reachable(), _ok(), _requirements(), test_a_proxy_left_by_a_sigkilled_worker_is_removed_by_the_next_route(), test_resolver_route_allows_only_the_index_through_the_proxy(), main(), Docker (+8 more)

### Community 179 - "test_graphify_hook.py"
Cohesion: 0.20
Nodes (22): repo(), Repo, runs(), test_added_renamed_and_deleted_files_are_reflected(), test_check_fails_when_graphify_fails(), test_check_passes_when_fresh_and_fails_when_stale(), test_commit_all_flag_includes_the_refreshed_graph(), test_commit_without_source_changes_does_not_rebuild() (+14 more)

### Community 180 - "result_frames.py"
Cohesion: 0.12
Nodes (19): id_hashes(), raw_frame(), test_a_failing_pytest_subtest_fails_its_test(), test_a_failing_unittest_subtest_fails_its_test(), test_a_node_id_over_500_characters_is_hashed(), test_a_path_mode_that_is_not_a_boolean_is_refused(), test_a_test_that_closes_the_frame_descriptor_leaves_no_frame_and_keeps_its_exit(), test_every_collected_file_has_collected_and_passed_counts() (+11 more)

### Community 181 - "test_settings.py"
Cohesion: 0.14
Nodes (27): s(), test_a_deployed_worker_or_cli_loads_without_the_webhook_keys(), test_a_shells_aws_variables_never_configure_the_application(), test_aws_defaults_name_the_local_resources(), test_aws_resource_names_are_validated(), test_configured_github_outside_development_and_test_requires_a_manual_final_gate(), test_cost_settings_are_read_from_the_environment(), test_cost_settings_default_to_the_documented_values() (+19 more)

### Community 182 - "test_artifact_service.py"
Cohesion: 0.10
Nodes (20): ArtifactRedactionError, ArtifactTooLargeError, redact_text(), prepare_for_storage(), test_the_per_attempt_quota_applies_through_the_service(), _Doc, service(), test_a_fine_grained_pat_is_redacted_from_artifact_text() (+12 more)

### Community 183 - "test_jira_attachments.py"
Cohesion: 0.10
Nodes (15): BasicAuthenticator, _att(), _raw(), _reader(), test_attachment_metadata_is_kept_and_urls_are_dropped(), test_download_errors_map_to_jira_errors(), test_download_refuses_a_non_numeric_id_before_any_request(), test_download_timeouts_are_retried_then_raised_as_retryable() (+7 more)

### Community 184 - "test_paths_fs_policy.py"
Cohesion: 0.10
Nodes (21): DirectoryBaseline, base(), cmd(), profile(), test_a_command_id_that_is_not_in_the_profile_is_blocked(), test_a_fifo_in_a_tree_never_blocks_a_read_or_a_write(), test_a_profile_command_becomes_an_approved_command(), test_create_never_overwrites_and_modify_needs_an_existing_file() (+13 more)

### Community 185 - "test_revision_webhook.py"
Cohesion: 0.16
Nodes (22): adf(), comment_payload(), payload(), policy(), send(), story_known(), test_a_comment_event_without_its_issue_or_comment_is_refused(), test_a_comment_in_another_project_is_out_of_scope() (+14 more)

### Community 186 - "FakeContext"
Cohesion: 0.08
Nodes (6): FakeBrowser, FakeContext, _Loc, __aenter__(), _targets(), test_a_second_submit_url_with_another_or_state_changing_query_is_refused()

### Community 187 - "acca_pytest_launcher.py"
Cohesion: 0.10
Nodes (13): encode_frame(), _fail(), _final(), id_hash(), id_key(), ids_digest(), _inside(), main() (+5 more)

### Community 188 - "test_env_scripts.py"
Cohesion: 0.23
Nodes (25): assert_no_values(), files(), run(), test_a_file_that_is_not_utf8_is_reported_by_path_only(), test_an_advanced_setting_is_known_and_survives_a_sync(), test_an_empty_required_key_counts_as_missing(), test_an_unclosed_quote_never_turns_value_lines_into_key_names(), test_apply_backs_up_and_rewrites_with_the_example_comments() (+17 more)

### Community 189 - "graphify-validation.yml"
Cohesion: 0.08
Nodes (30): concurrency, cancel-in-progress, group, if, runs-on, steps, timeout-minutes, jobs (+22 more)

### Community 190 - "aws/outputs.tf"
Cohesion: 0.11
Nodes (30): aws_cloudwatch_log_group.worker, aws_cloudwatch_metric_alarm.jobs_dlq, aws_dynamodb_table.this, aws_iam_role_policy.worker, aws_s3_bucket_lifecycle_configuration.this, aws_s3_bucket_public_access_block.this, aws_s3_bucket_server_side_encryption_configuration.this, aws_s3_bucket.this (+22 more)

### Community 192 - "test_local_status.py"
Cohesion: 0.16
Nodes (20): main(), _client(), _default_queue_name(), _missing(), _outbox_client(), _queue_stub(), _queue_with(), _Stub (+12 more)

### Community 193 - "world.py"
Cohesion: 0.11
Nodes (15): docker(), Resources, KillOnFirstCall, main(), rig(), sandboxes_of(), build_world(), dump() (+7 more)

### Community 194 - "test_release_enforcement.py"
Cohesion: 0.19
Nodes (19): ReleaseManifest, _fresh_manifest_cache(), _manifest(), _no_manifest(), Probe, _prod(), _start(), test_a_local_image_that_is_not_the_approved_artifact_is_refused() (+11 more)

### Community 195 - "test_errors.py"
Cohesion: 0.16
Nodes (22): assert_clean(), _Broken, cancelled(), failed(), sleeps(), Sleeps, stubbed(), test_cancellation_for_other_reasons_names_the_reason_only() (+14 more)

### Community 196 - "test_execution_image.py"
Cohesion: 0.14
Nodes (21): _dockerfile(), FakeDocker, LabelledDocker, launcher_protocol(), _run(), test_an_image_built_before_the_result_protocol_is_outdated_and_rebuilt(), test_an_image_with_the_current_protocol_is_present_and_not_rebuilt(), test_build_context_is_only_dockerfile_and_requirements() (+13 more)

### Community 197 - "test_delivery_without_tests.py"
Cohesion: 0.19
Nodes (25): check(), compiled(), compiler(), manifest_of(), refusals(), test_a_body_over_the_size_limit_is_still_rejected(), test_a_changed_test_file_fails_before_anything_runs(), test_a_compile_that_cannot_run_is_blocked_not_passed() (+17 more)

### Community 198 - "test_revision_dynamo.py"
Cohesion: 0.16
Nodes (16): DynamoRevisionStore, _SlotRefused, items(), record(), repo(), slot(), test_a_concurrent_release_and_start_have_exactly_one_winner(), test_a_released_reservation_reclaimed_by_its_revision_starts() (+8 more)

### Community 199 - "test_agent_integration.py"
Cohesion: 0.10
Nodes (16): story(), test_a_multi_repository_run_is_told_what_the_other_repositories_are_for(), test_a_single_repository_run_is_told_what_its_repository_is_for(), test_nothing_is_added_without_a_mapping(), build(), captured(), _Session, settings() (+8 more)

### Community 200 - ".run_once"
Cohesion: 0.08
Nodes (13): BeatScriptQueue, test_a_hung_heartbeat_times_out_before_the_lease_runs_out_and_records_nothing(), slow(), test_a_successful_heartbeat_renews_the_lease_and_the_job_completes(), test_a_timeout_raised_by_the_heartbeat_call_itself_is_a_transient_failure(), test_a_transient_heartbeat_failure_is_retried_and_the_job_completes(), test_each_job_runs_inside_its_own_job_context(), handler() (+5 more)

### Community 201 - "test_live_repository_check.py"
Cohesion: 0.12
Nodes (20): http_date_epoch(), retry_after_seconds(), pat_auth(), body(), _connect(), _no_sleep(), no_wait_policy(), resolve() (+12 more)

### Community 202 - "to_rich_text"
Cohesion: 0.18
Nodes (24): _attr(), _blocks(), _children(), _inline(), _list(), _render(), _State, to_rich_text() (+16 more)

### Community 203 - "test_delivery_eligibility.py"
Cohesion: 0.21
Nodes (24): _evidence(), passed(), baseline(), refusals(), _runner(), test_a_blocked_source_coverage_check_is_refused_whatever_the_decision(), test_a_legacy_report_is_refused_first_as_missing_evidence(), test_a_legacy_report_without_evidence_is_never_deliverable() (+16 more)

### Community 204 - "test_model_fallback.py"
Cohesion: 0.15
Nodes (18): tool(), answer(), down(), note(), plan_answer(), provider(), respond(), run() (+10 more)

### Community 205 - "environment"
Cohesion: 0.07
Nodes (29): name, FLOCI_DEFAULT_REGION, FLOCI_SERVICES_DOCKER_NETWORK, FLOCI_SERVICES_UI_BIND_ADDRESS, FLOCI_SERVICES_UI_IMAGE, FLOCI_STORAGE_MODE, FLOCI_STORAGE_PERSISTENT_PATH, FLOCI_STORAGE_SERVICES_DYNAMODB_ITEM_LAYOUT (+21 more)

### Community 206 - "browser-image-release.yml"
Cohesion: 0.07
Nodes (28): concurrency, cancel-in-progress, group, defaults, run, BUILDX_NO_DEFAULT_ATTESTATIONS, REFERENCE, jobs (+20 more)

### Community 207 - "execution-image-release.yml"
Cohesion: 0.07
Nodes (28): concurrency, cancel-in-progress, group, defaults, run, BUILDX_NO_DEFAULT_ATTESTATIONS, REFERENCE, jobs (+20 more)

### Community 208 - "node-image-release.yml"
Cohesion: 0.07
Nodes (28): concurrency, cancel-in-progress, group, defaults, run, BUILDX_NO_DEFAULT_ATTESTATIONS, REFERENCE, jobs (+20 more)

### Community 209 - "browser/runner.py"
Cohesion: 0.11
Nodes (16): _error(), _fixed_point(), _handle(), _key_names(), _line(), main(), _query_changes_state(), _query_pairs() (+8 more)

### Community 210 - "GateStatus"
Cohesion: 0.18
Nodes (21): decide(), GateStatus, _filled(), _gate(), _replace(), test_a_blocked_mandatory_gate_is_blocked(), test_a_complete_local_pass_is_approved(), test_a_duplicate_gate_is_incomplete() (+13 more)

### Community 211 - "payload.py"
Cohesion: 0.13
Nodes (21): adf_text(), _Comment, comment_content_sha256(), comment_event(), _CommentAuthor, CommentEvent, _CommentEvent, _CommentFields (+13 more)

### Community 212 - "Duplex"
Cohesion: 0.08
Nodes (6): Duplex, _ProcessDuplex, Spawner, SubprocessSpawner, test_subprocess_spawner_exchanges_lines_with_a_real_process(), test_no_docker_client_environment_holds_the_token()

### Community 213 - "test_jira_architecture.py"
Cohesion: 0.11
Nodes (16): _imports(), test_application_depends_only_inward(), test_domain_has_no_http_or_web_imports(), test_httpx_is_a_runtime_dependency(), test_no_http_route_exposes_jira_rest(), test_no_http_write_calls_in_jira_integration(), test_the_reporter_only_adds_a_comment(), imports() (+8 more)

### Community 214 - "AI Code Change Agent: Low-Level Design"
Cohesion: 0.07
Nodes (27): 10. Artifact storage, 11.1 Request lifecycle, 11.2 Job lifecycle (`JobStatus`), 11.3 Attempt lifecycle (`AttemptStatus`), 11.4 Durable Jira report lifecycle (`ReportState`), 11. State machines, 12.1 Fields, 12.2 Cross-field rules (`core/config.py:343-453`) (+19 more)

### Community 215 - "test_report_attachment_section.py"
Cohesion: 0.15
Nodes (13): AttachmentBundle, AttachmentInput, AttachmentNote, attachment_report_section(), _shown_type(), _Attachments, _report(), _rig() (+5 more)

### Community 216 - "test_resolver_tls_docker.py"
Cohesion: 0.14
Nodes (14): Index, Pki, _preparer(), RecordingRunner, _request(), _requirements(), _run(), test_the_coding_sandbox_has_no_network() (+6 more)

### Community 217 - "test_repair_cycles.py"
Cohesion: 0.20
Nodes (19): assert_not_delivered(), automatic(), bad(), kinds(), run(), test_a_change_that_passes_first_time_spends_no_repair_cycle(), test_a_failed_run_still_records_its_usage(), implement() (+11 more)

### Community 218 - "Architecture decisions (owner-approved 2026-11-25)"
Cohesion: 0.07
Nodes (23): Amendments (2026-11-25, owner-approved), Architecture decisions (owner-approved 2026-11-25), Execution sandbox acceptance (2026-12-09), Local AWS emulator (2026-11-27), Multi-repository, research and cost guards (2026-11-26), Persistence on DynamoDB, SQS and S3 (2026-11-27), Platform test result capture (2026-12-05), Review feedback (2026-12-04) (+15 more)

### Community 219 - "test_a_multi_repository_story_in_manual_mode_completes_its_parent_once"
Cohesion: 0.11
Nodes (14): cli(), small_planning_script(), test_a_grant_revoked_before_publishing_stops_without_any_write(), test_a_multi_repository_story_in_manual_mode_completes_its_parent_once(), at_final(), b_ended(), both_at_plan(), parent_reported() (+6 more)

### Community 220 - "test_workspace_limits_docker.py"
Cohesion: 0.16
Nodes (14): assert_hardened(), Box, box(), _docker(), docker_ready(), inspect(), make(), sandbox() (+6 more)

### Community 221 - "test_receive_webhook.py"
Cohesion: 0.20
Nodes (21): RejectionCode, make(), reject_code(), test_content_type_must_be_json(), test_delivery_id_missing_or_malformed_rejected(), test_duplicate_delivery_is_reported_duplicate(), test_every_issue_type_starts_a_change_request(), test_header_names_are_case_insensitive() (+13 more)

### Community 222 - "test_webhook_signature.py"
Cohesion: 0.16
Nodes (15): VerificationResult, JiraCloudSignatureVerifier, sign(), test_altered_body_mismatch(), test_malformed_signature(), test_missing_signature(), test_rejects_short_secret(), test_unicode_payload_over_exact_utf8_bytes() (+7 more)

### Community 223 - "test_browser_login_redirect_docker.py"
Cohesion: 0.14
Nodes (13): _requirements(), bodies(), login(), _requirements(), test_a_307_or_308_answer_to_the_login_post_never_repeats_the_password(), test_a_get_redirect_chain_to_a_state_changing_path_never_reaches_it(), test_a_redirect_of_the_login_post_to_a_state_changing_path_is_not_followed(), test_a_second_submit_button_with_a_state_changing_query_makes_it_no_login_form() (+5 more)

### Community 224 - "DynamoDB data model, job model and checkpointer"
Cohesion: 0.08
Nodes (25): 10.1 DynamoDB (`docs/services/dynamodb.md` at 2.5.0), 10.2 SQS and S3 (used by the job model and artifact store), 10.3 Bedrock Runtime (`docs/services/bedrock-runtime.md` at 2.5.0), 10.4 Gaps to design and test around, 10. Floci 2.5.0 verification, 11. LLM modes, 12. Where data lives, 13. Cost (+17 more)

### Community 225 - "test_teardown_shield.py"
Cohesion: 0.15
Nodes (12): drain_teardowns(), tear_down(), _teardown_done(), Runtime, Sandboxes, test_a_second_cancellation_cannot_interrupt_the_teardown(), test_a_teardown_cut_off_by_cancellation_can_be_awaited_before_the_loop_closes(), test_both_steps_run_in_order() (+4 more)

### Community 226 - "test_pipeline.py"
Cohesion: 0.22
Nodes (15): h2_status(), test_a_marked_checkbox_is_still_not_granted_by_the_pipeline(), test_a_passing_report_does_not_authorize_anthropic_github_aws_or_h2(), FakeRunner, git_info(), settings(), test_a_changed_owner_document_blocks_the_run(), test_a_failing_suite_stays_blocked_and_owner_stays_unauthorized() (+7 more)

### Community 227 - "_env.sh"
Cohesion: 0.15
Nodes (20): ensure_queue(), queue_attribute(), 10-sqs.sh script, 20-s3.sh script, create_table(), ensure_table(), gsi_layout(), 60-dynamodb.sh script (+12 more)

### Community 228 - "test_node_checks_docker.py"
Cohesion: 0.18
Nodes (15): _check(), baseline(), _docker(), docker_ready(), _pkg(), test_a_failing_lint_is_blamed_on_the_change_only_when_the_base_passes(), test_a_js_file_with_jsx_defers_to_the_repository_script(), test_a_jsx_change_is_judged_by_the_repository_lint_script_in_the_sandbox() (+7 more)

### Community 229 - "MemoryReportStore"
Cohesion: 0.10
Nodes (3): adf_text(), Clock, MemoryReportStore

### Community 230 - "MemoryQueue"
Cohesion: 0.11
Nodes (6): FlakyQueue, MemoryQueue, test_a_dead_hook_cut_off_by_the_maintenance_budget_counts_as_a_failure(), claim(), claim(), test_the_relay_keeps_dispatching_while_jira_reporting_hangs()

### Community 231 - "aws_instance.worker"
Cohesion: 0.15
Nodes (23): aws_iam_instance_profile.worker, aws_iam_role_policy_attachment.worker_ssm, aws_iam_role.worker, aws_instance.worker, aws_s3_object.source, aws_security_group.worker, aws_vpc_security_group_egress_rule.worker, data.aws_iam_policy_document.assume_ec2 (+15 more)

### Community 232 - "test_table_schema.py"
Cohesion: 0.13
Nodes (12): _index_keys(), projections(), schema(), test_both_tables_are_on_demand_standard_class(), test_indexes_are_sparse(), test_no_index_projects_all_attributes(), test_terraform_decodes_the_same_schema_files(), _key() (+4 more)

### Community 233 - "aws/variables.tf"
Cohesion: 0.16
Nodes (20): data.aws_vpc.worker, Terraform module: infra/terraform/aws, local.worker_environment, module.webhook, provider.aws, var.app_env, var.aws_region, var.browser_enabled (+12 more)

### Community 234 - "test_checkpointer.py"
Cohesion: 0.14
Nodes (10): _build(), RecordingSaver, test_a_checkpoint_with_an_implementation_plan_round_trips_without_a_warning(), test_the_built_saver_uses_the_allow_listed_serializer_everywhere(), test_the_checkpoint_ttl_follows_acca_checkpoint_ttl_days(), test_the_local_saver_uses_the_app_session_and_the_floci_endpoint_for_s3(), test_the_runner_builds_short_thread_ids(), test_thread_ids_must_stay_under_200_characters() (+2 more)

### Community 235 - "doctor.py"
Cohesion: 0.18
Nodes (11): arch_label(), ca_status(), check_docker(), check_uv(), classify_error(), default_run(), find_python(), find_tool() (+3 more)

### Community 236 - "test_architecture.py"
Cohesion: 0.17
Nodes (14): files(), imports(), test_github_adapters_use_rest_only_and_keep_the_token_out_of_urls_and_processes(), test_github_writes_never_merge_force_or_touch_other_verbs(), test_no_redis_and_no_static_allowlist(), test_nothing_imports_a_sql_driver_orm_or_migration_tool(), test_only_the_anthropic_and_bedrock_providers_exist(), test_sdk_imports_are_confined() (+6 more)

### Community 237 - "test_execution_references.py"
Cohesion: 0.20
Nodes (18): check(), run(), test_a_deleted_module_still_loaded_by_name_is_blocked(), test_a_hidden_assertion_or_an_aliased_block_is_not_evidence(), test_a_launch_inside_a_test_that_cannot_pass_is_not_evidence(), test_a_literal_dynamic_reference_links_the_module(), test_a_load_whose_failure_is_expected_or_swallowed_is_not_evidence(), test_a_test_helper_that_runs_the_command_counts() (+10 more)

### Community 238 - "Local end-to-end run: one real Jira issue, one command"
Cohesion: 0.10
Nodes (21): Approval signing key, Approvals, reports and failed jobs, Command reference, Dry run, then the real run, Duplicates, `.env` settings for a real run, Issue Summary, Jira issues, runs and results (+13 more)

### Community 239 - "test_score.py"
Cohesion: 0.22
Nodes (15): _file_of(), parse_junit(), score_suite(), _status(), test_a_failure_and_an_error_are_recorded(), test_a_nonzero_exit_without_a_coverage_explanation_fails_the_suite(), test_a_parse_error_fails_every_junit_gate(), test_a_skip_fails_the_gate() (+7 more)

### Community 240 - "RepositoryInventory"
Cohesion: 0.18
Nodes (15): compact_inventory(), head(), failed_inventory(), RepositoryInventory, inventory_repository_tree(), _bytes(), _excluded(), inventory_dependency_files() (+7 more)

### Community 241 - "test_webhook_ingress_policy.py"
Cohesion: 0.15
Nodes (13): _actions(), _policy(), _statement(), test_dynamodb_grants_exactly_the_intake_actions_on_the_table_only(), test_dynamodb_is_limited_to_the_intake_partitions(), test_every_partition_intake_touches_matches_a_leading_key_prefix(), test_logs_are_limited_to_the_function_log_group(), test_no_other_service_is_granted() (+5 more)

### Community 242 - "test_doctor.py"
Cohesion: 0.18
Nodes (13): fake_run(), test_ca_status_reports_names_and_never_contents(), test_classify_error(), test_docker_states(), test_main_explain_and_script_runs_with_plain_python(), test_make_doctor_target_exists_and_python_version_pinned(), test_make_guard_reports_missing_uv_instead_of_make_error(), test_python_found_via_uv_then_path_and_wrong_version_rejected() (+5 more)

### Community 243 - "acceptance/report.py"
Cohesion: 0.19
Nodes (13): owner_authorization(), AcceptanceReport, _actual(), build_report(), _focus(), _gate(), _handoff(), _matrix() (+5 more)

### Community 244 - "test_node_dependency_toolchain.py"
Cohesion: 0.22
Nodes (13): decode_inputs(), FakePreparer, project(), tarball(), test_a_bundle_without_a_preparer_is_unavailable_and_nothing_is_a_no_op(), test_an_unsupported_project_is_refused_with_a_fixed_code(), test_every_ecosystem_takes_the_same_discovery_and_bundle_path(), test_no_lockfile_is_refused() (+5 more)

### Community 245 - "test_node_image_docker.py"
Cohesion: 0.17
Nodes (12): check_image_present(), _docker(), docker_ready(), _exec(), sandbox(), test_a_python_image_is_never_taken_for_the_node_image(), test_node_options_are_empty_in_the_sandbox(), test_the_effective_controls_are_recorded_for_the_linux_acceptance_run() (+4 more)

### Community 246 - "test_composition_floci.py"
Cohesion: 0.17
Nodes (9): _count(), handler(), _items(), _settings(), test_a_filled_copy_of_env_example_starts_a_worker(), test_a_signed_webhook_is_one_dynamodb_transaction(), test_the_worker_app_enters_and_exits_cleanly_against_floci(), worker_settings() (+1 more)

### Community 247 - "check_execution_image.py"
Cohesion: 0.21
Nodes (9): build_argv(), ca_file(), _dotenv_value(), expected_protocol(), image_protocol(), inspect_image(), main(), resolve_image() (+1 more)

### Community 248 - "score.py"
Cohesion: 0.24
Nodes (13): _junit(), _terraform(), GateResult, GateSpec, _block(), blocked(), Case, _junit_gate() (+5 more)

### Community 249 - "acceptance/runner.py"
Cohesion: 0.15
Nodes (7): guard_argv(), SubprocessRunner, test_a_timeout_is_exit_124(), test_apply_push_and_vendor_hosts_are_refused(), test_catalog_commands_are_allowed_and_do_not_apply(), test_child_processes_see_no_vendor_credentials(), test_terraform_gate_initialises_each_root_without_a_backend_before_validate()

### Community 250 - "CommentJira"
Cohesion: 0.21
Nodes (9): rig(), test_a_permanent_failure_is_recorded_once(), test_a_report_is_stored_before_the_post_and_settles_out_of_the_retry_index(), test_a_stale_claim_is_recovered_once_and_concurrent_claims_get_one_winner(), test_cancel_settles_only_a_pending_report(), test_requeue_refuses_a_cancelled_report(), test_requeue_sends_only_a_permanent_failure_back_to_the_retry_index(), test_transient_rounds_are_retried_from_the_index_and_bounded() (+1 more)

### Community 251 - "test_private_policy.py"
Cohesion: 0.20
Nodes (15): judged(), parse_policy(), policy_for(), test_a_named_host_cannot_move_to_other_private_addresses_during_the_session(), test_a_private_address_the_issue_does_not_name_is_refused(), test_a_target_of_the_issue_may_resolve_to_any_private_form(), test_a_target_that_also_resolves_publicly_may_not_reach_private_addresses(), test_an_http_target_may_upgrade_to_https_but_not_the_reverse() (+7 more)

### Community 252 - "ADR-010: Dynamic dependency provisioning by trusted infrastructure"
Cohesion: 0.12
Nodes (17): ADR-010: Dynamic dependency provisioning by trusted infrastructure, Alternatives, Amendment: manifest discovery (2026-12-04), Behaviour before this ADR (C2), Context, Decision, Hardening and verified behaviour (2026-11-26), Implemented form (+9 more)

### Community 253 - "with"
Cohesion: 0.15
Nodes (17): GITHUB_TOKEN, IMAGE_PIN_SOURCE, steps, env, id, if, name, run (+9 more)

### Community 254 - "with"
Cohesion: 0.15
Nodes (17): GITHUB_TOKEN, IMAGE_PIN_SOURCE, steps, env, id, if, name, run (+9 more)

### Community 255 - "with"
Cohesion: 0.15
Nodes (17): GITHUB_TOKEN, IMAGE_PIN_SOURCE, steps, env, id, if, name, run (+9 more)

### Community 256 - "floci"
Cohesion: 0.12
Nodes (16): name, name, FLOCI_SERVICES_DOCKER_NETWORK, FLOCI_SERVICES_UI_ENABLED, container_name, environment, networks, ports (+8 more)

### Community 257 - "pricing.py"
Cohesion: 0.15
Nodes (5): _from_doc(), ModelPricing, Rates, _rates(), test_the_price_file_example_in_the_doc_loads_and_replaces_the_built_in_table()

### Community 258 - "logged_in_driver"
Cohesion: 0.16
Nodes (7): Cdp, Context, logged_in_driver(), _new_page(), _noop(), test_a_failed_storage_clear_is_a_failed_login_and_replaces_the_context(), test_a_successful_login_clears_storage_of_every_other_origin_before_the_lock_lifts()

### Community 259 - "HangingBeatQueue"
Cohesion: 0.12
Nodes (7): HangingBeatQueue, test_a_handler_that_finishes_after_a_heartbeat_timeout_is_not_completed(), test_a_handler_that_swallows_the_shutdown_cancel_is_never_completed(), test_a_hung_heartbeat_does_not_delay_a_job_that_finishes_in_time(), quick(), stubborn(), test_worker_shutdown_with_a_hung_heartbeat_stops_cleanly()

### Community 260 - "test_settings_docs.py"
Cohesion: 0.22
Nodes (13): configuration_rows(), documented_names(), env_name(), example_blocks(), secret_names(), setting_names(), test_env_example_assigns_a_short_list_of_settings_once_each(), test_env_example_offers_the_optional_settings_commented_out() (+5 more)

### Community 261 - "Operations runbook: local commands and troubleshooting"
Cohesion: 0.12
Nodes (16): 1. Daily commands, 3. How to read a failed issue, 4. Issue attachments: skipped files and attachment failures, 5. Why the draft PR line can be empty in `run-issue`, 6. Workspace limits and the workspace reaper, 7. Agent loop: repair cycles, budgets and retries, 8. Review revisions (`/revise`, ADR-022), Commit identity (+8 more)

### Community 262 - "linux-sandbox-acceptance.yml"
Cohesion: 0.12
Nodes (15): runs-on, timeout-minutes, concurrency, cancel-in-progress, group, defaults, run, jobs (+7 more)

### Community 263 - "execution/browser/__init__.py"
Cohesion: 0.16
Nodes (6): test_ordinary_paths_are_not_state_changing(), test_state_changing_paths_are_recognised_after_percent_decoding(), test_the_small_png_chunks_have_fixed_sizes_so_nothing_hides_in_them(), make(), test_a_hostile_value_stays_one_argument(), test_deny_additions_become_flag_value_pairs()

### Community 264 - "reap_orphans"
Cohesion: 0.17
Nodes (6): _docker(), _labels(), reap_orphans(), dead(), _remove(), _ro_mount()

### Community 265 - "test_a_dead_hook_gets_the_code_and_a_failing_one_is_listed_again"
Cohesion: 0.15
Nodes (10): test_a_dead_hook_gets_the_code_and_a_failing_one_is_listed_again(), refused(), test_a_failing_on_dead_hook_never_escapes(), refused(), test_a_job_that_ends_dead_runs_its_kind_on_dead_hook_once(), on_dead(), refused(), test_a_refusal_the_store_did_not_record_as_dead_runs_no_hook() (+2 more)

### Community 266 - "test_command_policy.py"
Cohesion: 0.26
Nodes (13): check(), test_allowed_commands(), test_bad_cwd(), test_cross_family_executables_are_rejected(), test_cwd_ok(), test_denied_commands(), test_empty_argv(), test_environment_is_allow_listed() (+5 more)

### Community 267 - "steps"
Cohesion: 0.13
Nodes (15): steps, IMAGE_PIN_SOURCE, REQUIRE_DOCKER, env, if, name, run, uses (+7 more)

### Community 268 - "test_worker_crash_dynamo.py"
Cohesion: 0.20
Nodes (7): _system_random(), _job_id(), make(), test_a_sigkilled_worker_job_is_reclaimed_once_after_its_lease(), test_randomised_kill_and_restart_loses_no_job_and_never_runs_one_twice_at_once(), worker(), Tracker

### Community 269 - "esm/package.json"
Cohesion: 0.15
Nodes (11): yocto-queue, ms, q, dependencies, ms@2.1.3, yocto-queue@1.1.1, ms, name (+3 more)

### Community 270 - "test_boundaries.py"
Cohesion: 0.22
Nodes (9): imports(), test_the_agent_package_sees_the_browser_only_through_the_port_and_the_url_rules(), test_the_browser_package_is_confined_to_the_worker_and_the_container(), test_the_code_sandbox_and_the_dependency_proxy_do_not_know_about_the_browser(), test_the_proxy_script_starts_with_only_the_two_mounted_files(), test_the_pure_modules_use_only_the_standard_library(), test_the_runner_starts_with_only_the_two_mounted_files(), test_the_webhook_path_and_the_agent_package_do_not_import_browser_code() (+1 more)

### Community 271 - "test_plan_test_paths.py"
Cohesion: 0.25
Nodes (8): _plan(), _scope(), test_kan57_shape_passes_plan_scope_and_completion(), test_other_layouts(), test_plan_test_path(), test_unnamed_file_and_delete_still_rejected(), test_unusable_entries_allow_nothing(), test_without_tests_there_are_no_results_to_forge_so_nothing_is_scanned()

### Community 272 - "._generate"
Cohesion: 0.15
Nodes (3): _bedrock_error(), _generate(), _generate()

### Community 273 - "Getting started: setup and run"
Cohesion: 0.14
Nodes (14): 10. Local POC demo on Floci, 1. Prerequisites, 2. Install and configure, 3. Local AWS (Floci), images and the webhook Lambda, 4. Jira webhook, 5. Choose repositories (no registration), 6. Run the worker, 7. Create an issue (+6 more)

### Community 274 - "Multi-repository issues"
Cohesion: 0.14
Nodes (14): Choosing repositories: Summary keywords, Cross-repository contracts, Declaration format, Description annotations (optional), Failure codes, Failures, retries and idempotency, Jira reporting (parent issue), Lifecycle (+6 more)

### Community 275 - "worker.py"
Cohesion: 0.16
Nodes (7): backoff_seconds(), _correlation_ids(), _LeaseLost, retry_delay_seconds(), _ShutdownCancelled, bound_log_context(), test_backoff_is_exponential_and_capped()

### Community 277 - "test_attachments_s3.py"
Cohesion: 0.24
Nodes (8): artifacts(), _blob_key(), _blobs(), _issue(), Reader, test_a_missing_or_wrong_blob_is_fetched_again_once(), test_a_second_phase_reloads_the_manifest_with_zero_downloads(), test_twins_are_stored_once_and_the_distinct_pdf_is_kept()

### Community 278 - "Advanced: the default is fine"
Cohesion: 0.15
Nodes (13): Advanced: the default is fine, Agent loop semantics, Budgets and limits, Common (all processes), GitHub, Jira REST, Lambda webhook intake, Model provider and Deep Agent (+5 more)

### Community 279 - "Code graph (Graphify)"
Cohesion: 0.15
Nodes (12): Changing the Graphify version, CI validation (opt-in), Code graph (Graphify), Commands, Limits, Merge conflicts, Normal use, Required check (administrators) (+4 more)

### Community 280 - "test_node_command_policy.py"
Cohesion: 0.31
Nodes (10): check(), test_a_script_command_cannot_use_the_network(), test_brackets_stay_refused_where_a_rule_has_no_use_for_them(), test_everything_else_is_refused(), test_framework_route_paths_are_allowed_for_the_syntax_check(), test_route_path_characters_do_not_open_the_policy(), test_the_allowed_node_commands(), test_the_kind_must_match_the_rule() (+2 more)

### Community 281 - "local/main.tf"
Cohesion: 0.27
Nodes (9): aws_dynamodb_table.local, aws_s3_bucket.artifacts, aws_sqs_queue.jobs, aws_sqs_queue.jobs_dlq, Terraform module: infra/terraform/local, local.dynamodb_tables, local.prefix, provider.aws (+1 more)

### Community 282 - "ts/package.json"
Cohesion: 0.20
Nodes (11): @types/node, typescript, devDependencies, @types/node@22.9.0, typescript@5.6.3, name, private, scripts (+3 more)

### Community 283 - "egress_proxy.py"
Cohesion: 0.30
Nodes (6): decide(), global_addresses(), handle(), log(), main(), pipe()

### Community 285 - "tests/conftest.py"
Cohesion: 0.24
Nodes (6): _isolated_cwd(), _no_real_github_or_jira(), guarded(), guarded_async(), _refuse_vendors(), settings()

### Community 286 - "test_sandbox_docker.py"
Cohesion: 0.27
Nodes (7): box(), _docker(), docker_ready(), leftovers(), start(), test_the_planning_sandbox_cannot_change_the_workspace(), test_the_sandbox_is_isolated_and_bounded()

### Community 288 - "AI Code Change Agent: High-Level Design"
Cohesion: 0.18
Nodes (11): 10. Known limitations, 11. Deferred decisions (not implemented), 12. Last verified, 1. Purpose, 2. Scope, 3. System overview, 4. System context, 5. Container and runtime architecture (+3 more)

### Community 289 - "Docker debugging"
Cohesion: 0.18
Nodes (10): AWS CLI against Floci (read-only checks), Compose: status and logs, ctop (live resource use), dive (image layers), Docker debugging, Floci web console, lazydocker (terminal UI), Sandboxes and other worker containers: safe filters (+2 more)

### Community 290 - "AI Code Change Agent"
Cohesion: 0.18
Nodes (11): AI Code Change Agent, Documentation, End-to-end flow, Features, Not built yet, Opt-in and opt-out, Pending testing, Quick start (+3 more)

### Community 291 - "transient.py"
Cohesion: 0.20
Nodes (3): _transient(), is_transient_model_error(), test_limit_codes_are_permanent()

### Community 292 - "Browser"
Cohesion: 0.18
Nodes (3): Browser, test_a_closed_guard_session_marks_the_runner_crashed(), test_the_guard_is_enabled_for_every_request_before_any_page_opens()

### Community 293 - "Node.js execution (JavaScript and TypeScript, npm only)"
Cohesion: 0.20
Nodes (10): Acceptance, Command selection (deterministic, nothing invented), Deferred and known limits, Dependencies: `npm ci --ignore-scripts`, never in the sandbox, Image (Node 24), Node.js execution (JavaScript and TypeScript, npm only), Scope, Security (+2 more)

### Community 294 - "GitHub setup (personal access token)"
Cohesion: 0.20
Nodes (10): Classic tokens, Create the token, Diagnosing GitHub permission errors, GitHub setup (personal access token), Give it to the worker, How the platform uses the token, Limitations, Live authorisation (how a repository becomes allowed) (+2 more)

### Community 295 - "images"
Cohesion: 0.20
Nodes (9): defaultDockerImage, images, architecture, creationDate, description, dockerImage, guestRuntime, imageId (+1 more)

### Community 296 - "DeliveryPublishers"
Cohesion: 0.24
Nodes (3): DeliveryPublisher, DeliveryPublishers, publishers()

### Community 297 - "cjs/package.json"
Cohesion: 0.22
Nodes (9): dependencies, ms@2.1.3, ms, main, name, private, scripts, lint (+1 more)

### Community 298 - "Architecture"
Cohesion: 0.22
Nodes (9): Architecture, Attempt states, Components, Components, Flow, Issue attachments, Multi-repository issues and research, State and persistence (+1 more)

### Community 299 - "Automated Jira-to-draft-PR pipeline"
Cohesion: 0.22
Nodes (9): Automated Jira-to-draft-PR pipeline, Automatic policy gates, Configuration (production-like), Flow, Jira reporting, LLM cost, Onboarding a repository (no registration, no redeploy), Several repositories in one issue (+1 more)

### Community 300 - "Jira webhook setup"
Cohesion: 0.22
Nodes (9): Jira webhook setup, Local POC demo on Floci, Reporting (optional), Repository declaration in the Summary, Request contract, Responses and duplicate behaviour, Review revisions (`/revise`), Task option: Add tests (optional) (+1 more)

### Community 301 - "scripts/package.json"
Cohesion: 0.28
Nodes (8): bufferutil, esbuild, dependencies, bufferutil@4.0.8, esbuild@0.24.0, name, private, version

### Community 302 - "compilerOptions"
Cohesion: 0.22
Nodes (8): compilerOptions, module, noEmit, skipLibCheck, strict, target, types, include

### Community 303 - "Deploy ACCA"
Cohesion: 0.25
Nodes (8): 1. Test the whole stack locally on Floci, 2. What you need for AWS, 3. Apply, 4. Set the secrets, 5. Check, 6. Update and destroy, A real run on the local instance (optional; calls Jira, GitHub and a paid model), Deploy ACCA

### Community 304 - "LLM API usage and cost tracking"
Cohesion: 0.25
Nodes (8): Bedrock (staging and production), Bedrock through Floci (local only): provider `bedrock-floci`, Limitations, LLM API usage and cost tracking, Pricing, Provider and model, Reports, Verified run: KAN-7, 2026-11-25

### Community 305 - "How the project works (end to end)"
Cohesion: 0.25
Nodes (8): Components, How the project works (end to end), Local run from a fresh clone, Multi-repository issue, Optional: investigate a website the issue names, Safety in one place, Single-repository issue, Where to go next

### Community 307 - "build_attachment_collector"
Cohesion: 0.39
Nodes (5): build_attachment_collector(), _settings(), test_an_unknown_allowed_type_is_a_configuration_error(), test_disabled_or_without_jira_rest_there_is_no_collector(), test_limits_come_from_settings_and_never_exceed_the_artifact_limit()

### Community 310 - "Dynamic dependency provisioning"
Cohesion: 0.29
Nodes (7): Container lifecycle, Dynamic dependency provisioning, Failure codes, Flow, Supply chain, When it runs, Workspace cleanup is a different mechanism

### Community 311 - "sitecustomize.py"
Cohesion: 0.33
Nodes (3): _exact(), wrapper(), _has_exact_case()

### Community 313 - "secret_variants"
Cohesion: 0.29
Nodes (5): secret_variants(), test_a_long_encoded_form_cut_at_the_limit_leaves_no_prefix(), test_a_malformed_request_url_is_aborted(), test_console_text_is_kept_long_enough_to_scrub_a_long_encoded_form(), test_the_runner_scrubs_each_encoded_form_from_output()

### Community 315 - "AGENTS.md"
Cohesion: 0.33
Nodes (5): Architecture (fixed), Browser targets, Code graph, Engineering, Security invariants

### Community 316 - "AWS deployment readiness"
Cohesion: 0.33
Nodes (6): 1. What is proven locally, 2. Service-to-component map, 3. What a real deployment still needs (needs approval), 4. Floci gaps to remember, AWS deployment readiness, Cost (summary)

### Community 317 - "floci"
Cohesion: 0.33
Nodes (5): FLOCI_SERVICES_EC2_IMAGE_CATALOG_PATH, environment, volumes, services, floci

### Community 318 - "test_check_image_present_reads_the_result_protocol_label"
Cohesion: 0.40
Nodes (3): test_check_image_present_never_pulls(), fake_run(), test_check_image_present_reads_the_result_protocol_label()

### Community 319 - "ADR-012: LLM usage and cost ledger"
Cohesion: 0.40
Nodes (4): ADR-012: LLM usage and cost ledger, Consequences, Context, Decision

### Community 320 - "ADR-014: Floci as the local AWS emulator"
Cohesion: 0.40
Nodes (5): ADR-014: Floci as the local AWS emulator, Consequences, Context, Decision, Rejected alternatives

### Community 321 - "ADR-015: DynamoDB, SQS and S3 as the application's persistence"
Cohesion: 0.40
Nodes (5): ADR-015: DynamoDB, SQS and S3 as the application's persistence, Bedrock through Floci: canary (2026-11-27, owner-approved), Consequences, Context, Rejected alternatives

### Community 322 - "ADR-017: Jira Story attachments as multimodal agent input"
Cohesion: 0.40
Nodes (5): ADR-017: Jira Story attachments as multimodal agent input, Alternatives rejected, Consequences, Context, Decision

### Community 323 - "test_a_failed_refresh_never_shrinks_the_known_host_addresses"
Cohesion: 0.40
Nodes (3): test_a_failed_refresh_never_shrinks_the_known_host_addresses(), test_host_addresses_are_looked_up_once_per_refresh_and_kept(), fake()

### Community 324 - "reference_sources.yaml"
Cohesion: 0.50
Nodes (3): allowed_hosts, secondary_hosts, version

### Community 325 - "Architecture documentation"
Cohesion: 0.50
Nodes (4): Architecture documentation, Diagrams, Last verified, Regenerating the diagrams

### Community 326 - "ADR-018: Host-bound browser credentials, a single login POST, screenshots the model can see, browser evidence"
Cohesion: 0.50
Nodes (4): ADR-018: Host-bound browser credentials, a single login POST, screenshots the model can see, browser evidence, Consequences, Context, Decision

### Community 327 - "ADR-024: Platform-owned test result capture"
Cohesion: 0.50
Nodes (4): ADR-024: Platform-owned test result capture, Consequences, Context, Threat model and what stays open

### Community 328 - "_in_monitor_thread"
Cohesion: 0.67
Nodes (3): _in_monitor_thread(), body(), settle()

### Community 330 - "ADR-013: Multi-repository Stories by parent/child fan-out"
Cohesion: 0.67
Nodes (3): ADR-013: Multi-repository Stories by parent/child fan-out, Decision, Rejected alternatives

## Knowledge Gaps
- **8 isolated node(s):** `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_DEFAULT_REGION`, `AWS_REGION`, `AWS_CONFIG_FILE` (+3 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 4227 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **81 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Settings` connect `Settings` to `stores.py`, `test_settings_docs.py`, `test_run_issue.py`, `pathlib`, `composition.py`, `test_coding_agent.py`, `Outcome`, `test_checkpointer_dynamo.py`, `run`, `DestinationPolicy`, `typing`, `orchestration/intake.py`, `lambda_handler.py`, `uuid`, `tests/conftest.py`, `Rejection`, `unit/test_composition.py`, `test_portable_paths.py`, `GitHub setup (personal access token)`, `safety.py`, `main.py`, `test_resolver_tls.py`, `test_lambda_handler.py`, `pipeline.py`, `subprocess`, `test_image_identity.py`, `test_aws_terraform.py`, `test_browser_release.py`, `build_attachment_collector`, `ArtifactKind`, `test_settings.py`, `AwsClients`, `test_browser_e2e_offline.py`, `test_operations.py`, `world.py`, `test_release_enforcement.py`, `test_errors.py`, `test_agent_integration.py`, `test_model_fallback.py`, `dynamo.py`, `operations.py`, `GateStatus`, `AI Code Change Agent: Low-Level Design`, `test_node_image.py`, `test_a_multi_repository_story_in_manual_mode_completes_its_parent_once`, `test_review_revisions_have_one_bounded_setting`, `test_execution_adapters.py`, `test_pipeline.py`, `test_llm_provider.py`, `destinations.py`, `test_table_schema.py`, `test_checkpointer.py`, `test_jira_webhook_simulator.py`, `test_publisher_revision.py`, `test_webhook_ingress_policy.py`, `GitHubTokenAuth`, `test_branch_format.py`, `test_composition_floci.py`, `env_contract.py`, `test_slice4_config.py`, `test_private_policy.py`, `test_reference_hosts.py`, `test_pipeline_floci.py`?**
  _High betweenness centrality (0.024) - this node is a cross-community bridge._
- **Are the 196 inferred relationships involving `Settings` (e.g. with `2.3 Configuration loading` and `Configuration (environment contract)`) actually correct?**
  _`Settings` has 196 INFERRED edges - model-reasoned connections that need verification._
- **What connects `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_DEFAULT_REGION` to the rest of the system?**
  _8 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `DependencyPolicyError` be split into smaller, more focused modules?**
  _Cohesion score 0.029381965552178316 - nodes in this community are weakly interconnected._
- **Why does `DockerWorkspaceRuntime` connect `DockerWorkspaceRuntime` to `DependencyPolicyError`, `validation/test_runner.py`, `CheckKind`, `composition.py`, `test_coding_agent.py`, `CheckStatus`, `test_workspace_limits.py`, `FileChange`, `fs.py`, `queue.py`, `test_workspace_reaper.py`, `BaselineError`, `ChangeOp`, `WorkspaceHandle`, `test_sandbox_docker.py`, `workspaces/models.py`, `collections_abc`, `ListBaseline`, `sandbox.py`, `AttemptStatus`, `runtime.py`, `os`, `test_workspace_limits_docker.py`, `test_node_checks_docker.py`, `test_linux_sandbox_acceptance.py`, `node_checks.py`?**
  _High betweenness centrality (0.017) - this node is a cross-community bridge._
- **Are the 16 inferred relationships involving `Table` (e.g. with `DynamoChangeUnitOfWork` and `DynamoJiraReportStore`) actually correct?**
  _`Table` has 16 INFERRED edges - model-reasoned connections that need verification._
- **Should `validation/test_runner.py` be split into smaller, more focused modules?**
  _Cohesion score 0.02167482079872568 - nodes in this community are weakly interconnected._