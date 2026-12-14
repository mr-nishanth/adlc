# Graph Report - ai-code-change-agent

## Corpus Check
- 721 files · ~680,473 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 23 file(s) not represented in the graph (top: (none) 12, .tftpl 3, .example 2)

## Summary
- 15177 nodes · 51301 edges · 401 communities (312 shown, 89 thin omitted)
- Extraction: 84% EXTRACTED · 16% INFERRED · 0% AMBIGUOUS · INFERRED: 8341 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- steps.py
- typing
- validation/schemas.py
- test_multirepo.py
- workspaces/models.py
- json
- test_coding_agent.py
- CommentJira
- test_workspace_limits.py
- change_store.py
- CodeChangeService
- Job
- test_run_issue.py
- DependencyPolicyError
- orchestration/intake.py
- ValidationReport
- CheckStatus
- deploy_webhook_lambda_floci.py
- fs.py
- ArtifactKind
- make_rig
- test_outcome_classification.py
- BaselineError
- Worker
- FileChange
- publish_rig
- Decision
- re
- test_agent_tools.py
- workflow.py
- Outcome
- Table
- ParentStatus
- test_dependency_preparer.py
- agent.py
- ProcessResult
- test_lambda_handler.py
- hashlib
- usage_store.py
- command_policy.py
- test_result_capture.py
- GitHubTokenAuth
- publisher.py
- inventory.py
- test_linux_sandbox_acceptance_script.py
- RepositoryTarget
- DynamoSqsJobQueue
- worker_app
- RepositorySelectionError
- test_session.py
- PlaywrightDriver
- MemoryChanges
- test_credentials.py
- receive.py
- Coordinator
- ReferenceRefusedError
- subprocess
- ReviseHandler
- test_dependency_inventory.py
- test_token_estimate.py
- httpx
- DockerWorkspaceRuntime
- github/http.py
- keys.py
- ArtifactService
- ArtifactScope
- test_revision_slots.py
- test_operations.py
- os
- browser/test_evidence.py
- JiraIssue
- test_baseline_reader.py
- BrowserEvidenceContext
- test_browser_e2e_local.py
- run_launcher
- test_slice5_security_fixes.py
- targets.py
- test_workspace_reaper.py
- ListBaseline
- BrowserSession
- test_source_coverage.py
- workspaces/errors.py
- AttemptStatus
- collector.py
- release_manifest.py
- node_project.py
- browser_tools.py
- run_issue.py
- test_login_adapter.py
- test_makefile.py
- test_publisher_revision.py
- Settings
- transactions.py
- pytest
- test_linux_sandbox_acceptance.py
- dependencies/policy.py
- delivered
- test_browser_e2e_offline.py
- test_review_fixes.py
- MetadataVerifier
- operations.py
- lambda_handler.py
- test_dead_jobs.py
- dynamodb/errors.py
- test_lambda_package.py
- CommandRecord
- attachments.py
- test_revision_dynamo.py
- jira/errors.py
- test_reference_search.py
- test_node_image.py
- test_receive_webhook.py
- usage.py
- test_jira_webhook_simulator.py
- test_llm_provider.py
- make_client
- test_architecture.py
- test_result_capture_fix_wave2.py
- uuid
- test_dependency_selection.py
- source_coverage.py
- env_contract.py
- test_queue_stubbed.py
- cli/mappings.py
- Rejection
- test_story_and_reporting.py
- test_intake_resolution.py
- aws_lambda_function.webhook
- prompts.py
- test_stored_target.py
- test_slice4_config.py
- test_execution_image.py
- .build
- with
- with
- with
- Rig
- GateStatus
- mapper.py
- test_change_store_dynamo.py
- FakeDriver
- test_aws_clients.py
- DestinationPolicy
- DependencyFailureCode
- graph.py
- FakeGitHub
- pipeline.py
- test_proxy_ready_gate.py
- test_login_runner.py
- test_scrubbing_variants.py
- test_checkpoint_expiry.py
- test_portable_paths.py
- test_proxy.py
- safety.py
- test_pytest_env.py
- TaskOptions
- test_image_identity.py
- test_preflight.py
- test_resolver_tls_docker.py
- test_delivery_and_report_retry.py
- aws_local_test.py
- json_response
- test_reference_hosts.py
- ArtifactStore
- test_release_enforcement.py
- argparse
- PriceTable
- test_resolver_tls.py
- test_settings.py
- test_execution_release_candidate.py
- test_docker_workspace.py
- ResolverEgress
- test_browser_release.py
- s3.py
- FakeContext
- test_costs.py
- test_graphify_hook.py
- JobFailedError
- test_aws_terraform.py
- costs/report.py
- test_workflow_browser.py
- test_blocked_validation.py
- test_model_fallback.py
- test_checkpointer_dynamo.py
- Result
- execution_references.py
- test_env_scripts.py
- graphify-validation.yml
- aws/outputs.tf
- test_local_status.py
- configuration.py
- test_revision_webhook.py
- ConfigurationError
- linux-sandbox-acceptance.yml
- test_node_dependency_toolchain.py
- search_docs
- environment
- BrowserProxy
- test_delivery_evidence.py
- test_errors.py
- test_floci_bootstrap_resources.py
- live_repos.py
- test_repair_cycles.py
- test_change_retry.py
- safe_prose
- _SafeRepoReader
- test_teardown_shield.py
- acceptance/report.py
- _env.sh
- decide
- test_pipeline.py
- issues.py
- jira_report_store.py
- test_verify_cli.py
- aws_instance.worker
- test_result_capture_runtime.py
- aws/variables.tf
- test_metadata_verifier_tls.py
- test_node_image_docker.py
- test_webhook_ingress_policy.py
- test_workspace_limits_docker.py
- test_execution_references.py
- support/revisions.py
- DynamoDB data model, job model and checkpointer
- Local end-to-end run: one real Jira issue, one command
- test_checkpointer.py
- to_rich_text
- world.py
- test_bedrock_proxy.py
- test_jira_attachments.py
- test_workspace_reaper_dynamo.py
- test_a_rate_limited_repository_check_reschedules_the_intake_and_succeeds_once
- test_private_policy.py
- check_execution_image.py
- test_a_multi_repository_story_in_manual_mode_completes_its_parent_once
- canonical_host
- BrowserPort
- CostReporter
- RepositoryAccessError
- test_pipeline_floci.py
- test_the_whole_pipeline_survives_a_crash_a_lost_message_and_a_large_checkpoint
- test_browser_login_redirect_docker.py
- test_webhook_items.py
- ADR-010: Dynamic dependency provisioning by trusted infrastructure
- floci
- test_node_dependency_preparer.py
- test_e2e_support.py
- test_settings_docs.py
- Operations runbook: local commands and troubleshooting
- test_command_policy.py
- build_cost_reporter
- S2138: dynamic browser access (architecture)
- esm/package.json
- reaper.py
- test_report_attachment_section.py
- test_node_lock.py
- AI Code Change Agent: High-Level Design
- Getting started: setup and run
- Multi-repository issues
- Duplex
- Advanced: the default is fine
- Code graph (Graphify)
- redact_sensitive
- DeliveryOutcomeUnknownError
- local/main.tf
- ts/package.json
- main
- adf.py
- tests/conftest.py
- Tally
- ScriptedSteps
- AI Code Change Agent
- PythonContainerToolchain
- test_classic_tokens.py
- Docker debugging
- Node.js execution (JavaScript and TypeScript, npm only)
- GitHub setup (personal access token)
- images
- scripts/__init__.py
- cjs/package.json
- TraceRecorder
- Automated Jira-to-draft-PR pipeline
- Jira webhook setup
- scripts/package.json
- docker/__init__.py
- compilerOptions
- test_workflow_attachments.py
- docker_run
- Architecture
- Deploy ACCA
- Dynamic dependency provisioning
- How the project works (end to end)
- Python execution and documentation research
- ._start
- NodeContainerToolchain
- MultiHub
- _Port
- test_launcher_v4.py
- AGENTS.md
- inventory_summary
- Log
- Handler
- 11. State machines
- AWS deployment readiness
- floci
- Rates
- main
- _size
- test_session_deny_args.py
- ADR-012: LLM usage and cost ledger
- ADR-014: Floci as the local AWS emulator
- ADR-015: DynamoDB, SQS and S3 as the application's persistence
- ADR-016: Native Lambda webhook ingress behind an API Gateway HTTP API
- ADR-017: Jira Story attachments as multimodal agent input
- ADR-021: Owner-scoped credentials and Jira-field-authoritative repository selection
- ADR-023: The Jira Summary's keywords select repositories through a mapping table
- test_a_failed_refresh_never_shrinks_the_known_host_addresses
- test_destination_ranges.py
- reference_sources.yaml
- CheckpointExpiredError
- Architecture documentation
- ADR-018: Host-bound browser credentials, a single login POST, screenshots the model can see, browser evidence
- ADR-019: Live PAT repository resolution
- ADR-020: Repository registry removed
- ADR-022: Same-PR review revisions triggered by a Jira comment
- ADR-024: Platform-owned test result capture
- Resolver
- _in_monitor_thread
- Tracker
- ADR-013: Multi-repository Stories by parent/child fan-out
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
3. `FileChange` - 201 edges
4. `DependencyPolicyError` - 195 edges
5. `ArtifactScope` - 181 edges
6. `CheckStatus` - 162 edges
7. `CodeChangeAttempt` - 153 edges
8. `CodeChangeSteps` - 150 edges
9. `make_rig()` - 145 edges
10. `ChangeOp` - 133 edges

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

## Communities (401 total, 89 thin omitted)

### Community 0 - "steps.py"
Cohesion: 0.02
Nodes (75): Future worker deployment (proposed, not implemented), 6.2 Steps (`orchestration/steps.py`), 7.5 Dependency provisioning and egress proxy, MultiRepoBrief, load_verified(), sha256_hex(), store_model(), StoredArtifact (+67 more)

### Community 1 - "typing"
Cohesion: 0.03
Nodes (24): _utc_now(), _reap_browser_orphans(), get_logger(), host_allowed(), normalize_host(), url_refusal(), ErrorCode, main() (+16 more)

### Community 2 - "validation/schemas.py"
Cohesion: 0.03
Nodes (83): 7.4.5 Platform test result capture, 7.8 Execution adapters, CommandBlockedError, ApprovedCommand, CommandStatus, authorise_command(), CommandKind, CommandPolicy (+75 more)

### Community 3 - "test_multirepo.py"
Cohesion: 0.04
Nodes (96): ChildStatus, ReportState, CommentResult, declare(), artifact_service(), AttemptChanges, begin(), by_key() (+88 more)

### Community 4 - "workspaces/models.py"
Cohesion: 0.03
Nodes (46): ChangeLimits, CleanupResult, CommandResult, ResultCapture, TreeEntry, TreeManifest, WorkspaceHandle, WorkspaceSpec (+38 more)

### Community 5 - "json"
Cohesion: 0.03
Nodes (62): _empty_bucket(), pytest_collection_modifyitems(), resources(), Resources, _docker(), docker_ready(), pytest_collection_modifyitems(), acli() (+54 more)

### Community 6 - "test_coding_agent.py"
Cohesion: 0.05
Nodes (75): Revision slots (2026-12-08), Review revisions (ADR-022), main(), AgentRunError, CodingAgent, CodingAgentConfig, StoryAttachment, transient_cause() (+67 more)

### Community 7 - "CommentJira"
Cohesion: 0.03
Nodes (44): _final(), 5.7 Dead hooks and maintenance, DurableJiraReporter, JiraReportStore, marker(), _Missing, report_text(), ReportClaim (+36 more)

### Community 8 - "test_workspace_limits.py"
Cohesion: 0.03
Nodes (60): WorkspaceDiskSpaceLowError, WorkspaceFileCountError, WorkspaceLimitError, ContainerLimits, evaluate(), _key(), LimitBreach, measure() (+52 more)

### Community 9 - "change_store.py"
Cohesion: 0.04
Nodes (38): AttemptListing, ChangeStore, ChangeConflictError, ConcurrentModificationError, Approval, CodeChangeRequest, _approval(), _attempt() (+30 more)

### Community 10 - "CodeChangeService"
Cohesion: 0.04
Nodes (34): 5.1 Unit of work, open_change_service(), ChangeUnitOfWork, CodeChangeService, story_text(), retry_concurrent(), actor_allowed(), _approval_payload() (+26 more)

### Community 11 - "Job"
Cohesion: 0.04
Nodes (59): Job, BeatScriptQueue, _dead(), FlakyQueue, HangingBeatQueue, job(), MemoryQueue, _ok() (+51 more)

### Community 12 - "test_run_issue.py"
Cohesion: 0.05
Nodes (71): attachment_preview(), check_environment(), gh_check(), issue_status(), main(), preflight(), test_run_issue_preflight_prints_the_live_fix_without_registering(), _adf() (+63 more)

### Community 13 - "DependencyPolicyError"
Cohesion: 0.04
Nodes (65): _agreeing(), _apply_constraints(), CategorizedDependencies, _check_lock_source(), _discover(), _evaluate_marker(), _has_runtime_requirements(), _is_manifest_pyproject() (+57 more)

### Community 14 - "orchestration/intake.py"
Cohesion: 0.04
Nodes (40): JiraIssueReader, MultiRepoBlockedError, ReportRetryableError, ResolutionRetryableError, wrapper(), retry_delay(), RetryingService, ActiveAttemptError (+32 more)

### Community 15 - "ValidationReport"
Cohesion: 0.04
Nodes (69): 7.4.3 Repair eligibility and routing, 7.4.4 Jira wording, 7.4.7 Tests are opt-in, find_secrets(), redact_text(), SecretFinding, storable_text(), build_pull_request() (+61 more)

### Community 16 - "CheckStatus"
Cohesion: 0.08
Nodes (84): CheckStatus, FakeRunner, _answer(), test_a_base_run_without_a_verdict_is_blocked_never_passed_or_failed(), test_a_base_tree_that_cannot_be_restored_is_blocked(), broken(), test_a_green_script_never_runs_on_the_base(), test_a_reset_that_leaves_the_tree_different_from_the_base_is_blocked_not_run() (+76 more)

### Community 17 - "deploy_webhook_lambda_floci.py"
Cohesion: 0.04
Nodes (59): post(), _code(), delete(), deploy(), DeployError, Deployment, _ensure_api(), _ensure_function() (+51 more)

### Community 18 - "fs.py"
Cohesion: 0.03
Nodes (38): UnsupportedEntryError, _bundled_plugins(), _pytest11(), _repository_mentions(), DockerSandbox, _run_capped(), sandbox_run_argv(), SandboxLimits (+30 more)

### Community 19 - "ArtifactKind"
Cohesion: 0.04
Nodes (43): Components, Decision, ArtifactError, ArtifactIntegrityError, ArtifactNotFoundError, ArtifactRedactionError, ArtifactSecretError, ArtifactStorageError (+35 more)

### Community 20 - "make_rig"
Cohesion: 0.06
Nodes (66): python_profile(), FakeReporter, make_rig(), _container(), durable(), FakePreparer, jira_reports(), kinds() (+58 more)

### Community 21 - "test_outcome_classification.py"
Cohesion: 0.06
Nodes (83): _changed(), change_limits(), changeset_present(), sha(), make_runtime(), _artifacts(), classify_captured(), classify_run() (+75 more)

### Community 22 - "BaselineError"
Cohesion: 0.05
Nodes (35): BaselineReaders, ProviderRepository, RepositoryBaselineReader, VerifiedBaseline, BaselineError, BaselineFile, BaselineSource, TargetBaselineProvider (+27 more)

### Community 23 - "Worker"
Cohesion: 0.04
Nodes (28): 8.1 State machine, 8.3 Outbox evaluated, 8.4 Duplicate safety, 8.6 Jira reports (durable reporting), 8. Job model: DynamoDB state, SQS delivery, transactional outbox, claimed(), current_claim(), JobClaim (+20 more)

### Community 24 - "FileChange"
Cohesion: 0.07
Nodes (73): Platform test result capture (ADR-024), ChangeOp, FileChange, changeset(), _changed(), _docker(), docker_ready(), _left() (+65 more)

### Community 25 - "publish_rig"
Cohesion: 0.05
Nodes (72): branch_name(), checked_branch_format(), _fill(), is_delivery_branch(), _valid_ref(), valid_default_branch(), Fault, publish_rig() (+64 more)

### Community 26 - "Decision"
Cohesion: 0.06
Nodes (67): blocking_reason(), CheckKind, Decision, cmd(), report(), test_a_possible_secret_in_a_detail_is_withheld(), test_failed_blocked_and_skipped_results_have_distinct_labels(), test_nothing_that_did_not_pass_means_no_detail() (+59 more)

### Community 27 - "re"
Cohesion: 0.03
Nodes (55): _fixed_point(), _key_names(), _query_changes_state(), _query_pairs(), _words(), _release(), test_compose_pins_the_console_to_loopback(), _steps() (+47 more)

### Community 28 - "test_agent_tools.py"
Cohesion: 0.06
Nodes (71): FakePort, good_capture(), make(), make_open(), run(), test_a_click_that_leaves_the_story_site_blocks_reading_until_reopened(), test_a_failed_login_is_reported_and_attempts_are_limited(), test_a_failed_navigation_leaves_the_page_untrusted() (+63 more)

### Community 29 - "workflow.py"
Cohesion: 0.04
Nodes (34): 4.7 Checkpoints and S3 offload, 9.4 Configuration (approved), Compatibility test, AgentRunUsage, StoryContext, ImplementationPlan, ImplementationReport, PlannedChange (+26 more)

### Community 30 - "Outcome"
Cohesion: 0.06
Nodes (51): revision_id_for(), DeliveryIdReused, Outcome, PersistenceError, ProcessingStatus, ReceivedDelivery, _comment_taken(), _CommentTaken (+43 more)

### Community 31 - "Table"
Cohesion: 0.06
Nodes (63): JobStatus, _system_random(), Table, calls(), count_calls(), item(), test_100_items_commit_and_the_101st_is_refused_before_any_call(), test_a_token_replay_applies_once() (+55 more)

### Community 32 - "ParentStatus"
Cohesion: 0.07
Nodes (41): ParentStatus, ReportClaim, decode_decimal(), decode_enum(), decode_int(), decode_json(), decode_uuid(), encode_json() (+33 more)

### Community 33 - "test_dependency_preparer.py"
Cohesion: 0.06
Nodes (57): WheelVerification, PublishedVerifier, StaticEgress, test_every_dependency_container_shares_the_limits_including_the_ca_reader(), test_resolver_and_installer_carry_cpu_nofile_and_fsize_limits(), test_the_dependency_containers_run_by_the_image_id_they_were_keyed_under(), test_the_installer_may_write_files_larger_than_the_wheel_download_cap(), value_after() (+49 more)

### Community 34 - "agent.py"
Cohesion: 0.03
Nodes (27): _is_bad_request(), _is_request_too_large(), _part_size(), request_bytes(), request_size(), task_message(), _without(), StoryAttachmentNote (+19 more)

### Community 35 - "ProcessResult"
Cohesion: 0.06
Nodes (67): ProcessResult, captured(), answer(), honest_response(), _launcher(), launcher_module(), payload(), flood() (+59 more)

### Community 36 - "test_lambda_handler.py"
Cohesion: 0.08
Nodes (68): reset(), http_api_event(), post(), body_bytes(), headers(), payload(), InMemoryWebhookRepository, call() (+60 more)

### Community 37 - "hashlib"
Cohesion: 0.05
Nodes (17): DependencyBundle, LockedPackage, NodeProjectFiles, _reap_dependency_orphans(), corporate_ca_certificates(), DockerDependencyPreparer, _freeze(), _remove() (+9 more)

### Community 38 - "usage_store.py"
Cohesion: 0.05
Nodes (48): CostRow, LlmCallRecord, AttemptPointers, request_item(), encode_decimal(), _AlreadyRecorded, _AttemptInfo, _bool() (+40 more)

### Community 39 - "command_policy.py"
Cohesion: 0.04
Nodes (54): bad(), CommandRule, _rule(), ToolchainPolicy, Finding, CommandSpec, Indexing, Limits (+46 more)

### Community 40 - "test_result_capture.py"
Cohesion: 0.06
Nodes (68): ChangeFocus, extract_frame(), output(), _remove_frames(), _strip_partial_header(), verify_run(), focus(), frame() (+60 more)

### Community 41 - "GitHubTokenAuth"
Cohesion: 0.05
Nodes (33): _document(), _load_settings(), run_github(), _text(), _verify(), SubprocessSpawner, GitHubAuthError, GitHubTokenAuth (+25 more)

### Community 42 - "publisher.py"
Cohesion: 0.07
Nodes (28): 8. GitHub integration, DeliveryError, WorkflowError, DeliveryReceipt, DeliveryRequest, DeliveryStep, PullRequestState, tree_hash() (+20 more)

### Community 43 - "inventory.py"
Cohesion: 0.06
Nodes (24): compact_inventory(), ExcludedPath, _Facts, InventoryNotice, InventoryReader, _join(), load_ini(), _load_json() (+16 more)

### Community 44 - "test_linux_sandbox_acceptance_script.py"
Cohesion: 0.06
Nodes (58): 7.8.1 Sandbox acceptance and execution image identity, _docker(), engine_facts(), fingerprint(), genuineness_reasons(), image_identity(), main(), _options() (+50 more)

### Community 45 - "RepositoryTarget"
Cohesion: 0.05
Nodes (35): Decision, resolve_declared(), RepositoryAccess, named_reference(), plan_dependencies(), Preflight, preflight_repositories(), problem_line() (+27 more)

### Community 46 - "DynamoSqsJobQueue"
Cohesion: 0.06
Nodes (22): decode_timestamp(), encode_epoch_seconds(), encode_timestamp(), new_job(), NewJob, _code(), _Duplicate, DynamoSqsJobQueue (+14 more)

### Community 47 - "worker_app"
Cohesion: 0.04
Nodes (44): 15. Known code findings, 9. Durable Jira reporting, build_artifact_service(), build_delivery_publishers(), build_github_auth(), build_github_policy(), build_jira_reader(), build_jira_reporter() (+36 more)

### Community 48 - "RepositorySelectionError"
Cohesion: 0.05
Nodes (36): 3.2 Dedupe and enqueue (one transaction), 3.3 Intake job (`code_change.intake`), 3.4 Repository resolution (live, PAT-authorised; no model), 3. Jira intake, declarations_of(), resolve_summary(), normalise_keyword(), parse_declaration() (+28 more)

### Community 49 - "test_session.py"
Cohesion: 0.07
Nodes (60): words(), BrowserSessionError, test_a_network_listing_failure_fails_the_session_closed(), test_deeply_nested_runner_output_is_an_invalid_response_not_a_crash(), test_every_docker_network_gateway_and_the_owner_cidrs_reach_the_proxy(), test_more_than_the_inspect_chunk_of_networks_is_covered_and_a_huge_count_fails(), test_session_ids_are_96_bits_and_tmpfs_is_nodev(), test_the_session_passes_only_this_jobs_targets_to_the_proxy_container() (+52 more)

### Community 50 - "PlaywrightDriver"
Cohesion: 0.05
Nodes (15): redact(), _changes_state(), _cookie_domain_matches(), _host_of(), log(), _LoginGrant, _origin_of(), _origin_path() (+7 more)

### Community 51 - "MemoryChanges"
Cohesion: 0.08
Nodes (40): IntakeHandler, MemoryChanges, live_resolver(), RepositoryJira, FakeMappings, test_a_description_marker_never_overrides_the_single_selected_repository(), test_a_multi_repository_intake_never_reads_a_description_repository(), test_a_single_repository_the_token_cannot_see_never_starts() (+32 more)

### Community 52 - "test_credentials.py"
Cohesion: 0.09
Nodes (63): CredentialError, _host(), load_credentials(), _parse(), _ports(), _text(), code_of(), doc() (+55 more)

### Community 53 - "receive.py"
Cohesion: 0.06
Nodes (46): 3.1 Webhook verification (Lambda), adf_text(), _Comment, comment_content_sha256(), comment_event(), _CommentAuthor, CommentEvent, _CommentEvent (+38 more)

### Community 54 - "Coordinator"
Cohesion: 0.05
Nodes (15): 8.5 Dead jobs: every DEAD path runs the job kind's hook, _blocked_report(), ChildContext, Coordinator, parent_report_id(), UpstreamContract, Child, ContractDoc (+7 more)

### Community 55 - "ReferenceRefusedError"
Cohesion: 0.05
Nodes (40): ReferenceDocument, ReferenceRefusedError, address_is_public(), HttpReferenceFetcher, _resolve(), _Text, fetcher(), html_to_text() (+32 more)

### Community 56 - "subprocess"
Cohesion: 0.05
Nodes (43): docker(), main(), docker_ready(), NodeDependencyToolchain, _empty_directory(), _requirements(), _ok(), prepared() (+35 more)

### Community 57 - "ReviseHandler"
Cohesion: 0.06
Nodes (14): 6.2.1 Review revision job (`code_change.revise`, ADR-022), CommentReader, PullRequestReader, RevisionConflictError, RevisionStore, can_transition(), predecessors(), Revision (+6 more)

### Community 58 - "test_dependency_inventory.py"
Cohesion: 0.07
Nodes (65): failed_inventory(), RepositoryInventory, _scan(), scan_repository(), inventory_repository_tree(), _bytes(), _codes(), _config() (+57 more)

### Community 59 - "test_token_estimate.py"
Cohesion: 0.05
Nodes (38): count_tokens(), media_tokens(), summarization_token_counter(), gif(), jpeg(), objstm_pdf(), pdf(), png_of_size() (+30 more)

### Community 60 - "httpx"
Cohesion: 0.07
Nodes (52): GitHubRateLimitedError, pat_auth(), body(), _connect(), _no_sleep(), no_wait_policy(), resolve(), rig() (+44 more)

### Community 61 - "DockerWorkspaceRuntime"
Cohesion: 0.06
Nodes (12): 7.7 Workspace limits, meta.json and the reaper, WorkspaceRuntimeError, OwnershipReader, ReapPolicy, DockerWorkspaceRuntime, kill(), _ids(), _lexists() (+4 more)

### Community 62 - "github/http.py"
Cohesion: 0.04
Nodes (22): build_live_repository_resolver(), _Budget, classify(), gate_key(), GitHubRequestBudgetError, GitHubRequestPolicy, http_date_epoch(), _int_header() (+14 more)

### Community 63 - "keys.py"
Cohesion: 0.08
Nodes (49): encode_uuid(), DynamoJiraReportStore, _Refused, active_attempt_guard(), agent_thread(), approval(), approval_prefix(), approval_revocation() (+41 more)

### Community 64 - "ArtifactService"
Cohesion: 0.07
Nodes (43): recorded_prs(), ArtifactTooLargeError, ArtifactService, test_the_per_attempt_quota_applies_through_the_service(), artifacts(), _att(), _Broken, _collector() (+35 more)

### Community 65 - "ArtifactScope"
Cohesion: 0.07
Nodes (23): ArtifactMeta, ArtifactScope, _prefix(), S3Backdoor, FailingArtifacts, LocalFilesystemArtifactStore, _read_file(), FailingOn (+15 more)

### Community 66 - "test_revision_slots.py"
Cohesion: 0.06
Nodes (45): Ctx, before_start(), start(), _crash_naming_the_attempt(), _failing_release(), _overlapped(), _refused_start(), start_attempt() (+37 more)

### Community 67 - "test_operations.py"
Cohesion: 0.06
Nodes (32): _ExecutorCostQuery, FakeChanges, FakeQueue, FakeStores, local(), run(), _Sts, test_a_decision_wakes_the_workflow_through_the_dynamodb_job_queue() (+24 more)

### Community 68 - "os"
Cohesion: 0.05
Nodes (31): encode_frame(), _fail(), id_hash(), id_key(), ids_digest(), _inside(), main(), node_hash() (+23 more)

### Community 69 - "browser/test_evidence.py"
Cohesion: 0.07
Nodes (52): _check_pixel_stream(), _check_png(), _chunk_length_ok(), EvidenceStoreError, _one_line(), safe_page_url(), safe_title(), ScreenshotInvalidError (+44 more)

### Community 70 - "JiraIssue"
Cohesion: 0.06
Nodes (33): JiraAttachment, JiraCustomField, JiraIssue, JiraProject, JiraRichText, JiraUser, _Model, acceptance_criteria() (+25 more)

### Community 71 - "test_baseline_reader.py"
Cohesion: 0.09
Nodes (56): blob_bytes(), git(), reader_rig(), ReaderRig, add_member(), run(), copy_all(), run() (+48 more)

### Community 72 - "BrowserEvidenceContext"
Cohesion: 0.05
Nodes (27): 17. Slice 4: credentials, screenshots the model can see, browser evidence (implemented), Credential, CredentialStore, BrowserEvidenceContext, BrowserEvidenceSink, BrowserProvider, DockerBrowserProvider, LoginAttempts (+19 more)

### Community 73 - "test_browser_e2e_local.py"
Cohesion: 0.10
Nodes (43): tools(), evidence_context(), framed(), non_get(), _nothing_left_behind(), _requirements(), rig_with(), run_agent() (+35 more)

### Community 74 - "run_launcher"
Cohesion: 0.09
Nodes (53): LauncherRun, run_launcher(), frame_of(), test_a_collect_only_configuration_executes_nothing(), test_a_fabricated_summary_after_the_session_is_ignored(), test_a_hookwrapper_rewriting_reports_is_a_known_forgery(), test_a_large_output_cannot_push_the_frame_away(), test_a_test_error_is_recorded_as_error() (+45 more)

### Community 75 - "test_slice5_security_fixes.py"
Cohesion: 0.06
Nodes (45): 14. Slice 2: the browser runtime (implemented and verified on real Docker), driver(), code_of(), decide(), driver_with_context(), entry(), hop(), _LoginPage (+37 more)

### Community 76 - "targets.py"
Cohesion: 0.07
Nodes (50): StoryBrowserTarget, valid_host_name(), BrowserTarget, _canonical_target_host(), extract_targets(), _label_before(), Outcome, _rank() (+42 more)

### Community 77 - "test_workspace_reaper.py"
Cohesion: 0.08
Nodes (40): JobLease, decide(), Evidence, LeaseState, OwnerState, quarantine_removable(), ReapDecision, StoreOwnershipReader (+32 more)

### Community 78 - "ListBaseline"
Cohesion: 0.07
Nodes (47): WorkspaceStatus, baseline(), created(), ListBaseline, spec(), test_a_bundle_under_the_root_is_mounted_read_only_for_validation(), test_other_directories_are_refused(), test_the_agent_sandbox_mounts_the_bundle_read_only_and_stays_offline() (+39 more)

### Community 79 - "BrowserSession"
Cohesion: 0.10
Nodes (44): BrowserCommandError, BrowserLimits, BrowserSession, connect_via_proxy(), exec_in(), _hits(), _login(), proxy_log() (+36 more)

### Community 80 - "test_source_coverage.py"
Cohesion: 0.10
Nodes (49): runs_tests(), answer(), on_run(), run(), run(), run_cli(), coverage(), delete() (+41 more)

### Community 81 - "workspaces/errors.py"
Cohesion: 0.06
Nodes (39): 7.1 Image, 7.2 Agent sandbox (one per phase), 7.3 Workspace baseline (no git clone), 7.4 Validation, 7.6 Cleanup, 7. Docker execution, 2. Failure: `validation_failed` with `plan_scope: outside the approved plan: <test file>`, _as_list() (+31 more)

### Community 82 - "AttemptStatus"
Cohesion: 0.09
Nodes (44): AttemptStatus, FakeNodePreparer, _node_rig(), _plan(), _sandbox_commands(), test_a_check_already_red_before_the_change_ends_blocked_without_a_repair(), test_a_check_green_before_the_change_is_failed_and_repaired(), test_a_typescript_change_runs_the_typecheck_with_the_bundle_mounted_read_only() (+36 more)

### Community 83 - "collector.py"
Cohesion: 0.05
Nodes (25): ScopedArtifacts, AttachmentBundle, AttachmentCollector, AttachmentInput, AttachmentNote, _list(), model_supports_attachments(), _records() (+17 more)

### Community 84 - "release_manifest.py"
Cohesion: 0.07
Nodes (35): _node_release_manifest(), _release_manifest(), _require_release_identity(), image_label(), _ImageManifest, _load(), load_node_release_manifest(), load_release_manifest() (+27 more)

### Community 85 - "node_project.py"
Cohesion: 0.05
Nodes (27): Execution adapters (2026-12-09), Node.js adapter (2026-12-12), encode_inputs(), _names(), NodePreparer, DependencyPreparer, PythonDependencyToolchain, execution_families() (+19 more)

### Community 86 - "browser_tools.py"
Cohesion: 0.07
Nodes (41): 15. Slice 3: agent tools, Story targets and worker wiring (implemented), 7. Agent tools (smallest surface), allowed_origins(), build_browser_tools(), browser_click(), browser_console(), render(), lines() (+33 more)

### Community 87 - "run_issue.py"
Cohesion: 0.06
Nodes (40): serialize(), draft_pr_lines(), final_lines(), monitor(), Plan, RecordedPr, run(), _run() (+32 more)

### Community 88 - "test_login_adapter.py"
Cohesion: 0.10
Nodes (48): BrowserToolError, BrokenArtifacts, FakeSession, new_scope(), port_for(), sink_for(), store(), test_a_failing_store_is_not_saved_but_the_image_is_returned() (+40 more)

### Community 89 - "test_makefile.py"
Cohesion: 0.06
Nodes (37): add_acceptance_parser(), add_github_parser(), build_parser(), add_mappings_parser(), _ProcessDuplex, test_the_json_flag_is_parsed_and_strict_is_gone(), _cli(), _parsed() (+29 more)

### Community 90 - "test_publisher_revision.py"
Cohesion: 0.06
Nodes (33): DeliveryOutcome, DeliveryPublisher, DeliveryPublishers, commit_identity(), CommitIdentity, publishers(), client(), handle() (+25 more)

### Community 91 - "Settings"
Cohesion: 0.05
Nodes (11): 6.1 Approval gates, _create_checkout_storage_parent(), _local_endpoint(), repository_root(), resolve_path_setting(), Settings, _split_set(), valid_github_token() (+3 more)

### Community 92 - "transactions.py"
Cohesion: 0.07
Nodes (13): 4.4 Conditional writes, `row_version` and transactions, TransactionTooLargeError, expression_args(), _and(), DynamoUnitOfWork, _Entry, TxBuilder, _Write (+5 more)

### Community 93 - "pytest"
Cohesion: 0.08
Nodes (46): discover_repository_dependencies(), runtime_image(), discover_dependencies_from_files(), test_a_link_that_leaves_the_tree_is_still_refused(), test_a_refused_workspace_root_names_the_setting_in_the_diagnostic(), Colour, test_decimals_are_plain_strings(), test_json_documents_over_300_kb_are_refused_with_a_domain_error() (+38 more)

### Community 94 - "test_linux_sandbox_acceptance.py"
Cohesion: 0.09
Nodes (40): SubprocessRunner, workspace_root_label(), _requirements(), _docker_run(), inspect(), mounts(), networks(), _node_sandbox() (+32 more)

### Community 95 - "dependencies/policy.py"
Cohesion: 0.06
Nodes (28): normalise(), parse_request(), validate_requests(), dependency_args(), entries(), recover(), root(), run_worker() (+20 more)

### Community 96 - "delivered"
Cohesion: 0.08
Nodes (43): FakePullRequests, RecordingReporter, delivered(), paused_at_final(), test_a_blocked_revision_leaves_the_pull_request_untouched_and_spends_no_repair(), test_a_closed_or_merged_pull_request_is_refused(), test_a_comment_whose_author_differs_from_the_signed_event_is_refused(), test_a_crash_after_the_attempt_started_resumes_it_and_never_starts_another() (+35 more)

### Community 97 - "test_browser_e2e_offline.py"
Cohesion: 0.09
Nodes (35): anthropic_over_fake_http(), image_sha(), passwords(), scope_of(), status(), store(), test_a_cancellation_mid_phase_closes_the_session(), test_a_model_failure_mid_phase_closes_the_session_and_fails_the_attempt() (+27 more)

### Community 98 - "test_review_fixes.py"
Cohesion: 0.07
Nodes (41): _body_length(), parse_request(), artifacts(), big(), Captures, chunk(), crafted_png(), credential_store() (+33 more)

### Community 99 - "MetadataVerifier"
Cohesion: 0.06
Nodes (31): attested_files(), _https_fetch(), _is_tls_failure(), MetadataVerifier, published_hashes(), trust_context(), fetcher(), json_page() (+23 more)

### Community 100 - "operations.py"
Cohesion: 0.06
Nodes (23): 6.3 Approvals, _actor(), add_parsers(), _approver(), ApproverIdentityError, _changes(), _costs(), _hard_exit() (+15 more)

### Community 101 - "lambda_handler.py"
Cohesion: 0.06
Nodes (38): 10. Artifact storage, 12.1 Fields, 12.2 Cross-field rules (`core/config.py:343-453`), 12. Configuration reference, 13. CLI reference, 14. Observability, 16. Deferred items, 1.1 Package tree (+30 more)

### Community 102 - "test_dead_jobs.py"
Cohesion: 0.09
Nodes (30): AttemptRecovery, _uuid(), attempt_in(), dead(), durable_intake(), FakeChild, FakeCoordinator, FakeStore (+22 more)

### Community 103 - "dynamodb/errors.py"
Cohesion: 0.07
Nodes (13): Classified, classify(), _classify_cancellation(), _Kind, resolve_failure(), RetryPolicy, terminal_error(), transport_error() (+5 more)

### Community 104 - "test_lambda_package.py"
Cohesion: 0.08
Nodes (36): application_files(), archive_contents(), build_package(), check_no_secret_names(), collect_site_files(), _install_dependencies(), main(), module_closure() (+28 more)

### Community 105 - "CommandRecord"
Cohesion: 0.07
Nodes (33): 7.4.2 Outcomes and aggregation, 7.4.6 Source coverage, Decision, _aggregate(), commands_check(), decide(), _label(), required_tests() (+25 more)

### Community 106 - "attachments.py"
Cohesion: 0.07
Nodes (31): _note(), Budget, Candidate, check_content(), check_metadata(), context_budget_reason(), _dictionary_top_level(), estimated_tokens() (+23 more)

### Community 107 - "test_revision_dynamo.py"
Cohesion: 0.08
Nodes (33): 4.1 Tables, 4.2 Index usage, 4.3 Entities and key patterns, 4.5 Idempotency guards, 4.6 Transactional outbox, 4.8 TTL and retention, 4. Persistence, revision() (+25 more)

### Community 108 - "jira/errors.py"
Cohesion: 0.08
Nodes (20): Flow, run(), JiraAuthenticationError, JiraIntegrationError, JiraInvalidIssueReferenceError, JiraIssueNotFoundError, JiraPermissionError, JiraRateLimitError (+12 more)

### Community 109 - "test_reference_search.py"
Cohesion: 0.08
Nodes (27): Multi-repository, research and cost guards (2026-11-26), build_search_tool(), ReferenceSearcher, SearchHit, SearchResult, build_reference_tools(), AnthropicDocumentSearch, FakeMessages (+19 more)

### Community 110 - "test_node_image.py"
Cohesion: 0.08
Nodes (35): _image(), _dockerfile(), _fresh_manifest_cache(), _inspect(), _manifests(), Probe, _prod(), _s() (+27 more)

### Community 111 - "test_receive_webhook.py"
Cohesion: 0.09
Nodes (36): RejectionCode, VerificationResult, JiraCloudSignatureVerifier, sign(), make(), reject_code(), test_content_type_must_be_json(), test_delivery_id_missing_or_malformed_rejected() (+28 more)

### Community 112 - "usage.py"
Cohesion: 0.07
Nodes (20): 2.2 Worker (`worker_app`, `composition.py:517-664`), 6.6 Cost ledger and budget, Capture, Persistence and idempotency, Runaway-cost guards (any model), BudgetExceededError, BudgetGuard, extract_usage() (+12 more)

### Community 113 - "test_jira_webhook_simulator.py"
Cohesion: 0.09
Nodes (28): build_event(), check_repositories(), check_story(), describe_response(), fetch_issue(), main(), printable(), RefusedError (+20 more)

### Community 114 - "test_llm_provider.py"
Cohesion: 0.09
Nodes (33): require_worker_environment(), _build(), build_chat_model(), _floci_bedrock(), bedrock(), floci_bedrock(), s(), test_an_empty_bedrock_endpoint_means_real_bedrock() (+25 more)

### Community 115 - "make_client"
Cohesion: 0.09
Nodes (30): make_client(), _get(), test_backoff_is_capped(), test_connection_error_retried_then_unavailable(), test_logs_never_contain_secrets(), test_malformed_json(), test_non_json_content_type_rejected(), test_non_object_json_rejected() (+22 more)

### Community 116 - "test_architecture.py"
Cohesion: 0.07
Nodes (30): _imports(), test_application_depends_only_inward(), test_domain_has_no_http_or_web_imports(), test_httpx_is_a_runtime_dependency(), test_no_http_route_exposes_jira_rest(), test_no_http_write_calls_in_jira_integration(), test_the_reporter_only_adds_a_comment(), files() (+22 more)

### Community 117 - "test_result_capture_fix_wave2.py"
Cohesion: 0.11
Nodes (38): id_hashes(), _baseline(), _collect(), _extract(), _partial(), test_a_baseline_with_collection_errors_keeps_the_files_that_collected(), test_a_change_that_repairs_a_collection_error_passes(), test_a_changed_plugin_file_or_an_incomplete_plugin_list_forces_the_check() (+30 more)

### Community 118 - "uuid"
Cohesion: 0.14
Nodes (32): artifacts(), att(), collector(), issue(), limits(), manifest(), Reader, reasons() (+24 more)

### Community 119 - "test_dependency_selection.py"
Cohesion: 0.11
Nodes (42): discover(), _names(), _refused(), test_a_conflict_between_requirements_and_pyproject_groups_surfaces(), test_a_dependency_bearing_or_unparseable_setup_cfg_alone_blocks(), test_a_dev_only_requirements_file_keeps_the_pyproject_selection(), test_a_hostile_setup_cfg_line_is_parsed_in_linear_time(), test_a_huge_dotted_key_is_refused_quickly() (+34 more)

### Community 120 - "source_coverage.py"
Cohesion: 0.08
Nodes (25): _python_tree(), _ancestors(), _beside(), classify(), _computed_import(), evaluate(), Evidence, import_targets() (+17 more)

### Community 121 - "env_contract.py"
Cohesion: 0.09
Nodes (21): main(), DotenvFile, empty_is_unset_keys(), Entry, _env_name(), EnvFileError, forbidden_when_deployed(), _markers() (+13 more)

### Community 122 - "test_queue_stubbed.py"
Cohesion: 0.14
Nodes (38): serialize_item(), claimed(), _client(), condition_failed(), FixedClock, job_item(), message(), receive() (+30 more)

### Community 123 - "cli/mappings.py"
Cohesion: 0.12
Nodes (23): _default_store(), _run(), run_mappings(), build_repository_mappings(), RepositoryMapping, DynamoRepositoryMappingStore, MappingExistsError, _MappingKey (+15 more)

### Community 124 - "Rejection"
Cohesion: 0.11
Nodes (38): Rejection, _cand(), _cand(), _check(), _limits(), test_8000_pixels_per_side_is_the_inclusive_limit(), test_a_truncated_or_pointerless_pdf_is_corrupt(), test_a_zero_dimension_image_is_corrupt() (+30 more)

### Community 125 - "test_story_and_reporting.py"
Cohesion: 0.08
Nodes (20): _adf(), _adf_text(), _classify(), CommentStatus, JiraOutcomeReporter, ReportOutcome, _retry_after(), jira_reporter() (+12 more)

### Community 126 - "test_intake_resolution.py"
Cohesion: 0.11
Nodes (26): repo_state(), ScriptedAccess, mapping_item(), live_coordinator(), test_children_follow_dependencies_then_the_declared_order(), test_every_child_carries_the_target_the_live_check_authorised(), test_more_repositories_than_the_limit_are_refused_without_extra_requests(), test_one_bad_reference_fails_the_whole_story_before_any_child() (+18 more)

### Community 127 - "aws_lambda_function.webhook"
Cohesion: 0.09
Nodes (43): aws_apigatewayv2_api.webhook, aws_apigatewayv2_integration.webhook, aws_apigatewayv2_route.jira, aws_apigatewayv2_stage.default, aws_cloudwatch_log_group.function, aws_iam_role_policy.webhook, aws_iam_role_policy.webhook_secret, aws_iam_role.webhook (+35 more)

### Community 128 - "prompts.py"
Cohesion: 0.08
Nodes (35): _attachments_text(), _browser_block(), implementation_system(), implementation_task(), _multi_repo_block(), planning_system(), planning_task(), _repository_block() (+27 more)

### Community 129 - "test_stored_target.py"
Cohesion: 0.08
Nodes (25): ArtifactIntegrityError, WorkflowPreconditionError, ProfileReader, test_a_stale_builtin_profile_id_is_actionable(), test_the_builtin_profile_is_read_by_its_version_id(), test_a_permanent_agent_error_is_not_reported_as_temporary(), test_a_permanently_unreadable_failure_detail_falls_back_to_a_minimal_report(), corrupt() (+17 more)

### Community 130 - "test_slice4_config.py"
Cohesion: 0.10
Nodes (29): build_browser_provider(), settings(), test_a_deployment_that_configured_no_browser_image_starts_without_a_browser(), test_an_issue_without_a_website_never_needs_the_browser_image(), test_the_browser_is_on_by_default(), clean_environment(), settings(), test_a_credentials_file_with_wrong_permissions_stops_start_up() (+21 more)

### Community 131 - "test_execution_image.py"
Cohesion: 0.09
Nodes (28): _dockerfile(), FakeDocker, LabelledDocker, launcher_protocol(), _run(), _settings(), test_an_image_built_before_the_result_protocol_is_outdated_and_rebuilt(), test_an_image_with_the_current_protocol_is_present_and_not_rebuilt() (+20 more)

### Community 132 - ".build"
Cohesion: 0.07
Nodes (21): 6.4 The Deep Agent, 6.5 Model providers, 6.7 Tracing, 6. Agent orchestration, Failure policy, Known live-provider limits (not verified live), Multimodal Jira attachments (design), Not in scope (+13 more)

### Community 133 - "with"
Cohesion: 0.05
Nodes (45): concurrency, cancel-in-progress, group, defaults, run, BUILDX_NO_DEFAULT_ATTESTATIONS, GITHUB_TOKEN, IMAGE_PIN_SOURCE (+37 more)

### Community 134 - "with"
Cohesion: 0.05
Nodes (45): concurrency, cancel-in-progress, group, defaults, run, BUILDX_NO_DEFAULT_ATTESTATIONS, GITHUB_TOKEN, IMAGE_PIN_SOURCE (+37 more)

### Community 135 - "with"
Cohesion: 0.05
Nodes (45): concurrency, cancel-in-progress, group, defaults, run, BUILDX_NO_DEFAULT_ATTESTATIONS, GITHUB_TOKEN, IMAGE_PIN_SOURCE (+37 more)

### Community 136 - "Rig"
Cohesion: 0.11
Nodes (31): Rig, agent_error(), anthropic_status(), at_deliver_github_read(), at_implement_model(), at_implement_store(), at_plan_jira(), at_plan_model() (+23 more)

### Community 137 - "GateStatus"
Cohesion: 0.13
Nodes (28): _junit(), _terraform(), GateResult, GateSpec, GateStatus, blocked(), Case, _file_of() (+20 more)

### Community 138 - "mapper.py"
Cohesion: 0.11
Nodes (33): JiraComment, _custom_field(), _internal_note(), _is_option(), map_attachments(), map_comment(), map_issue(), map_project() (+25 more)

### Community 139 - "test_change_store_dynamo.py"
Cohesion: 0.11
Nodes (30): DynamoChangeUnitOfWork, attempt_at_plan_approval(), calls(), collection(), seed_request(), service(), StepClock, test_a_base_commit_change_is_refused() (+22 more)

### Community 140 - "FakeDriver"
Cohesion: 0.14
Nodes (26): FakeDriver, one(), req(), run(), test_bad_arguments(), test_bad_ids_are_invalid_request_with_null_id(), test_close_ends_the_loop_and_later_requests_are_not_answered(), test_driver_errors_keep_their_code() (+18 more)

### Community 141 - "test_aws_clients.py"
Cohesion: 0.09
Nodes (16): 8.2 Flows, AWS services (DynamoDB, SQS, S3), build_job_queue(), app_table(), client_config(), heartbeat_config(), capture(), before_send() (+8 more)

### Community 142 - "DestinationPolicy"
Cohesion: 0.09
Nodes (23): _browser_policy(), DestinationPolicy, decide(), _policy(), split_authority(), Verdict, test_an_owner_denied_host_also_denies_its_subdomains_and_cidrs_are_honoured(), test_the_host_addresses_the_runtime_gives_the_container_are_collected() (+15 more)

### Community 143 - "DependencyFailureCode"
Cohesion: 0.13
Nodes (34): _check_engines(), detect_node_project(), has_check_script(), _json_object(), NodeProject, _other_package_json(), _refuse(), DependencyFailureCode (+26 more)

### Community 144 - "graph.py"
Cohesion: 0.12
Nodes (6): Nodes, _out(), WorkflowSteps, after(), after_validate(), WorkflowState

### Community 145 - "FakeGitHub"
Cohesion: 0.13
Nodes (4): Request, FakeGitHub, _timeout(), _transport_error()

### Community 147 - "pipeline.py"
Cohesion: 0.10
Nodes (21): AcceptanceCommandError, AcceptanceError, CommandResult, document_hashes(), _block(), _cases(), CommandRunner, _commands() (+13 more)

### Community 148 - "test_proxy_ready_gate.py"
Cohesion: 0.10
Nodes (18): host_name_addresses(), HostAddresses, HostLookupError, fake_dns(), failing(), started(), test_a_failing_lookup_keeps_the_proxy_refusing(), test_a_host_name_that_does_not_exist_is_skipped() (+10 more)

### Community 149 - "test_login_runner.py"
Cohesion: 0.08
Nodes (21): granted(), post(), PostRoute, test_a_route_decision_that_raises_is_a_refusal_never_a_hang(), test_a_valid_login_reaches_the_driver_with_the_default_timeout(), test_credentials_are_scrubbed_from_every_output_the_page_can_influence(), test_get_and_head_still_work_while_a_grant_is_open(), test_login_arguments_are_validated_and_errors_never_echo_values() (+13 more)

### Community 150 - "test_scrubbing_variants.py"
Cohesion: 0.08
Nodes (18): secret_variants(), Browser, Cdp, Context, encoded_forms(), logged_in_driver(), _new_page(), _noop() (+10 more)

### Community 151 - "test_checkpoint_expiry.py"
Cohesion: 0.11
Nodes (20): build_graph(), _config(), WorkflowRunner, test_the_runner_starts_on_one_saver_and_resumes_on_another(), FakeGraph, paused_rig(), resume_job(), test_a_successful_resume_posts_no_failure_report() (+12 more)

### Community 152 - "test_portable_paths.py"
Cohesion: 0.12
Nodes (30): find_repository_root(), ensure_private_root(), checkout(), make_checkout(), notes(), settings(), test_a_dangling_var_symlink_is_not_replaced(), test_a_fresh_clone_gets_a_private_var_and_a_usable_workspace_root() (+22 more)

### Community 153 - "test_proxy.py"
Cohesion: 0.13
Nodes (25): fetch(), get(), ok(), start_server(), test_a_connect_timeout_is_a_502_not_a_hang(), test_a_gateway_that_appears_after_startup_is_refused(), test_a_long_one_way_download_is_not_cut_by_the_quiet_client_side(), test_a_redirect_is_a_new_request_and_is_judged_on_its_own() (+17 more)

### Community 154 - "safety.py"
Cohesion: 0.12
Nodes (26): GitInfo, guard_argv(), credentials_are_dummy(), _git(), inspect_safety(), _load(), _place(), _primary() (+18 more)

### Community 155 - "test_pytest_env.py"
Cohesion: 0.15
Nodes (31): 7.4.1 Pytest plugins, pytest_env(), install(), addopts(), async_project(), container_env(), dist(), repo() (+23 more)

### Community 156 - "TaskOptions"
Cohesion: 0.10
Nodes (20): parse_task_options(), TaskOptionError, TaskOptions, add(), changeset_violations(), is_test_path(), plan_violations(), TaskOptionViolation (+12 more)

### Community 157 - "test_image_identity.py"
Cohesion: 0.08
Nodes (23): require_execution_image(), _require_python_image_state(), _has_digest(), image_identity_state(), _parse(), Docker, _settings(), test_a_different_image_id_is_a_mismatch() (+15 more)

### Community 158 - "test_preflight.py"
Cohesion: 0.11
Nodes (22): declarations_for(), test_the_owner_preflight_record_is_stored_without_any_token(), later_policy(), _no_sleep(), Hub, repo(), test_a_repository_the_token_was_not_given_says_how_to_fix_it(), test_the_one_token_is_sent_for_repositories_of_every_owner_to_the_api_only() (+14 more)

### Community 159 - "test_resolver_tls_docker.py"
Cohesion: 0.09
Nodes (17): _drain(), _feed(), EgressViaTestNetwork, Index, Pki, _preparer(), RecordingRunner, _request() (+9 more)

### Community 160 - "test_delivery_and_report_retry.py"
Cohesion: 0.11
Nodes (16): recovery_for(), RetryQueue, worker_for(), automatic_rig(), failing_validation(), FailingReporter, status(), test_a_dead_hook_whose_failure_report_cannot_be_saved_is_listed_again() (+8 more)

### Community 161 - "aws_local_test.py"
Cohesion: 0.11
Nodes (16): check(), check_instance(), check_resources(), check_sandbox(), check_webhook_to_worker(), check_worker(), Instance, instance_volumes() (+8 more)

### Community 162 - "json_response"
Cohesion: 0.15
Nodes (30): comment_payload(), comments_page(), json_response(), user(), _reader(), test_bad_comment_page_shape(), test_comment_total_cap_marks_truncation(), handler() (+22 more)

### Community 163 - "test_reference_hosts.py"
Cohesion: 0.12
Nodes (30): _hosts(), load_reference_sources(), ReferenceSources, hop(), _public(), site(), handler(), test_a_chain_of_listed_hosts_is_followed() (+22 more)

### Community 164 - "ArtifactStore"
Cohesion: 0.14
Nodes (4): ArtifactStore, TestS3StoreContract, ArtifactBackdoor, ArtifactStoreContract

### Community 165 - "test_release_enforcement.py"
Cohesion: 0.15
Nodes (21): execution_adapters(), ReleaseManifest, test_the_composition_image_map_is_python_only(), _fresh_manifest_cache(), _manifest(), _no_manifest(), Probe, _prod() (+13 more)

### Community 166 - "argparse"
Cohesion: 0.10
Nodes (18): arch_label(), ca_status(), check_docker(), check_uv(), classify_error(), default_run(), find_python(), find_tool() (+10 more)

### Community 167 - "PriceTable"
Cohesion: 0.10
Nodes (13): bedrock_base_model(), CallCost, ModelPricing, PriceTable, TokenUsage, build_price_table(), test_bedrock_usage_and_ids_are_understood(), test_haiku_long_prompt_pricing_counts_cache_reads_and_writes_in_the_prompt() (+5 more)

### Community 168 - "test_resolver_tls.py"
Cohesion: 0.13
Nodes (25): classify_resolver_failure(), ca_file(), _env(), FakeDocker, _mounts(), _pem_certificate(), _preparer(), _req() (+17 more)

### Community 169 - "test_settings.py"
Cohesion: 0.13
Nodes (28): s(), test_a_deployed_worker_or_cli_loads_without_the_webhook_keys(), test_a_shells_aws_variables_never_configure_the_application(), test_aws_defaults_name_the_local_resources(), test_aws_resource_names_are_validated(), test_configured_github_outside_development_and_test_requires_a_manual_final_gate(), test_cost_settings_are_read_from_the_environment(), test_cost_settings_default_to_the_documented_values() (+20 more)

### Community 170 - "test_execution_release_candidate.py"
Cohesion: 0.13
Nodes (23): _browser_runtime(), build_candidate(), CandidateError, _inspect(), main(), _run_chrome(), browser_docker(), docker() (+15 more)

### Community 171 - "test_docker_workspace.py"
Cohesion: 0.15
Nodes (22): finish(), kill(), _stale_image(), _docker(), docker_ready(), leftovers(), make(), probe() (+14 more)

### Community 172 - "ResolverEgress"
Cohesion: 0.11
Nodes (16): build_dependency_preparer(), build_node_dependency_toolchain(), dependency_root(), egress_hosts(), ResolverEgress, main(), test_the_resolver_egress_proxy_is_bounded_in_cpu_swap_and_open_files(), Docker (+8 more)

### Community 173 - "test_browser_release.py"
Cohesion: 0.17
Nodes (23): load_browser_release_manifest(), _fresh_cache(), _image_of(), _manifest(), Probe, _settings(), _start(), test_a_local_image_that_is_not_the_approved_artifact_is_refused() (+15 more)

### Community 174 - "s3.py"
Cohesion: 0.10
Nodes (12): _mapped(), _error_code(), list_keys(), put_if_absent(), read_bounded(), S3ObjectExists, S3ObjectMissing, S3ObjectTooLarge (+4 more)

### Community 175 - "FakeContext"
Cohesion: 0.07
Nodes (7): FakeBrowser, FakeContext, FakeGuard, _Loc, __aenter__(), _targets(), test_a_second_submit_url_with_another_or_state_changing_query_is_refused()

### Community 176 - "test_costs.py"
Cohesion: 0.14
Nodes (19): AcceptingStore, anthropic_message(), _error_response(), handler(), MemoryQuery, MemoryStore, result(), _scenario() (+11 more)

### Community 177 - "test_graphify_hook.py"
Cohesion: 0.20
Nodes (22): repo(), Repo, runs(), test_added_renamed_and_deleted_files_are_reflected(), test_check_fails_when_graphify_fails(), test_check_passes_when_fresh_and_fails_when_stale(), test_commit_all_flag_includes_the_refreshed_graph(), test_commit_without_source_changes_does_not_rebuild() (+14 more)

### Community 178 - "JobFailedError"
Cohesion: 0.08
Nodes (12): 5.6 Job kinds, JobFailedError, parent_report_dead(), ChildHandler, ParentReportHandler, ResumeHandler, refused(), refused() (+4 more)

### Community 179 - "test_aws_terraform.py"
Cohesion: 0.09
Nodes (20): approval_delete_statements(), delete_item_permitted(), allowed(), run_prepare(), setting_names(), statements(), test_artifacts_are_write_once(), test_delete_item_matches_the_application_access_policy() (+12 more)

### Community 180 - "costs/report.py"
Cohesion: 0.11
Nodes (17): CostQuery, _line(), session_summary(), task_report(), Totals, totals(), build_coordinator(), cost_of_issue() (+9 more)

### Community 181 - "test_workflow_browser.py"
Cohesion: 0.16
Nodes (24): FakeProvider, rig_for(), status(), test_a_browser_that_cannot_start_also_hides_the_credential_references(), test_a_browser_that_cannot_start_does_not_fail_the_attempt(), test_a_cleanup_failure_after_the_agent_finished_keeps_the_result(), test_a_labelled_target_gets_one_fresh_session_per_phase_run(), test_a_phase_timeout_still_closes_the_session() (+16 more)

### Community 182 - "test_blocked_validation.py"
Cohesion: 0.14
Nodes (19): assert_blocked_without_delivery(), bad(), FailingAfterImplementation, implement(), kinds(), on_test(), rig_with(), run() (+11 more)

### Community 183 - "test_model_fallback.py"
Cohesion: 0.14
Nodes (19): tool(), build_fallback_model(), answer(), down(), note(), plan_answer(), provider(), respond() (+11 more)

### Community 184 - "test_checkpointer_dynamo.py"
Cohesion: 0.12
Nodes (11): _blob_graph(), BlobState, _config(), env(), Env, _payload(), test_checkpoints_expire_after_the_configured_retention(), test_floci_enforces_the_dynamodb_item_size_limit() (+3 more)

### Community 185 - "Result"
Cohesion: 0.12
Nodes (12): BrowserDriver, _dispatch(), _error(), _handle(), _line(), run(), _send(), serve() (+4 more)

### Community 186 - "execution_references.py"
Cohesion: 0.14
Nodes (17): _aliases(), _argument(), _checked(), _dotted(), _hides_failure(), _ignored(), _literal(), _may_not_pass() (+9 more)

### Community 187 - "test_env_scripts.py"
Cohesion: 0.23
Nodes (25): assert_no_values(), files(), run(), test_a_file_that_is_not_utf8_is_reported_by_path_only(), test_an_advanced_setting_is_known_and_survives_a_sync(), test_an_empty_required_key_counts_as_missing(), test_an_unclosed_quote_never_turns_value_lines_into_key_names(), test_apply_backs_up_and_rewrites_with_the_example_comments() (+17 more)

### Community 188 - "graphify-validation.yml"
Cohesion: 0.08
Nodes (30): concurrency, cancel-in-progress, group, if, runs-on, steps, timeout-minutes, jobs (+22 more)

### Community 189 - "aws/outputs.tf"
Cohesion: 0.11
Nodes (30): aws_cloudwatch_log_group.worker, aws_cloudwatch_metric_alarm.jobs_dlq, aws_dynamodb_table.this, aws_iam_role_policy.worker, aws_s3_bucket_lifecycle_configuration.this, aws_s3_bucket_public_access_block.this, aws_s3_bucket_server_side_encryption_configuration.this, aws_s3_bucket.this (+22 more)

### Community 190 - "test_local_status.py"
Cohesion: 0.16
Nodes (20): main(), _client(), _default_queue_name(), _missing(), _outbox_client(), _queue_stub(), _queue_with(), _Stub (+12 more)

### Community 191 - "configuration.py"
Cohesion: 0.10
Nodes (16): AgentPhase, story(), test_a_multi_repository_run_is_told_what_the_other_repositories_are_for(), test_a_single_repository_run_is_told_what_its_repository_is_for(), test_nothing_is_added_without_a_mapping(), build(), captured(), _Session (+8 more)

### Community 192 - "test_revision_webhook.py"
Cohesion: 0.17
Nodes (21): adf(), comment_payload(), policy(), send(), story_known(), test_a_comment_event_without_its_issue_or_comment_is_refused(), test_a_comment_in_another_project_is_out_of_scope(), test_a_comment_on_a_story_without_a_request_is_ignored() (+13 more)

### Community 193 - "ConfigurationError"
Cohesion: 0.09
Nodes (18): Branch names, Configuration (environment contract), Local only: not settings, Repository mapping and the GitHub token, Settings you set, 19. Browser image release identity (implemented; the manifest `release/browser-image.json` is committed), _browser_image(), browser_in_use() (+10 more)

### Community 194 - "linux-sandbox-acceptance.yml"
Cohesion: 0.06
Nodes (30): runs-on, steps, timeout-minutes, concurrency, cancel-in-progress, group, defaults, run (+22 more)

### Community 195 - "test_node_dependency_toolchain.py"
Cohesion: 0.13
Nodes (18): canonical_json(), decode_inputs(), RepositoryDependenciesDoc, _storable_inventory(), test_a_stored_inventory_is_bounded(), test_an_inventory_the_secret_scanner_refuses_is_withheld(), FakePreparer, project() (+10 more)

### Community 196 - "search_docs"
Cohesion: 0.07
Nodes (29): Amendments (2026-11-25, owner-approved), Architecture decisions (owner-approved 2026-11-25), Execution sandbox acceptance (2026-12-09), Local AWS emulator (2026-11-27), Persistence on DynamoDB, SQS and S3 (2026-11-27), Platform test result capture (2026-12-05), Review feedback (2026-12-04), SDK finding recorded during implementation (+21 more)

### Community 197 - "environment"
Cohesion: 0.07
Nodes (29): name, FLOCI_DEFAULT_REGION, FLOCI_SERVICES_DOCKER_NETWORK, FLOCI_SERVICES_UI_BIND_ADDRESS, FLOCI_SERVICES_UI_IMAGE, FLOCI_STORAGE_MODE, FLOCI_STORAGE_PERSISTENT_PATH, FLOCI_STORAGE_SERVICES_DYNAMODB_ITEM_LAYOUT (+21 more)

### Community 198 - "BrowserProxy"
Cohesion: 0.11
Nodes (13): BrowserProxy, _close(), close_response_head(), _Flow, forward_head(), is_upgrade(), log(), main() (+5 more)

### Community 199 - "test_delivery_evidence.py"
Cohesion: 0.19
Nodes (22): honest(), automatic(), kinds(), _legacy(), on_test(), _other_attempt(), _other_changeset(), run() (+14 more)

### Community 200 - "test_errors.py"
Cohesion: 0.17
Nodes (20): assert_clean(), _Broken, cancelled(), failed(), sleeps(), Sleeps, stubbed(), test_cancellation_for_other_reasons_names_the_reason_only() (+12 more)

### Community 201 - "test_floci_bootstrap_resources.py"
Cohesion: 0.16
Nodes (17): _delete_bucket(), _delete_queues(), _delete_tables(), _describe(), _queue_attributes(), _run(), _script_env(), _snapshot() (+9 more)

### Community 202 - "live_repos.py"
Cohesion: 0.11
Nodes (12): annotations(), mappings_of(), selected(), summary_for(), _never(), test_a_blocked_multi_repository_intake_is_reported_once(), get_issue(), test_a_rate_limited_reference_stores_nothing_and_retries_the_intake_job() (+4 more)

### Community 203 - "test_repair_cycles.py"
Cohesion: 0.20
Nodes (19): assert_not_delivered(), automatic(), bad(), kinds(), run(), test_a_change_that_passes_first_time_spends_no_repair_cycle(), test_a_failed_run_still_records_its_usage(), implement() (+11 more)

### Community 204 - "test_change_retry.py"
Cohesion: 0.12
Nodes (11): MemoryChangeUow, assigned(), LosingRaces, lost(), Sleeps, test_a_lost_race_reruns_start_attempt_in_a_new_unit_of_work(), test_every_mutation_is_retried(), test_genuine_conflicts_are_not_retried() (+3 more)

### Community 205 - "safe_prose"
Cohesion: 0.10
Nodes (17): blocked_notice(), branch_exists_line(), clarification_detail(), safe_line(), safe_prose(), validation_detail(), test_a_dot_inside_a_name_is_not_a_sentence_end(), test_a_long_text_ends_after_its_last_whole_sentence() (+9 more)

### Community 206 - "_SafeRepoReader"
Cohesion: 0.12
Nodes (6): DirEntry, _dir_entry(), _SafeRepoReader, validate_manifest_relpath(), _directory_tree(), MappingRepoReader

### Community 207 - "test_teardown_shield.py"
Cohesion: 0.15
Nodes (12): drain_teardowns(), tear_down(), _teardown_done(), Runtime, Sandboxes, test_a_second_cancellation_cannot_interrupt_the_teardown(), test_a_teardown_cut_off_by_cancellation_can_be_awaited_before_the_loop_closes(), test_both_steps_run_in_order() (+4 more)

### Community 208 - "acceptance/report.py"
Cohesion: 0.14
Nodes (14): h2_status(), owner_authorization(), AcceptanceReport, _actual(), build_report(), _focus(), _gate(), _handoff() (+6 more)

### Community 209 - "_env.sh"
Cohesion: 0.15
Nodes (20): ensure_queue(), queue_attribute(), 10-sqs.sh script, 20-s3.sh script, create_table(), ensure_table(), gsi_layout(), 60-dynamodb.sh script (+12 more)

### Community 210 - "decide"
Cohesion: 0.19
Nodes (20): decide(), _filled(), _gate(), _replace(), test_a_blocked_mandatory_gate_is_blocked(), test_a_complete_local_pass_is_approved(), test_a_duplicate_gate_is_incomplete(), test_a_failed_mandatory_gate_is_blocked() (+12 more)

### Community 211 - "test_pipeline.py"
Cohesion: 0.22
Nodes (15): checkbox_state(), test_a_marked_checkbox_is_still_not_granted_by_the_pipeline(), test_a_passing_report_does_not_authorize_anthropic_github_aws_or_h2(), FakeRunner, git_info(), settings(), test_a_changed_owner_document_blocks_the_run(), test_a_failing_suite_stays_blocked_and_owner_stays_unauthorized() (+7 more)

### Community 212 - "issues.py"
Cohesion: 0.18
Nodes (17): JiraCommentList, fetch(), comment_page_items(), collect_pages(), Page, _fetcher(), fetch(), test_collects_all_pages() (+9 more)

### Community 213 - "jira_report_store.py"
Cohesion: 0.12
Nodes (6): Clock, SystemClock, _default_sleep(), _record(), _ts(), test_default_sleep_and_clock()

### Community 214 - "test_verify_cli.py"
Cohesion: 0.17
Nodes (12): hub(), run(), settings(), test_a_missing_or_invalid_pat_fails_without_echoing_it(), test_a_next_page_on_another_host_is_refused(), test_a_transport_failure_is_sanitised(), test_an_unparseable_next_link_is_a_typed_failure_without_a_traceback(), test_json_output_is_one_document_without_the_token() (+4 more)

### Community 215 - "aws_instance.worker"
Cohesion: 0.15
Nodes (23): aws_iam_instance_profile.worker, aws_iam_role_policy_attachment.worker_ssm, aws_iam_role.worker, aws_instance.worker, aws_s3_object.source, aws_security_group.worker, aws_vpc_security_group_egress_rule.worker, data.aws_iam_policy_document.assume_ec2 (+15 more)

### Community 216 - "test_result_capture_runtime.py"
Cohesion: 0.14
Nodes (18): _command(), _pairs(), _stdin(), test_a_baseline_collect_only_request_is_marked_in_the_request(), test_a_captured_test_command_runs_through_the_launcher(), test_a_child_that_never_reads_stdin_does_not_hang_the_runner(), test_an_image_without_the_launcher_fails_closed(), test_capture_changes_nothing_in_the_sandbox_hardening() (+10 more)

### Community 217 - "aws/variables.tf"
Cohesion: 0.16
Nodes (20): data.aws_vpc.worker, Terraform module: infra/terraform/aws, local.worker_environment, module.webhook, provider.aws, var.app_env, var.aws_region, var.browser_enabled (+12 more)

### Community 218 - "test_metadata_verifier_tls.py"
Cohesion: 0.11
Nodes (4): Handler, _redirect(), _Handler, tls_index()

### Community 219 - "test_node_image_docker.py"
Cohesion: 0.15
Nodes (13): check_image_present(), _image_missing(), _docker(), docker_ready(), _exec(), sandbox(), test_a_python_image_is_never_taken_for_the_node_image(), test_node_options_are_empty_in_the_sandbox() (+5 more)

### Community 220 - "test_webhook_ingress_policy.py"
Cohesion: 0.14
Nodes (13): _actions(), _policy(), _statement(), test_dynamodb_grants_exactly_the_intake_actions_on_the_table_only(), test_dynamodb_is_limited_to_the_intake_partitions(), test_every_partition_intake_touches_matches_a_leading_key_prefix(), test_logs_are_limited_to_the_function_log_group(), test_no_other_service_is_granted() (+5 more)

### Community 221 - "test_workspace_limits_docker.py"
Cohesion: 0.22
Nodes (13): assert_hardened(), Box, box(), _docker(), docker_ready(), inspect(), make(), sandbox() (+5 more)

### Community 222 - "test_execution_references.py"
Cohesion: 0.20
Nodes (18): check(), run(), test_a_deleted_module_still_loaded_by_name_is_blocked(), test_a_hidden_assertion_or_an_aliased_block_is_not_evidence(), test_a_launch_inside_a_test_that_cannot_pass_is_not_evidence(), test_a_literal_dynamic_reference_links_the_module(), test_a_load_whose_failure_is_expected_or_swallowed_is_not_evidence(), test_a_test_helper_that_runs_the_command_counts() (+10 more)

### Community 224 - "DynamoDB data model, job model and checkpointer"
Cohesion: 0.10
Nodes (21): 10.1 DynamoDB (`docs/services/dynamodb.md` at 2.5.0), 10.2 SQS and S3 (used by the job model and artifact store), 10.3 Bedrock Runtime (`docs/services/bedrock-runtime.md` at 2.5.0), 10.4 Gaps to design and test around, 10. Floci 2.5.0 verification, 11. LLM modes, 12. Where data lives, 13. Cost (+13 more)

### Community 225 - "Local end-to-end run: one real Jira issue, one command"
Cohesion: 0.10
Nodes (21): Approval signing key, Approvals, reports and failed jobs, Command reference, Dry run, then the real run, Duplicates, `.env` settings for a real run, Issue Summary, Jira issues, runs and results (+13 more)

### Community 226 - "test_checkpointer.py"
Cohesion: 0.16
Nodes (12): _build(), _plan(), RecordingSaver, test_a_checkpoint_with_an_implementation_plan_round_trips_without_a_warning(), test_the_built_saver_uses_the_allow_listed_serializer_everywhere(), test_the_checkpoint_serializer_allows_the_app_schema_types_explicitly(), test_the_checkpoint_ttl_follows_acca_checkpoint_ttl_days(), test_the_local_saver_uses_the_app_session_and_the_floci_endpoint_for_s3() (+4 more)

### Community 227 - "to_rich_text"
Cohesion: 0.26
Nodes (18): to_rich_text(), adf(), _doc(), _p(), _t(), test_depth_limit_does_not_recurse_forever(), test_injection_text_is_plain_data(), test_inline_nodes() (+10 more)

### Community 228 - "world.py"
Cohesion: 0.17
Nodes (10): rig(), dump(), implementation_script(), make_settings(), planning_script(), reply(), seed_mappings(), settings_document() (+2 more)

### Community 229 - "test_bedrock_proxy.py"
Cohesion: 0.17
Nodes (10): _docker(), _image(), MemoryStore, Proxy, proxy(), read_file(), settings(), test_a_stream_is_translated_into_bedrock_events() (+2 more)

### Community 230 - "test_jira_attachments.py"
Cohesion: 0.17
Nodes (11): _att(), _raw(), _reader(), test_attachment_metadata_is_kept_and_urls_are_dropped(), test_download_errors_map_to_jira_errors(), test_download_refuses_a_non_numeric_id_before_any_request(), test_download_timeouts_are_retried_then_raised_as_retryable(), test_download_uses_the_id_path_redirect_false_and_auth() (+3 more)

### Community 231 - "test_workspace_reaper_dynamo.py"
Cohesion: 0.25
Nodes (8): ServiceAttemptStatus, now(), test_a_completed_job_removes_and_an_unreadable_state_skips(), test_a_lease_held_by_another_worker_is_kept(), test_an_active_lease_keeps_and_an_expired_one_removes(), test_an_expired_lease_within_the_grace_is_kept(), World, world()

### Community 232 - "test_a_rate_limited_repository_check_reschedules_the_intake_and_succeeds_once"
Cohesion: 0.14
Nodes (12): deliver_twice(), depth(), running_worker(), test_a_crashed_last_attempt_ends_dead_terminal_and_reported_once_despite_jira_failures(), pending_report(), posted(), report_item(), test_a_rate_limited_repository_check_reschedules_the_intake_and_succeeds_once() (+4 more)

### Community 233 - "test_private_policy.py"
Cohesion: 0.19
Nodes (16): judged(), parse_policy(), policy_for(), test_a_named_host_cannot_move_to_other_private_addresses_during_the_session(), test_a_private_address_the_issue_does_not_name_is_refused(), test_a_target_of_the_issue_may_resolve_to_any_private_form(), test_a_target_that_also_resolves_publicly_may_not_reach_private_addresses(), test_an_http_target_may_upgrade_to_https_but_not_the_reverse() (+8 more)

### Community 234 - "check_execution_image.py"
Cohesion: 0.21
Nodes (9): build_argv(), ca_file(), _dotenv_value(), expected_protocol(), image_protocol(), inspect_image(), main(), resolve_image() (+1 more)

### Community 235 - "test_a_multi_repository_story_in_manual_mode_completes_its_parent_once"
Cohesion: 0.15
Nodes (11): child_implementation_script(), cli(), small_planning_script(), test_a_grant_revoked_before_publishing_stops_without_any_write(), test_a_multi_repository_story_in_manual_mode_completes_its_parent_once(), at_final(), b_ended(), both_at_plan() (+3 more)

### Community 236 - "canonical_host"
Cohesion: 0.14
Nodes (10): 13. Official documentation checked (and what it changed), canonical_host(), _embedded_ipv4(), endpoint_denials(), is_private(), parse_ip(), parse_legacy_ipv4(), head() (+2 more)

### Community 238 - "CostReporter"
Cohesion: 0.16
Nodes (6): CostReporter, run(), test_failed_task_report_prints_its_accumulated_cost(), status(), test_paused_attempts_are_not_reported_until_they_finish(), test_worker_restart_recovers_session_and_task_totals_from_persisted_records()

### Community 239 - "RepositoryAccessError"
Cohesion: 0.15
Nodes (3): ProviderRepositoryState, RepositoryAccessError, _NoToken

### Community 240 - "test_pipeline_floci.py"
Cohesion: 0.18
Nodes (10): build_change_service(), docker(), _fresh_cli_settings(), refused_at_intake(), sandboxes_of(), test_a_repository_the_token_cannot_read_is_refused_with_no_fallback(), test_a_story_without_a_declaration_is_refused_without_a_workspace(), build_world() (+2 more)

### Community 241 - "test_the_whole_pipeline_survives_a_crash_a_lost_message_and_a_large_checkpoint"
Cohesion: 0.20
Nodes (8): all_s3_objects(), assert_token_never_stored(), change_items(), Rig, scan(), stored_target(), test_the_whole_pipeline_survives_a_crash_a_lost_message_and_a_large_checkpoint(), settled()

### Community 242 - "test_browser_login_redirect_docker.py"
Cohesion: 0.23
Nodes (9): bodies(), login(), test_a_307_or_308_answer_to_the_login_post_never_repeats_the_password(), test_a_get_redirect_chain_to_a_state_changing_path_never_reaches_it(), test_a_redirect_of_the_login_post_to_a_state_changing_path_is_not_followed(), test_a_second_submit_button_with_a_state_changing_query_makes_it_no_login_form(), test_the_plain_login_still_signs_in_with_exactly_one_post(), website_and_browser() (+1 more)

### Community 243 - "test_webhook_items.py"
Cohesion: 0.21
Nodes (10): accepted(), FixedClock, issue_taken(), _no_sleep(), stubbed(), test_a_missing_guard_after_a_cancellation_is_a_persistence_error(), test_duplicate_issue_uses_the_guard_image_without_a_read(), test_duplicate_issue_without_an_old_image_reads_the_guard() (+2 more)

### Community 244 - "ADR-010: Dynamic dependency provisioning by trusted infrastructure"
Cohesion: 0.12
Nodes (17): ADR-010: Dynamic dependency provisioning by trusted infrastructure, Alternatives, Amendment: manifest discovery (2026-12-04), Behaviour before this ADR (C2), Context, Decision, Hardening and verified behaviour (2026-11-26), Implemented form (+9 more)

### Community 245 - "floci"
Cohesion: 0.12
Nodes (16): name, name, FLOCI_SERVICES_DOCKER_NETWORK, FLOCI_SERVICES_UI_ENABLED, container_name, environment, networks, ports (+8 more)

### Community 246 - "test_node_dependency_preparer.py"
Cohesion: 0.29
Nodes (11): project_request(), FakeDocker, preparer(), test_a_bundle_root_below_a_symlinked_directory_still_verifies(), test_a_failed_npm_ci_reports_a_fixed_code_never_its_output(), test_a_modified_lockfile_is_never_published(), test_a_tampered_cached_tree_is_rebuilt(), test_files_that_were_not_staged_are_refused() (+3 more)

### Community 247 - "test_e2e_support.py"
Cohesion: 0.18
Nodes (7): e2e_ready(), skip_reason(), _docker(), ready(), test_a_live_sandbox_is_a_skip_with_a_reason(), test_everything_ready_means_no_skip(), test_missing_prerequisites_are_skips_with_a_reason()

### Community 248 - "test_settings_docs.py"
Cohesion: 0.22
Nodes (13): configuration_rows(), documented_names(), env_name(), example_blocks(), secret_names(), setting_names(), test_env_example_assigns_a_short_list_of_settings_once_each(), test_env_example_offers_the_optional_settings_commented_out() (+5 more)

### Community 249 - "Operations runbook: local commands and troubleshooting"
Cohesion: 0.12
Nodes (16): 1. Daily commands, 3. How to read a failed issue, 4. Issue attachments: skipped files and attachment failures, 5. Why the draft PR line can be empty in `run-issue`, 6. Workspace limits and the workspace reaper, 7. Agent loop: repair cycles, budgets and retries, 8. Review revisions (`/revise`, ADR-022), Commit identity (+8 more)

### Community 250 - "test_command_policy.py"
Cohesion: 0.26
Nodes (13): check(), test_allowed_commands(), test_bad_cwd(), test_cross_family_executables_are_rejected(), test_cwd_ok(), test_denied_commands(), test_empty_argv(), test_environment_is_allow_listed() (+5 more)

### Community 251 - "build_cost_reporter"
Cohesion: 0.13
Nodes (9): Bedrock (staging and production), Bedrock through Floci (local only): provider `bedrock-floci`, Limitations, LLM API usage and cost tracking, Pricing, Provider and model, Reports, Verified run: KAN-7, 2026-11-25 (+1 more)

### Community 252 - "S2138: dynamic browser access (architecture)"
Cohesion: 0.13
Nodes (15): 10. Downloads and uploads, 11. Events, 12. Limitations (stated up front), 16. Security close-out (read-only browsing and denied host addresses), 18. AWS deployment notes (browser), 1. Goal and non-goals, 20. Combined Python + browser boundary review (policy changes), 2. Three execution responsibilities (+7 more)

### Community 253 - "esm/package.json"
Cohesion: 0.15
Nodes (11): yocto-queue, ms, q, dependencies, ms@2.1.3, yocto-queue@1.1.1, ms, name (+3 more)

### Community 254 - "reaper.py"
Cohesion: 0.20
Nodes (3): AttemptGetter, AttemptStatusReader, Clock

### Community 255 - "test_report_attachment_section.py"
Cohesion: 0.33
Nodes (7): _Attachments, _report(), _rig(), test_an_unreadable_manifest_does_not_block_the_report(), test_the_attachment_section_starts_on_its_own_line(), test_the_report_lists_skipped_attachments_and_screenshot_evidence(), test_without_attachments_the_report_has_no_attachment_lines()

### Community 256 - "test_node_lock.py"
Cohesion: 0.33
Nodes (11): entry(), lock(), refusal(), test_a_bundled_package_without_a_source_is_part_of_its_parent(), test_a_link_a_workspace_and_an_entry_without_a_source_are_refused(), test_a_lock_larger_than_the_limit_is_refused(), test_a_malformed_lock_is_refused(), test_a_missing_or_weak_integrity_is_refused() (+3 more)

### Community 257 - "AI Code Change Agent: High-Level Design"
Cohesion: 0.14
Nodes (14): 10. Known limitations, 11. Deferred decisions (not implemented), 12. Last verified, 1. Purpose, 2. Scope, 3. System overview, 4. System context, 5. Container and runtime architecture (+6 more)

### Community 258 - "Getting started: setup and run"
Cohesion: 0.14
Nodes (14): 10. Local POC demo on Floci, 1. Prerequisites, 2. Install and configure, 3. Local AWS (Floci), images and the webhook Lambda, 4. Jira webhook, 5. Choose repositories (no registration), 6. Run the worker, 7. Create an issue (+6 more)

### Community 259 - "Multi-repository issues"
Cohesion: 0.14
Nodes (14): Choosing repositories: Summary keywords, Cross-repository contracts, Declaration format, Description annotations (optional), Failure codes, Failures, retries and idempotency, Jira reporting (parent issue), Lifecycle (+6 more)

### Community 260 - "Duplex"
Cohesion: 0.15
Nodes (3): target_sites(), Duplex, Spawner

### Community 261 - "Advanced: the default is fine"
Cohesion: 0.15
Nodes (13): Advanced: the default is fine, Agent loop semantics, Budgets and limits, Common (all processes), GitHub, Jira REST, Lambda webhook intake, Model provider and Deep Agent (+5 more)

### Community 262 - "Code graph (Graphify)"
Cohesion: 0.15
Nodes (12): Changing the Graphify version, CI validation (opt-in), Code graph (Graphify), Commands, Limits, Merge conflicts, Normal use, Required check (administrators) (+4 more)

### Community 263 - "redact_sensitive"
Cohesion: 0.19
Nodes (7): redact_sensitive(), _scrub(), test_a_token_in_any_logged_value_is_masked(), test_emits_json_without_secret(), test_every_sensitive_key_family_is_redacted(), test_github_token_and_authorization_log_fields_are_redacted(), test_redacts_sensitive_keys()

### Community 264 - "DeliveryOutcomeUnknownError"
Cohesion: 0.20
Nodes (6): 6.2 Refusal, retry and failure paths, 6. End-to-end workflow, 5.4 Retries and failure, Failure, retry and idempotency, DeliveryOutcomeUnknownError, FailureReportError

### Community 265 - "local/main.tf"
Cohesion: 0.27
Nodes (9): aws_dynamodb_table.local, aws_s3_bucket.artifacts, aws_sqs_queue.jobs, aws_sqs_queue.jobs_dlq, Terraform module: infra/terraform/local, local.dynamodb_tables, local.prefix, provider.aws (+1 more)

### Community 266 - "ts/package.json"
Cohesion: 0.20
Nodes (11): @types/node, typescript, devDependencies, @types/node@22.9.0, typescript@5.6.3, name, private, scripts (+3 more)

### Community 267 - "main"
Cohesion: 0.29
Nodes (6): main(), run(), _report(), test_a_blocked_report_exits_1(), test_acceptance_without_a_command_exits_2(), test_local_exits_0_only_for_technical_approval()

### Community 268 - "adf.py"
Cohesion: 0.41
Nodes (7): _attr(), _blocks(), _children(), _inline(), _list(), _render(), _State

### Community 269 - "tests/conftest.py"
Cohesion: 0.24
Nodes (6): _isolated_cwd(), _no_real_github_or_jira(), guarded(), guarded_async(), _refuse_vendors(), settings()

### Community 272 - "AI Code Change Agent"
Cohesion: 0.18
Nodes (11): AI Code Change Agent, Documentation, End-to-end flow, Features, Not built yet, Opt-in and opt-out, Pending testing, Quick start (+3 more)

### Community 273 - "PythonContainerToolchain"
Cohesion: 0.24
Nodes (4): container_env(), launcher_argv(), PythonContainerToolchain, runs_pytest()

### Community 274 - "test_classic_tokens.py"
Cohesion: 0.25
Nodes (6): read(), settings(), test_a_classic_token_is_accepted(), test_a_classic_token_with_the_needed_scope_passes(), test_a_classic_token_without_the_needed_scope_is_refused(), test_the_credential_object_knows_which_kind_it_holds()

### Community 276 - "Docker debugging"
Cohesion: 0.20
Nodes (10): AWS CLI against Floci (read-only checks), Compose: status and logs, ctop (live resource use), dive (image layers), Docker debugging, Floci web console, lazydocker (terminal UI), Sandboxes and other worker containers: safe filters (+2 more)

### Community 277 - "Node.js execution (JavaScript and TypeScript, npm only)"
Cohesion: 0.20
Nodes (10): Acceptance, Command selection (deterministic, nothing invented), Deferred and known limits, Dependencies: `npm ci --ignore-scripts`, never in the sandbox, Image (Node 24), Node.js execution (JavaScript and TypeScript, npm only), Scope, Security (+2 more)

### Community 278 - "GitHub setup (personal access token)"
Cohesion: 0.20
Nodes (10): Classic tokens, Create the token, Diagnosing GitHub permission errors, GitHub setup (personal access token), Give it to the worker, How the platform uses the token, Limitations, Live authorisation (how a repository becomes allowed) (+2 more)

### Community 279 - "images"
Cohesion: 0.20
Nodes (9): defaultDockerImage, images, architecture, creationDate, description, dockerImage, guestRuntime, imageId (+1 more)

### Community 281 - "cjs/package.json"
Cohesion: 0.22
Nodes (9): dependencies, ms@2.1.3, ms, main, name, private, scripts, lint (+1 more)

### Community 283 - "Automated Jira-to-draft-PR pipeline"
Cohesion: 0.22
Nodes (9): Automated Jira-to-draft-PR pipeline, Automatic policy gates, Configuration (production-like), Flow, Jira reporting, LLM cost, Onboarding a repository (no registration, no redeploy), Several repositories in one issue (+1 more)

### Community 284 - "Jira webhook setup"
Cohesion: 0.22
Nodes (9): Jira webhook setup, Local POC demo on Floci, Reporting (optional), Repository declaration in the Summary, Request contract, Responses and duplicate behaviour, Review revisions (`/revise`), Task option: Add tests (optional) (+1 more)

### Community 285 - "scripts/package.json"
Cohesion: 0.28
Nodes (8): bufferutil, esbuild, dependencies, bufferutil@4.0.8, esbuild@0.24.0, name, private, version

### Community 286 - "docker/__init__.py"
Cohesion: 0.28
Nodes (3): test_ordinary_paths_are_not_state_changing(), test_state_changing_paths_are_recognised_after_percent_decoding(), test_the_small_png_chunks_have_fixed_sizes_so_nothing_hides_in_them()

### Community 287 - "compilerOptions"
Cohesion: 0.22
Nodes (8): compilerOptions, module, noEmit, skipLibCheck, strict, target, types, include

### Community 288 - "test_workflow_attachments.py"
Cohesion: 0.31
Nodes (3): _record(), test_both_phases_receive_the_validated_attachments_downloaded_once(), test_without_a_collector_the_story_is_text_only_as_before()

### Community 289 - "docker_run"
Cohesion: 0.36
Nodes (6): docker_run(), normalise(), sandbox_argv(), test_golden_sandbox_argv(), test_golden_validation_container_argv(), test_golden_validation_container_argv_with_a_bundle()

### Community 290 - "Architecture"
Cohesion: 0.25
Nodes (8): Architecture, Attempt states, Components, Flow, Issue attachments, Multi-repository issues and research, State and persistence, Why the agent cannot validate itself

### Community 291 - "Deploy ACCA"
Cohesion: 0.25
Nodes (8): 1. Test the whole stack locally on Floci, 2. What you need for AWS, 3. Apply, 4. Set the secrets, 5. Check, 6. Update and destroy, A real run on the local instance (optional; calls Jira, GitHub and a paid model), Deploy ACCA

### Community 292 - "Dynamic dependency provisioning"
Cohesion: 0.25
Nodes (8): Container lifecycle, Dynamic dependency provisioning, Failure codes, Flow, Packages that cannot be obtained, Supply chain, When it runs, Workspace cleanup is a different mechanism

### Community 293 - "How the project works (end to end)"
Cohesion: 0.25
Nodes (8): Components, How the project works (end to end), Local run from a fresh clone, Multi-repository issue, Optional: investigate a website the issue names, Safety in one place, Single-repository issue, Where to go next

### Community 294 - "Python execution and documentation research"
Cohesion: 0.25
Nodes (8): Allowed commands, Dependency preparation (ADR-010), Documentation research (harness side), Execution image, Pytest plugins and validation outcomes, Python execution and documentation research, Sandbox, TODO: other languages

### Community 299 - "test_launcher_v4.py"
Cohesion: 0.43
Nodes (4): _ids(), test_every_file_lists_a_digest_and_its_selected_id_hashes(), test_ids_do_not_depend_on_the_rootdir(), test_more_than_1000_ids_in_an_unchanged_file_are_listed()

### Community 300 - "AGENTS.md"
Cohesion: 0.29
Nodes (5): Architecture (fixed), Browser targets, Code graph, Engineering, Security invariants

### Community 302 - "Log"
Cohesion: 0.29
Nodes (3): _finish(), Log, test_finish_logs_a_failing_cleanup_by_type()

### Community 304 - "11. State machines"
Cohesion: 0.33
Nodes (6): 11.1 Request lifecycle, 11.2 Job lifecycle (`JobStatus`), 11.3 Attempt lifecycle (`AttemptStatus`), 11.4 Durable Jira report lifecycle (`ReportState`), 11.5 Multi-repository parent and child, 11. State machines

### Community 305 - "AWS deployment readiness"
Cohesion: 0.33
Nodes (6): 1. What is proven locally, 2. Service-to-component map, 3. What a real deployment still needs (needs approval), 4. Floci gaps to remember, AWS deployment readiness, Cost (summary)

### Community 306 - "floci"
Cohesion: 0.33
Nodes (5): FLOCI_SERVICES_EC2_IMAGE_CATALOG_PATH, environment, volumes, services, floci

### Community 307 - "Rates"
Cohesion: 0.33
Nodes (3): _from_doc(), Rates, _rates()

### Community 310 - "test_session_deny_args.py"
Cohesion: 0.47
Nodes (3): make(), test_a_hostile_value_stays_one_argument(), test_deny_additions_become_flag_value_pairs()

### Community 311 - "ADR-012: LLM usage and cost ledger"
Cohesion: 0.40
Nodes (4): ADR-012: LLM usage and cost ledger, Consequences, Context, Decision

### Community 312 - "ADR-014: Floci as the local AWS emulator"
Cohesion: 0.40
Nodes (5): ADR-014: Floci as the local AWS emulator, Consequences, Context, Decision, Rejected alternatives

### Community 313 - "ADR-015: DynamoDB, SQS and S3 as the application's persistence"
Cohesion: 0.40
Nodes (5): ADR-015: DynamoDB, SQS and S3 as the application's persistence, Bedrock through Floci: canary (2026-11-27, owner-approved), Consequences, Context, Rejected alternatives

### Community 314 - "ADR-016: Native Lambda webhook ingress behind an API Gateway HTTP API"
Cohesion: 0.40
Nodes (5): ADR-016: Native Lambda webhook ingress behind an API Gateway HTTP API, Consequences, Context, Decision, Rejected alternatives

### Community 315 - "ADR-017: Jira Story attachments as multimodal agent input"
Cohesion: 0.40
Nodes (5): ADR-017: Jira Story attachments as multimodal agent input, Alternatives rejected, Consequences, Context, Decision

### Community 316 - "ADR-021: Owner-scoped credentials and Jira-field-authoritative repository selection"
Cohesion: 0.40
Nodes (5): ADR-021: Owner-scoped credentials and Jira-field-authoritative repository selection, Consequences, Context, Decision, GitHub App (future, out of scope)

### Community 317 - "ADR-023: The Jira Summary's keywords select repositories through a mapping table"
Cohesion: 0.40
Nodes (5): ADR-023: The Jira Summary's keywords select repositories through a mapping table, Consequences, Context, Decision, Relation to ADR-020

### Community 318 - "test_a_failed_refresh_never_shrinks_the_known_host_addresses"
Cohesion: 0.40
Nodes (3): test_a_failed_refresh_never_shrinks_the_known_host_addresses(), test_host_addresses_are_looked_up_once_per_refresh_and_kept(), fake()

### Community 320 - "reference_sources.yaml"
Cohesion: 0.50
Nodes (3): allowed_hosts, secondary_hosts, version

### Community 322 - "Architecture documentation"
Cohesion: 0.50
Nodes (4): Architecture documentation, Diagrams, Last verified, Regenerating the diagrams

### Community 323 - "ADR-018: Host-bound browser credentials, a single login POST, screenshots the model can see, browser evidence"
Cohesion: 0.50
Nodes (4): ADR-018: Host-bound browser credentials, a single login POST, screenshots the model can see, browser evidence, Consequences, Context, Decision

### Community 324 - "ADR-019: Live PAT repository resolution"
Cohesion: 0.50
Nodes (4): ADR-019: Live PAT repository resolution, Consequences, Context, Decision

### Community 325 - "ADR-020: Repository registry removed"
Cohesion: 0.50
Nodes (3): ADR-020: Repository registry removed, Consequences, Context

### Community 326 - "ADR-022: Same-PR review revisions triggered by a Jira comment"
Cohesion: 0.50
Nodes (4): ADR-022: Same-PR review revisions triggered by a Jira comment, Consequences, Context, Decision

### Community 327 - "ADR-024: Platform-owned test result capture"
Cohesion: 0.50
Nodes (4): ADR-024: Platform-owned test result capture, Consequences, Context, Threat model and what stays open

### Community 329 - "_in_monitor_thread"
Cohesion: 0.67
Nodes (3): _in_monitor_thread(), body(), settle()

### Community 331 - "ADR-013: Multi-repository Stories by parent/child fan-out"
Cohesion: 0.67
Nodes (3): ADR-013: Multi-repository Stories by parent/child fan-out, Decision, Rejected alternatives

## Knowledge Gaps
- **8 isolated node(s):** `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_DEFAULT_REGION`, `AWS_REGION`, `AWS_CONFIG_FILE` (+3 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 4215 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **89 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Settings` connect `Settings` to `typing`, `test_slice4_config.py`, `test_execution_image.py`, `json`, `test_coding_agent.py`, `CodeChangeService`, `test_run_issue.py`, `test_aws_clients.py`, `DestinationPolicy`, `tests/conftest.py`, `deploy_webhook_lambda_floci.py`, `test_classic_tokens.py`, `pipeline.py`, `ArtifactKind`, `GitHub setup (personal access token)`, `BaselineError`, `test_portable_paths.py`, `publish_rig`, `safety.py`, `Decision`, `test_agent_tools.py`, `test_image_identity.py`, `workflow.py`, `agent.py`, `test_reference_hosts.py`, `test_lambda_handler.py`, `test_release_enforcement.py`, `usage_store.py`, `PriceTable`, `test_resolver_tls.py`, `GitHubTokenAuth`, `test_settings.py`, `ResolverEgress`, `RepositoryTarget`, `test_browser_release.py`, `worker_app`, `test_aws_terraform.py`, `costs/report.py`, `test_model_fallback.py`, `test_checkpointer_dynamo.py`, `configuration.py`, `ConfigurationError`, `test_operations.py`, `test_errors.py`, `decide`, `collector.py`, `release_manifest.py`, `node_project.py`, `test_pipeline.py`, `test_verify_cli.py`, `test_publisher_revision.py`, `test_webhook_ingress_policy.py`, `test_browser_e2e_offline.py`, `test_checkpointer.py`, `operations.py`, `lambda_handler.py`, `world.py`, `test_bedrock_proxy.py`, `test_a_rate_limited_repository_check_reschedules_the_intake_and_succeeds_once`, `test_private_policy.py`, `canonical_host`, `test_reference_search.py`, `test_node_image.py`, `build_cost_reporter`, `test_pipeline_floci.py`, `test_jira_webhook_simulator.py`, `test_llm_provider.py`, `test_receive_webhook.py`, `test_the_whole_pipeline_survives_a_crash_a_lost_message_and_a_large_checkpoint`, `test_webhook_items.py`, `test_settings_docs.py`, `env_contract.py`, `cli/mappings.py`, `Rejection`?**
  _High betweenness centrality (0.022) - this node is a cross-community bridge._
- **Are the 196 inferred relationships involving `Settings` (e.g. with `2.3 Configuration loading` and `Configuration (environment contract)`) actually correct?**
  _`Settings` has 196 INFERRED edges - model-reasoned connections that need verification._
- **What connects `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_DEFAULT_REGION` to the rest of the system?**
  _8 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `steps.py` be split into smaller, more focused modules?**
  _Cohesion score 0.02105862265224815 - nodes in this community are weakly interconnected._
- **Why does `DockerWorkspaceRuntime` connect `DockerWorkspaceRuntime` to `typing`, `validation/schemas.py`, `workspaces/models.py`, `test_coding_agent.py`, `test_workspace_limits.py`, `DependencyFailureCode`, `CheckStatus`, `fs.py`, `ArtifactKind`, `test_outcome_classification.py`, `BaselineError`, `FileChange`, `command_policy.py`, `test_docker_workspace.py`, `worker_app`, `test_workspace_reaper.py`, `ListBaseline`, `workspaces/errors.py`, `AttemptStatus`, `node_project.py`, `test_workspace_limits_docker.py`, `test_linux_sandbox_acceptance.py`, `pytest`, `test_workspace_reaper_dynamo.py`, `usage.py`?**
  _High betweenness centrality (0.022) - this node is a cross-community bridge._
- **Are the 16 inferred relationships involving `Table` (e.g. with `DynamoChangeUnitOfWork` and `DynamoJiraReportStore`) actually correct?**
  _`Table` has 16 INFERRED edges - model-reasoned connections that need verification._
- **Should `typing` be split into smaller, more focused modules?**
  _Cohesion score 0.03279155973766752 - nodes in this community are weakly interconnected._