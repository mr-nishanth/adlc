# Graph Report - ai-code-change-agent

## Corpus Check
- 783 files · ~722,048 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 25 file(s) not represented in the graph (top: (none) 14, .tftpl 3, .example 2)

## Summary
- 16098 nodes · 54571 edges · 442 communities (340 shown, 102 thin omitted)
- Extraction: 84% EXTRACTED · 16% INFERRED · 0% AMBIGUOUS · INFERRED: 8851 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- workspaces/models.py
- composition.py
- typing
- CheckKind
- PriceTable
- CodeChangeAttempt
- change_store.py
- DependencyPolicyError
- steps.py
- Table
- FileChange
- ArtifactScope
- test_coding_agent.py
- AwsClients
- test_workspace_limits.py
- test_run_issue.py
- docker/dependencies.py
- test_multirepo.py
- Coordinator
- deploy_webhook_lambda_floci.py
- test_session.py
- re
- run
- Decision
- CheckStatus
- RepositorySelectionError
- revision.py
- test_login_adapter.py
- MemoryChanges
- DockerWorkspaceRuntime
- test_outcome_classification.py
- test_proxy.py
- test_linux_sandbox_acceptance_script.py
- BaselineError
- BrowserSession
- test_dependency_preparer.py
- Outcome
- test_browser_e2e_local.py
- test_workspace_reaper.py
- browser/test_evidence.py
- ListBaseline
- changes.py
- receive.py
- test_lambda_handler.py
- DynamoSqsJobQueue
- browser_tools.py
- DestinationPolicy
- CodeChangeService
- maven_dependencies.py
- test_queue_stubbed.py
- make_rig
- test_token.py
- source_coverage.py
- process.py
- run_launcher
- test_dependency_inventory.py
- PlaywrightDriver
- agent.py
- templates.py
- publisher.py
- test_baseline_reader.py
- test_pytest_env.py
- test_browser_e2e_offline.py
- jira/errors.py
- test_operations.py
- DependencyFailureCode
- usage_store.py
- ImplementationPlan
- test_slice5_security_fixes.py
- attachments.py
- changes/models.py
- ReferenceRefusedError
- _Scanner
- subprocess
- test_credentials.py
- JiraIssue
- DynamoMultiRepoStore
- targets.py
- shutil
- DockerSandbox
- operations.py
- httpx
- keys.py
- test_worker.py
- json
- cli.py
- AttemptStatus
- StoryContext
- test_revision_dynamo.py
- test_lambda_package.py
- LocalFilesystemArtifactStore
- GitHubTokenAuth
- test_review_fixes.py
- repair.py
- MetadataVerifier
- test_source_coverage.py
- pathlib
- test_provider_payloads.py
- ProcessResult
- test_branch_format.py
- test_java_image.py
- lambda_handler.py
- publish_rig
- sandbox.py
- fs.py
- Rig
- test_node_image.py
- delivered
- argparse
- Job
- uuid
- ArtifactMeta
- test_collector_hardening.py
- test_publisher_revision.py
- test_workflow_browser.py
- test_dependency_selection.py
- recorded_prs
- test_llm_provider.py
- test_result_capture.py
- make_client
- os
- Rejection
- test_result_capture_fix_wave2.py
- test_dead_jobs.py
- aws_lambda_function.webhook
- mapper.py
- finished_parent
- org.junit.jupiter.api.Test
- test_slice4_config.py
- test_reference_hosts.py
- FakeDriver
- test_revision_slots.py
- test_reference_search.py
- node.py
- ConfigurationError
- aws_local_test.py
- test_dependency_manifests.py
- ARCHITECTURE-DECISIONS.md
- ChangeConflictError
- test_transient_step_errors.py
- test_portable_paths.py
- validation/test_evidence.py
- test_change_store_dynamo.py
- test_intake_resolution.py
- test_execution_image.py
- test_makefile.py
- DurableJiraReporter
- score.py
- FakeGitHub
- java_coverage.py
- test_login_runner.py
- test_aws_clients.py
- browser/runner.py
- test_execution_release_candidate.py
- test_delivery_without_tests.py
- test_the_whole_pipeline_survives_a_crash_a_lost_message_and_a_large_checkpoint
- test_resolver_tls.py
- test_java_image_docker.py
- safety.py
- test_image_identity.py
- test_pipeline_floci.py
- json_response
- test_engine_fix_wave.py
- aws/outputs.tf
- pytest
- test_verify_cli.py
- test_a_rate_limited_reference_stores_nothing_and_retries_the_intake_job
- test_blocked_validation.py
- test_settings.py
- test_checkpointer_dynamo.py
- CommentJira
- ManifestError
- test_browser_release.py
- ResolverEgress
- workflow.py
- FakeContext
- test_graphify_hook.py
- browser_proxy.py
- test_maven_project.py
- test_model_fallback.py
- WorkflowState
- test_agent_integration.py
- test_jira_attachments.py
- test_delivery_evidence.py
- test_env_scripts.py
- graphify-validation.yml
- test_local_status.py
- test_docker_workspace.py
- test_release_manifest.py
- test_release_enforcement.py
- test_errors.py
- jira.py
- to_rich_text
- frame
- test_resolver_tls_docker.py
- test_repair_cycles.py
- test_delivery_eligibility.py
- environment
- test_webhook_items.py
- MemStore
- coding/schemas.py
- browser-image-release.yml
- node-image-release.yml
- test_paths_fs_policy.py
- GateStatus
- test_workspace_limits_docker.py
- test_a_multi_repository_story_in_manual_mode_completes_its_parent_once
- support/crash_worker.py
- test_revision_webhook.py
- test_stored_target.py
- test_java_coverage.py
- test_jira_architecture.py
- _SafeRepoReader
- body_bytes
- aws/variables.tf
- test_workspace_reaper_dynamo.py
- WorkflowRunner
- DynamoDB data model, job model and checkpointer
- test_teardown_shield.py
- test_pipeline.py
- _env.sh
- test_story_and_reporting.py
- test_node_checks_docker.py
- MemoryReportStore
- JobQueue
- Multi-repository issues
- test_report_attachment_section.py
- JobFailedError
- GitHubRequestPolicy
- doctor.py
- test_tool_trace.py
- credentials.py
- .run_once
- test_webhook_ingress_policy.py
- test_architecture.py
- test_execution_references.py
- AI Code Change Agent: Low-Level Design
- Local end-to-end run: one real Jira issue, one command
- test_node_dependency_toolchain.py
- test_bedrock_proxy.py
- test_checkpointer.py
- browser_app.py
- test_doctor.py
- acceptance/report.py
- test_browser_image_release_workflow.py
- worker.tf
- check_execution_image.py
- Ctx
- publish
- publish
- parse_task_options
- Page
- test_boundaries.py
- JobStatus
- ADR-010: Dynamic dependency provisioning by trusted infrastructure
- with
- with
- with
- with
- floci
- test_checkpoint_expiry.py
- Result
- RepositoryAccessError
- test_e2e_support.py
- test_result_capture_runtime.py
- test_workflow.py
- test_settings_docs.py
- AI Code Change Agent: High-Level Design
- JobRetryableError
- linux-sandbox-acceptance.yml
- test_command_policy.py
- Operations runbook: local commands and troubleshooting
- S2138: dynamic browser access (architecture)
- steps
- esm/package.json
- test_java_prefetch_script_docker.py
- job_crash_worker.py
- ._generate
- Architecture decisions (owner-approved 2026-11-25)
- 7. Docker execution
- ReportState
- ScriptedSteps
- build_reference_tools
- Getting started: setup and run
- Code graph (Graphify)
- safe_prose
- test_node_command_policy.py
- Advanced: the default is fine
- local/main.tf
- ts/package.json
- main
- build_graph
- tests/conftest.py
- Tally
- test_mappings_cli.py
- Docker debugging
- .execute
- execution-image-release.yml
- java-image-release.yml
- AI Code Change Agent
- redact_sensitive
- LoginAttempts
- egress_proxy.py
- test_java_checks_docker.py
- Browser
- FlakyQueue
- Automated Jira-to-draft-PR pipeline
- Node.js execution (JavaScript and TypeScript, npm only)
- GitHub setup (personal access token)
- images
- DeliveryPublishers
- cjs/package.json
- support/__init__.py
- test_java_command_policy.py
- Java execution (Maven only, JDK 21)
- Python execution and documentation research
- Jira webhook setup
- _Text
- scripts/package.json
- docker/__init__.py
- compilerOptions
- Architecture
- Deploy ACCA
- Dynamic dependency provisioning
- How the project works (end to end)
- JavaContainerToolchain
- NodeContainerToolchain
- MultiHub
- _Port
- test_unit_of_work_update.py
- test_run_issue_noprompt.py
- AGENTS.md
- BrowserProvider
- transient.py
- test_a_validation_command_over_the_entry_cap_fails_without_a_repair
- floci
- tree_hash
- .handle
- test_a_dead_intake_whose_request_got_an_attempt_meanwhile_cancels_its_report
- _crash_naming_the_attempt
- _refused_start
- test_check_image_present_reads_the_result_protocol_label
- ADR-012: LLM usage and cost ledger
- ADR-014: Floci as the local AWS emulator
- ADR-015: DynamoDB, SQS and S3 as the application's persistence
- ADR-017: Jira Story attachments as multimodal agent input
- ADR-021: Owner-scoped credentials and Jira-field-authoritative repository selection
- ADR-023: The Jira Summary's keywords select repositories through a mapping table
- ADR-024: Platform-owned test result capture
- retry_delay_seconds
- docker_ready
- test_an_overtaken_last_attempt_resumes_the_recorded_attempt
- reference_sources.yaml
- Architecture documentation
- ADR-013-multi-repository-fan-out.md
- ADR-018: Host-bound browser credentials, a single login POST, screenshots the model can see, browser evidence
- ADR-019: Live PAT repository resolution
- ADR-022: Same-PR review revisions triggered by a Jira comment
- add_member
- ADR-020: Repository registry removed
- provider_override.tf
- aws/.terraform.lock.hcl
- acca-prepare.sh
- webhook-ingress/.terraform.lock.hcl
- Calculator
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
3. `FileChange` - 241 edges
4. `DependencyPolicyError` - 228 edges
5. `CheckStatus` - 207 edges
6. `ArtifactScope` - 183 edges
7. `ChangeOp` - 160 edges
8. `Decision` - 156 edges
9. `CodeChangeAttempt` - 155 edges
10. `CodeChangeSteps` - 152 edges

## Surprising Connections (you probably didn't know these)
- `Decision` --references--> `CodingAgent`  [INFERRED]
  docs/decisions/ADR-012-llm-usage-and-cost-ledger.md → src/ai_code_change_agent/agents/coding/agent.py
- `Optional: investigate a website the issue names` --references--> `browser_login()`  [INFERRED]
  docs/PROJECT-FLOW.md → src/ai_code_change_agent/agents/coding/browser_tools.py
- `20. Combined Python + browser boundary review (policy changes)` --references--> `browser_login()`  [INFERRED]
  docs/S2138-DYNAMIC-BROWSER-ARCHITECTURE.md → src/ai_code_change_agent/agents/coding/browser_tools.py
- `Amendments (2026-11-25, owner-approved)` --references--> `search_docs()`  [INFERRED]
  docs/ARCHITECTURE-DECISIONS.md → src/ai_code_change_agent/agents/coding/tools.py
- `8. Security architecture` --references--> `search_docs()`  [INFERRED]
  docs/architecture/HLD.md → src/ai_code_change_agent/agents/coding/tools.py

## Import Cycles
- None detected.

## Communities (442 total, 102 thin omitted)

### Community 0 - "workspaces/models.py"
Cohesion: 0.02
Nodes (128): Future worker deployment (proposed, not implemented), 7.4.5 Platform test result capture, 7.8 Execution adapters, current_claim(), CommandBlockedError, ProtectedPathError, WorkspaceError, WorkspaceExistsError (+120 more)

### Community 1 - "composition.py"
Cohesion: 0.02
Nodes (94): 15. Known code findings, 2.2 Worker (`worker_app`, `composition.py:517-664`), 2.3 Configuration loading, 2. Composition, Bedrock through Floci (local only): provider `bedrock-floci`, model_supports_attachments(), open_change_service(), build_attachment_collector() (+86 more)

### Community 2 - "typing"
Cohesion: 0.02
Nodes (84): 3.3 Intake job (`code_change.intake`), 3.4 Repository resolution (live, PAT-authorised; no model), 3. Jira intake, Decision, check_repositories(), repository_mappings(), RepositoryAccess, JobLeaseReader (+76 more)

### Community 3 - "CheckKind"
Cohesion: 0.03
Nodes (108): validation_engine(), RepositoryProfile, single_toolchain(), dependency_preparation(), ValidationToolchain, _coverage_record(), _default_toolchains(), _no_adapter() (+100 more)

### Community 4 - "PriceTable"
Cohesion: 0.03
Nodes (84): 6.6 Cost ledger and budget, Bedrock (staging and production), Capture, Limitations, LLM API usage and cost tracking, Persistence and idempotency, Pricing, Provider and model (+76 more)

### Community 5 - "CodeChangeAttempt"
Cohesion: 0.03
Nodes (44): 6.2 Steps (`orchestration/steps.py`), monitor(), MultiRepoBrief, load_verified(), sha256_hex(), store_model(), DeliveryManifest, WorkflowPreconditionError (+36 more)

### Community 6 - "change_store.py"
Cohesion: 0.03
Nodes (57): 9. Durable Jira reporting, ReportClaim, ReportRecord, _approval(), _attempt(), DynamoChangeUnitOfWork, _encode_target(), _listing() (+49 more)

### Community 7 - "DependencyPolicyError"
Cohesion: 0.03
Nodes (91): canonical_json(), DependencyPreparer, inventory_summary(), PythonDependencyToolchain, compact_inventory(), failed_inventory(), InventoryNotice, load_ini() (+83 more)

### Community 8 - "steps.py"
Cohesion: 0.03
Nodes (77): 7.4.2 Outcomes and aggregation, 7.4.3 Repair eligibility and routing, 7.4.7 Tests are opt-in, Decision, build_pull_request(), _option_labels(), pull_request_title(), _result() (+69 more)

### Community 9 - "Table"
Cohesion: 0.04
Nodes (77): Table, _empty_bucket(), pytest_collection_modifyitems(), resources(), pytest_collection_modifyitems(), acli(), cli(), cli_env() (+69 more)

### Community 10 - "FileChange"
Cohesion: 0.04
Nodes (95): Platform test result capture (ADR-024), ChangeOp, FileChange, changeset(), _changed(), changed_paths(), ChangeFocus, touches_test_config() (+87 more)

### Community 11 - "ArtifactScope"
Cohesion: 0.04
Nodes (65): ArtifactRedactionError, ArtifactKind, ArtifactScope, ScopedArtifacts, ArtifactService, prepare_for_storage(), AttachmentCollector, _list() (+57 more)

### Community 12 - "test_coding_agent.py"
Cohesion: 0.06
Nodes (73): main(), AgentRunError, CodingAgent, CodingAgentConfig, StoryAttachment, transient_cause(), test_the_deep_agent_plans_and_implements_inside_the_real_sandbox(), png() (+65 more)

### Community 13 - "AwsClients"
Cohesion: 0.04
Nodes (55): Components, Decision, ArtifactError, ArtifactIntegrityError, ArtifactNotFoundError, ArtifactStorageError, ArtifactTooLargeError, build_artifact_service() (+47 more)

### Community 14 - "test_workspace_limits.py"
Cohesion: 0.03
Nodes (58): 7.7 Workspace limits, meta.json and the reaper, WorkspaceDiskSpaceLowError, WorkspaceFileCountError, WorkspaceLimitError, evaluate(), _in_monitor_thread(), body(), settle() (+50 more)

### Community 15 - "test_run_issue.py"
Cohesion: 0.04
Nodes (72): attachment_preview(), check_environment(), gh_check(), main(), preflight(), keyword_for(), summary_for(), test_run_issue_preflight_prints_the_live_fix_without_registering() (+64 more)

### Community 16 - "docker/dependencies.py"
Cohesion: 0.04
Nodes (21): NodePreparer, DependencyBundle, LockedPackage, NodeProjectFiles, _reap_dependency_orphans(), DockerDependencyPreparer, _freeze(), _remove() (+13 more)

### Community 17 - "test_multirepo.py"
Cohesion: 0.06
Nodes (87): 11.5 Multi-repository parent and child, MultiRepoBlockedError, ChildStatus, ParentStatus, declare(), artifact_service(), AttemptChanges, begin() (+79 more)

### Community 18 - "Coordinator"
Cohesion: 0.04
Nodes (22): 5.6 Job kinds, 8.5 Dead jobs: every DEAD path runs the job kind's hook, ArtifactIntegrityError, WorkflowError, clarification_detail(), ChildContext, Coordinator, parent_report_id() (+14 more)

### Community 19 - "deploy_webhook_lambda_floci.py"
Cohesion: 0.04
Nodes (59): _code(), delete(), deploy(), DeployError, Deployment, _ensure_api(), _ensure_function(), _ensure_role() (+51 more)

### Community 20 - "test_session.py"
Cohesion: 0.05
Nodes (74): words(), secret_variants(), BrowserSessionError, test_a_network_listing_failure_fails_the_session_closed(), test_deeply_nested_runner_output_is_an_invalid_response_not_a_crash(), test_every_docker_network_gateway_and_the_owner_cidrs_reach_the_proxy(), test_more_than_the_inspect_chunk_of_networks_is_covered_and_a_huge_count_fails(), test_session_ids_are_96_bits_and_tmpfs_is_nodev() (+66 more)

### Community 21 - "re"
Cohesion: 0.03
Nodes (71): approval_delete_statements(), test_compose_pins_the_console_to_loopback(), test_terraform_and_bootstrap_enable_the_same_ttl_attributes(), test_terraform_decodes_the_same_schema_files(), allowed(), setting_names(), statements(), test_a_missing_java_manifest_does_not_break_the_plan_while_java_is_off() (+63 more)

### Community 22 - "run"
Cohesion: 0.05
Nodes (82): FakePort, good_capture(), make(), make_open(), run(), test_a_click_that_leaves_the_story_site_blocks_reading_until_reopened(), test_a_failed_login_is_reported_and_attempts_are_limited(), test_a_failed_navigation_leaves_the_page_untrusted() (+74 more)

### Community 23 - "Decision"
Cohesion: 0.07
Nodes (82): TreeEntry, _tree(), Decision, class_source_path(), ClassCounts, _count(), fresh_reports(), _invalid() (+74 more)

### Community 24 - "CheckStatus"
Cohesion: 0.09
Nodes (82): CheckStatus, FakeRunner, _answer(), test_a_base_run_without_a_verdict_is_blocked_never_passed_or_failed(), test_a_base_tree_that_cannot_be_restored_is_blocked(), broken(), test_a_green_script_never_runs_on_the_base(), test_a_reset_that_leaves_the_tree_different_from_the_base_is_blocked_not_run() (+74 more)

### Community 25 - "RepositorySelectionError"
Cohesion: 0.05
Nodes (44): _default_store(), _run(), run_mappings(), normalise_keyword(), parse_declaration(), map_keywords(), MappedRepository, _reference() (+36 more)

### Community 26 - "revision.py"
Cohesion: 0.04
Nodes (21): 6.2.1 Review revision job (`code_change.revise`, ADR-022), CommentReader, PullRequestReader, RevisionConflictError, RevisionStore, can_transition(), newest_delivered(), predecessors() (+13 more)

### Community 27 - "test_login_adapter.py"
Cohesion: 0.06
Nodes (72): 17. Slice 4: credentials, screenshots the model can see, browser evidence (implemented), BrowserEvidenceContext, BrowserEvidenceSink, BrowserToolError, _origin(), SessionPort, b64(), BrokenArtifacts (+64 more)

### Community 28 - "MemoryChanges"
Cohesion: 0.07
Nodes (47): IntakeHandler, MemoryChanges, RepositoryJira, FakeMappings, FakeJira, NoRepositoryJira, UnregisteredRepositoryJira, test_a_newer_profile_replaces_a_stale_one_only_when_no_attempt_is_active() (+39 more)

### Community 29 - "DockerWorkspaceRuntime"
Cohesion: 0.05
Nodes (17): WorkspaceRuntimeError, OwnershipReader, ReapPolicy, DockerWorkspaceRuntime, finish(), kill(), kill(), _empty_directory() (+9 more)

### Community 30 - "test_outcome_classification.py"
Cohesion: 0.05
Nodes (79): is_test_harness_control(), classify(), _code(), _explain(), _explained(), _first_party_names(), is_test_file(), _names_changed_file() (+71 more)

### Community 31 - "test_proxy.py"
Cohesion: 0.05
Nodes (53): BrowserProxy, host_name_addresses(), HostAddresses, HostLookupError, main(), fake_dns(), fetch(), get() (+45 more)

### Community 32 - "test_linux_sandbox_acceptance_script.py"
Cohesion: 0.06
Nodes (62): 7.8.1 Sandbox acceptance and execution image identity, _docker(), engine_facts(), fingerprint(), genuineness_reasons(), image_identity(), main(), _options() (+54 more)

### Community 33 - "BaselineError"
Cohesion: 0.06
Nodes (28): BaselineReaders, OpaqueEntry, ProviderRepository, RepositoryBaselineReader, VerifiedBaseline, BaselineError, BaselineFile, BaselineSource (+20 more)

### Community 34 - "BrowserSession"
Cohesion: 0.07
Nodes (54): BrowserCommandError, BrowserSession, _finish(), _labels(), bodies(), login(), _requirements(), test_a_307_or_308_answer_to_the_login_post_never_repeats_the_password() (+46 more)

### Community 35 - "test_dependency_preparer.py"
Cohesion: 0.07
Nodes (56): WheelVerification, PublishedVerifier, StaticEgress, test_every_dependency_container_shares_the_limits_including_the_ca_reader(), test_resolver_and_installer_carry_cpu_nofile_and_fsize_limits(), test_the_dependency_containers_run_by_the_image_id_they_were_keyed_under(), test_the_installer_may_write_files_larger_than_the_wheel_download_cap(), value_after() (+48 more)

### Community 36 - "Outcome"
Cohesion: 0.07
Nodes (49): 3.2 Dedupe and enqueue (one transaction), DeliveryIdReused, Outcome, PersistenceError, ProcessingStatus, ReceivedDelivery, _comment_taken(), _CommentTaken (+41 more)

### Community 37 - "test_browser_e2e_local.py"
Cohesion: 0.07
Nodes (46): tools(), evidence_context(), framed(), non_get(), _nothing_left_behind(), _requirements(), rig_with(), run_agent() (+38 more)

### Community 38 - "test_workspace_reaper.py"
Cohesion: 0.06
Nodes (43): JobLease, AttemptGetter, AttemptStatusReader, Clock, decide(), Evidence, LeaseState, OwnerState (+35 more)

### Community 39 - "browser/test_evidence.py"
Cohesion: 0.06
Nodes (58): _check_pixel_stream(), _check_png(), _chunk_length_ok(), EvidenceStoreError, _one_line(), safe_page_url(), safe_title(), ScreenshotInvalidError (+50 more)

### Community 40 - "ListBaseline"
Cohesion: 0.06
Nodes (55): WorkspaceStatus, test_exceeding_the_memory_limit_kills_the_command_not_the_host(), baseline(), created(), ListBaseline, spec(), test_a_bundle_under_the_root_is_mounted_read_only_for_validation(), test_other_directories_are_refused() (+47 more)

### Community 41 - "changes.py"
Cohesion: 0.04
Nodes (15): AttemptListing, ChangeStore, ChangeUnitOfWork, CodeChangeRequest, MemoryChangeStore, MemoryChangeUow, _State, assigned() (+7 more)

### Community 42 - "receive.py"
Cohesion: 0.06
Nodes (43): 3.1 Webhook verification (Lambda), adf_text(), _Comment, comment_content_sha256(), comment_event(), _CommentAuthor, CommentEvent, _CommentEvent (+35 more)

### Community 43 - "test_lambda_handler.py"
Cohesion: 0.09
Nodes (60): WebhookHandler, test_a_signed_webhook_is_one_dynamodb_transaction(), http_api_event(), post(), headers(), call(), error_code(), _Exploding (+52 more)

### Community 44 - "DynamoSqsJobQueue"
Cohesion: 0.07
Nodes (20): encode_timestamp(), _code(), _Duplicate, DynamoSqsJobQueue, _ids(), _job_id(), job_id_of_message(), _owned_by() (+12 more)

### Community 45 - "browser_tools.py"
Cohesion: 0.05
Nodes (53): Multi-repository, research and cost guards (2026-11-26), 15. Slice 3: agent tools, Story targets and worker wiring (implemented), 7. Agent tools (smallest surface), AWS access (IAM), Browser destinations (S2138, in progress), Browser tools in the agent (S2138 slice 3, security close-out), Delivery without tests (the default), Java execution (+45 more)

### Community 46 - "DestinationPolicy"
Cohesion: 0.05
Nodes (46): 13. Official documentation checked (and what it changed), _browser_policy(), canonical_host(), DestinationPolicy, _embedded_ipv4(), endpoint_denials(), is_private(), parse_ip() (+38 more)

### Community 47 - "CodeChangeService"
Cohesion: 0.06
Nodes (19): CodeChangeService, retry_concurrent(), actor_allowed(), _approval_payload(), ApprovalAuthority, format_timestamp(), _mac(), ChangeNotFoundError (+11 more)

### Community 48 - "maven_dependencies.py"
Cohesion: 0.06
Nodes (42): decode_inputs(), encode_inputs(), MavenPreparer, project_digest(), project_request(), MavenProjectFiles, classify_maven_failure(), maven_settings_xml() (+34 more)

### Community 49 - "test_queue_stubbed.py"
Cohesion: 0.08
Nodes (44): resolve_failure(), deserialize_item(), _failure_args(), serialize_item(), _single(), on_condition(), on_condition(), claimed() (+36 more)

### Community 50 - "make_rig"
Cohesion: 0.08
Nodes (49): complete_plan_scope(), make_rig(), _container(), durable(), FakePreparer, kinds(), plan_with(), _quality_profile() (+41 more)

### Community 51 - "test_token.py"
Cohesion: 0.05
Nodes (30): add_github_parser(), _document(), _load_settings(), run_github(), _text(), _verify(), GitHubAuthError, rate_limited() (+22 more)

### Community 52 - "source_coverage.py"
Cohesion: 0.05
Nodes (40): _aliases(), _argument(), _checked(), _dotted(), _hides_failure(), _ignored(), _literal(), _may_not_pass() (+32 more)

### Community 53 - "process.py"
Cohesion: 0.04
Nodes (23): target_sites(), DockerBrowserProvider, BrowserLimits, _docker(), Duplex, _ProcessDuplex, reap_orphans(), dead() (+15 more)

### Community 54 - "run_launcher"
Cohesion: 0.08
Nodes (57): LauncherRun, run_launcher(), frame_of(), test_a_collect_only_configuration_executes_nothing(), test_a_fabricated_summary_after_the_session_is_ignored(), test_a_hookwrapper_rewriting_reports_is_a_known_forgery(), test_a_large_output_cannot_push_the_frame_away(), test_a_test_error_is_recorded_as_error() (+49 more)

### Community 55 - "test_dependency_inventory.py"
Cohesion: 0.08
Nodes (62): LockfileRecord, inventory_repository_tree(), _bytes(), _codes(), _config(), _dump(), _excluded(), inventory_dependency_files() (+54 more)

### Community 56 - "PlaywrightDriver"
Cohesion: 0.06
Nodes (10): _changes_state(), _host_of(), _origin_of(), _origin_path(), PlaywrightDriver, _port_of(), _request_target(), RunnerError (+2 more)

### Community 57 - "agent.py"
Cohesion: 0.05
Nodes (27): _part_size(), request_bytes(), _without(), StoryAttachmentNote, count_tokens(), media_block(), summarization_token_counter(), pdf() (+19 more)

### Community 58 - "templates.py"
Cohesion: 0.05
Nodes (47): Tests are opt-in (2026-12-11, replaces the 2026-12-09 task options), When it runs, ProfileReader, CommandSpec, Indexing, Limits, _Strict, builtin_profile() (+39 more)

### Community 59 - "publisher.py"
Cohesion: 0.08
Nodes (26): 7.3 Workspace baseline (no git clone), 8. GitHub integration, DeliveryError, opaque_conflict(), opaque_reason(), DeliveryReceipt, DeliveryRequest, DeliveryStep (+18 more)

### Community 60 - "test_baseline_reader.py"
Cohesion: 0.08
Nodes (56): blob_bytes(), commit(), git(), reader_rig(), ReaderRig, fails(), listing(), prefix() (+48 more)

### Community 61 - "test_pytest_env.py"
Cohesion: 0.06
Nodes (40): 7.4.1 Pytest plugins, dependency_args(), _bundled_plugins(), _pytest11(), pytest_env(), _release(), _repository_mentions(), container_env() (+32 more)

### Community 62 - "test_browser_e2e_offline.py"
Cohesion: 0.06
Nodes (38): anthropic_over_fake_http(), FakeSession, image_sha(), OfflineProvider, passwords(), scope_of(), status(), store() (+30 more)

### Community 63 - "jira/errors.py"
Cohesion: 0.06
Nodes (27): Flow, run(), JiraAuthenticationError, JiraIntegrationError, JiraInvalidIssueReferenceError, JiraIssueNotFoundError, JiraPermissionError, JiraRateLimitError (+19 more)

### Community 64 - "test_operations.py"
Cohesion: 0.06
Nodes (32): _ExecutorCostQuery, FakeChanges, FakeQueue, FakeStores, local(), run(), _Sts, test_a_decision_wakes_the_workflow_through_the_dynamodb_job_queue() (+24 more)

### Community 65 - "DependencyFailureCode"
Cohesion: 0.08
Nodes (53): _bound(), _check_engines(), detect_node_project(), has_check_script(), _json_object(), _lower(), _names(), _next() (+45 more)

### Community 66 - "usage_store.py"
Cohesion: 0.05
Nodes (36): AttemptPointers, decode_decimal(), encode_decimal(), _AlreadyRecorded, _AttemptInfo, _bool(), _cost_text(), _Joins (+28 more)

### Community 67 - "ImplementationPlan"
Cohesion: 0.05
Nodes (31): 4.7 Checkpoints and S3 offload, 6.4 The Deep Agent, 9.4 Configuration (approved), Compatibility test, AgentRunUsage, ImplementationPlan, ImplementationReport, PlannedChange (+23 more)

### Community 68 - "test_slice5_security_fixes.py"
Cohesion: 0.06
Nodes (48): 14. Slice 2: the browser runtime (implemented and verified on real Docker), test_credentials_are_scrubbed_from_every_output_the_page_can_influence(), driver(), test_a_malformed_request_url_is_aborted(), test_the_runner_scrubs_each_encoded_form_from_output(), code_of(), decide(), driver_with_context() (+40 more)

### Community 69 - "attachments.py"
Cohesion: 0.05
Nodes (40): media_tokens(), AttachmentInput, _note(), Budget, Candidate, check_content(), check_metadata(), context_budget_reason() (+32 more)

### Community 70 - "changes/models.py"
Cohesion: 0.07
Nodes (32): ActiveAttemptError, ApprovalRequiredError, ChangeError, ChangeValidationError, InvalidTransitionError, StaleApprovalError, ApprovalDecision, ApprovalGate (+24 more)

### Community 71 - "ReferenceRefusedError"
Cohesion: 0.06
Nodes (37): ReferenceDocument, ReferenceRefusedError, address_is_public(), HttpReferenceFetcher, _resolve(), fetcher(), ok(), test_a_configured_redirect_limit_is_honoured() (+29 more)

### Community 72 - "_Scanner"
Cohesion: 0.07
Nodes (16): ExcludedPath, _Facts, InventoryReader, _join(), _load_json(), _load_toml(), _manifest_root(), _manifest_type() (+8 more)

### Community 73 - "subprocess"
Cohesion: 0.08
Nodes (43): docker(), main(), SubprocessRunner, _docker_run(), inspect(), _java_sandbox(), mounts(), networks() (+35 more)

### Community 74 - "test_credentials.py"
Cohesion: 0.11
Nodes (56): load_credentials(), code_of(), doc(), entry(), load_doc(), test_a_directory_instead_of_a_file_is_refused(), test_a_duplicate_host_inside_one_entry_is_refused(), test_a_fifo_is_not_a_regular_file() (+48 more)

### Community 75 - "JiraIssue"
Cohesion: 0.06
Nodes (22): 10. Local POC demo on Floci, JiraAttachment, JiraCommentList, JiraCustomField, JiraIssue, JiraProject, JiraRichText, JiraUser (+14 more)

### Community 76 - "DynamoMultiRepoStore"
Cohesion: 0.09
Nodes (30): snapshot(), ReportClaim, ReportState, _child_values(), DynamoMultiRepoStore, _in(), _Refused, all_items() (+22 more)

### Community 77 - "targets.py"
Cohesion: 0.07
Nodes (52): StoryBrowserTarget, valid_host_name(), BrowserTarget, _canonical_target_host(), extract_targets(), _label_before(), normalize_url(), NormalizedUrl (+44 more)

### Community 78 - "shutil"
Cohesion: 0.07
Nodes (33): docker_ready(), MavenDependencyToolchain, encode_inputs(), _names(), NodeDependencyToolchain, NodeLock, _listing(), _ok() (+25 more)

### Community 79 - "DockerSandbox"
Cohesion: 0.04
Nodes (25): 6.5 Model providers, 6.7 Tracing, 6. Agent orchestration, Revision slots (2026-12-08), 4. Issue attachments: skipped files and attachment failures, Failure policy, Known live-provider limits (not verified live), Multimodal Jira attachments (design) (+17 more)

### Community 80 - "operations.py"
Cohesion: 0.05
Nodes (26): 6.3 Approvals, issue_status(), resolve_declared(), _actor(), _approver(), ApproverIdentityError, _changes(), _costs() (+18 more)

### Community 81 - "httpx"
Cohesion: 0.08
Nodes (43): classify(), GitHubRateLimitedError, http_date_epoch(), _int_header(), requests_left(), response_message(), retry_after_seconds(), _connect() (+35 more)

### Community 82 - "keys.py"
Cohesion: 0.09
Nodes (46): active_attempt_guard(), agent_thread(), approval(), approval_prefix(), approval_revocation(), approval_revocation_pk(), approval_use(), approval_use_pk() (+38 more)

### Community 83 - "test_worker.py"
Cohesion: 0.07
Nodes (38): BeatScriptQueue, _dead(), job(), MemoryQueue, _ok(), _retry(), _RetryAfter, _slow() (+30 more)

### Community 84 - "json"
Cohesion: 0.06
Nodes (37): 1. What is proven locally, 2. Service-to-component map, 3. What a real deployment still needs (needs approval), 4. Floci gaps to remember, AWS deployment readiness, Cost (summary), _as_list(), _requirements() (+29 more)

### Community 85 - "cli.py"
Cohesion: 0.07
Nodes (35): build_event(), check_story(), describe_response(), fetch_issue(), main(), printable(), RefusedError, require_loopback() (+27 more)

### Community 86 - "AttemptStatus"
Cohesion: 0.10
Nodes (43): AttemptStatus, _patch_baseline_files(), FakeNodePreparer, _node_rig(), _plan(), _sandbox_commands(), test_a_check_already_red_before_the_change_ends_blocked_without_a_repair(), test_a_check_green_before_the_change_is_failed_and_repaired() (+35 more)

### Community 87 - "StoryContext"
Cohesion: 0.08
Nodes (43): Do the role and description reach the agent?, StoryContext, _attachments_text(), _browser_block(), implementation_system(), implementation_task(), _known(), _multi_repo_block() (+35 more)

### Community 88 - "test_revision_dynamo.py"
Cohesion: 0.08
Nodes (38): 4.3 Entities and key patterns, revision(), revision_slot(), DynamoRevisionStore, _opt_str(), _refused(), _Refused, revision_from_item() (+30 more)

### Community 89 - "test_lambda_package.py"
Cohesion: 0.07
Nodes (37): application_files(), archive_contents(), build_package(), check_no_secret_names(), collect_site_files(), _install_dependencies(), main(), module_closure() (+29 more)

### Community 90 - "LocalFilesystemArtifactStore"
Cohesion: 0.06
Nodes (20): StoredArtifact, LocalFilesystemArtifactStore, _private_dir(), _write_new(), artifacts(), artifacts(), backdoor(), files_of() (+12 more)

### Community 91 - "GitHubTokenAuth"
Cohesion: 0.06
Nodes (23): GitHubTokenAuth, GitHubRequestBudgetError, job_grants(), _body(), _error(), _forbidden(), GitHubRepositoryClient, _grant_page() (+15 more)

### Community 92 - "test_review_fixes.py"
Cohesion: 0.07
Nodes (39): _body_length(), parse_request(), split_authority(), artifacts(), big(), Captures, chunk(), crafted_png() (+31 more)

### Community 93 - "repair.py"
Cohesion: 0.07
Nodes (34): find_secrets(), redact_text(), SecretFinding, storable_text(), _check_detail(), error_head(), _failed_commands(), failing_tests() (+26 more)

### Community 94 - "MetadataVerifier"
Cohesion: 0.07
Nodes (30): attested_files(), _https_fetch(), _is_tls_failure(), MetadataVerifier, published_hashes(), trust_context(), fetcher(), json_page() (+22 more)

### Community 95 - "test_source_coverage.py"
Cohesion: 0.12
Nodes (42): coverage(), delete(), mod(), new(), passing(), run(), plan(), test_a_changed_module_imported_by_a_passing_test_passes() (+34 more)

### Community 96 - "pathlib"
Cohesion: 0.07
Nodes (24): AcceptanceCommandError, AcceptanceError, CommandResult, checkbox_state(), document_hashes(), _cases(), CommandRunner, _commands() (+16 more)

### Community 97 - "test_provider_payloads.py"
Cohesion: 0.05
Nodes (23): _is_bad_request(), _is_request_too_large(), _log_attachments_sent(), request_size(), task_message(), document_name(), request_limit(), test_a_story_without_attachments_has_no_attachment_section() (+15 more)

### Community 98 - "ProcessResult"
Cohesion: 0.06
Nodes (37): ProcessResult, answer(), honest_response(), _launcher(), launcher_module(), payload(), runs_tests(), work_tree_edited() (+29 more)

### Community 99 - "test_branch_format.py"
Cohesion: 0.07
Nodes (37): DeliveryTarget, PullRequestSpec, branch_name(), checked_branch_format(), _fill(), is_delivery_branch(), _valid_ref(), valid_default_branch() (+29 more)

### Community 100 - "test_java_image.py"
Cohesion: 0.08
Nodes (38): _image(), _dockerfile(), _inspect(), _manifests(), Probe, _prod(), _s(), _start() (+30 more)

### Community 101 - "lambda_handler.py"
Cohesion: 0.06
Nodes (31): 12.2 Cross-field rules (`core/config.py:343-453`), 1.1 Package tree, 1.2 Entry points, 1. Repository and module architecture, 2.1 Webhook Lambda (`ingress`), ADR-016: Native Lambda webhook ingress behind an API Gateway HTTP API, Consequences, Context (+23 more)

### Community 102 - "publish_rig"
Cohesion: 0.11
Nodes (42): Fault, publish_rig(), posts(), test_a_branch_that_exists_with_another_commit_is_never_overwritten(), test_a_change_touching_an_opaque_path_is_refused_before_any_write(), test_a_changed_file_whose_remote_bytes_differ_is_refused(), test_a_closed_or_merged_pull_request_for_the_branch_is_a_conflict(), test_a_commit_response_with_another_tree_is_a_tree_mismatch() (+34 more)

### Community 103 - "sandbox.py"
Cohesion: 0.07
Nodes (21): sandbox_run_argv(), SandboxLimits, SandboxManager, _docker(), docker_ready(), test_a_bundled_plugin_runs_async_tests_in_validation_and_the_sandbox(), box(), _docker() (+13 more)

### Community 104 - "fs.py"
Cohesion: 0.06
Nodes (22): _exact(), wrapper(), _has_exact_case(), InvalidChangeError, UnsupportedEntryError, _chmod_dir_nofollow(), delete_file(), _disk_bytes() (+14 more)

### Community 105 - "Rig"
Cohesion: 0.08
Nodes (21): recovery_for(), RetryQueue, worker_for(), RecordingPublisher, Rig, automatic_rig(), failing_validation(), FailingReporter (+13 more)

### Community 106 - "test_node_image.py"
Cohesion: 0.08
Nodes (34): _dockerfile(), _fresh_manifest_cache(), _inspect(), _manifests(), Probe, _prod(), _s(), _start() (+26 more)

### Community 107 - "delivered"
Cohesion: 0.10
Nodes (39): delivered(), RevisionPublisher, test_a_blocked_revision_leaves_the_pull_request_untouched_and_spends_no_repair(), test_a_closed_or_merged_pull_request_is_refused(), test_a_comment_whose_author_differs_from_the_signed_event_is_refused(), test_a_crash_after_the_attempt_started_resumes_it_and_never_starts_another(), test_a_dead_job_after_the_attempt_started_ends_and_reports_it(), test_a_deleted_or_invisible_comment_is_refused() (+31 more)

### Community 108 - "argparse"
Cohesion: 0.09
Nodes (21): main(), DotenvFile, empty_is_unset_keys(), Entry, _env_name(), EnvFileError, forbidden_when_deployed(), _markers() (+13 more)

### Community 109 - "Job"
Cohesion: 0.08
Nodes (12): Job, _cancelled_by(), _code(), _correlation_ids(), _lost(), Worker, Tracker, test_a_dead_hook_cut_off_by_the_maintenance_budget_counts_as_a_failure() (+4 more)

### Community 110 - "uuid"
Cohesion: 0.08
Nodes (25): declarations_for(), safe_detail(), Hub, repo(), Changes, coordinator(), hub(), no_token() (+17 more)

### Community 111 - "ArtifactMeta"
Cohesion: 0.10
Nodes (7): ArtifactMeta, ArtifactStore, _prefix(), S3Backdoor, TestS3StoreContract, ArtifactBackdoor, ArtifactStoreContract

### Community 112 - "test_collector_hardening.py"
Cohesion: 0.13
Nodes (33): AttachmentBundle, artifacts(), att(), collector(), issue(), limits(), manifest(), Reader (+25 more)

### Community 113 - "test_publisher_revision.py"
Cohesion: 0.09
Nodes (29): DeliveryOutcome, commit_identity(), CommitIdentity, client(), handle(), PublishRig, commits(), settings() (+21 more)

### Community 114 - "test_workflow_browser.py"
Cohesion: 0.10
Nodes (33): browser_for_phase(), _target_hosts(), _events(), test_a_cleanup_failure_after_the_agent_finished_is_still_closed_and_finished(), test_a_finished_run_logs_started_with_sorted_hosts_then_closed(), test_a_session_that_cannot_start_logs_neither_started_nor_closed(), test_an_agent_failure_is_logged_as_not_finished_and_still_propagates(), test_nothing_is_logged_without_a_provider_or_targets() (+25 more)

### Community 115 - "test_dependency_selection.py"
Cohesion: 0.11
Nodes (42): discover(), _names(), _refused(), test_a_conflict_between_requirements_and_pyproject_groups_surfaces(), test_a_dependency_bearing_or_unparseable_setup_cfg_alone_blocks(), test_a_dev_only_requirements_file_keeps_the_pyproject_selection(), test_a_hostile_setup_cfg_line_is_parsed_in_linear_time(), test_a_huge_dotted_key_is_refused_quickly() (+34 more)

### Community 116 - "recorded_prs"
Cohesion: 0.08
Nodes (32): draft_pr_lines(), final_lines(), Plan, recorded_prs(), RecordedPr, _run(), Snapshot, summary() (+24 more)

### Community 117 - "test_llm_provider.py"
Cohesion: 0.10
Nodes (32): _build(), build_chat_model(), _floci_bedrock(), bedrock(), floci_bedrock(), s(), test_an_empty_bedrock_endpoint_means_real_bedrock(), test_anthropic_builds_the_claude_api_model_without_a_network_call() (+24 more)

### Community 118 - "test_result_capture.py"
Cohesion: 0.11
Nodes (40): extract_frame(), output(), _remove_frames(), _strip_partial_header(), node_hash(), _base(), _focus(), _node() (+32 more)

### Community 119 - "make_client"
Cohesion: 0.09
Nodes (29): make_client(), _get(), test_backoff_is_capped(), test_connection_error_retried_then_unavailable(), test_logs_never_contain_secrets(), test_malformed_json(), test_non_json_content_type_rejected(), test_non_object_json_rejected() (+21 more)

### Community 120 - "os"
Cohesion: 0.07
Nodes (21): encode_frame(), _fail(), _final(), id_hash(), id_key(), ids_digest(), _inside(), main() (+13 more)

### Community 121 - "Rejection"
Cohesion: 0.11
Nodes (38): Rejection, _cand(), _cand(), _check(), _limits(), test_8000_pixels_per_side_is_the_inclusive_limit(), test_a_truncated_or_pointerless_pdf_is_corrupt(), test_a_zero_dimension_image_is_corrupt() (+30 more)

### Community 122 - "test_result_capture_fix_wave2.py"
Cohesion: 0.12
Nodes (36): id_hashes(), _baseline(), _collect(), _extract(), _partial(), test_a_baseline_with_collection_errors_keeps_the_files_that_collected(), test_a_change_that_repairs_a_collection_error_passes(), test_a_changed_plugin_file_or_an_incomplete_plugin_list_forces_the_check() (+28 more)

### Community 123 - "test_dead_jobs.py"
Cohesion: 0.11
Nodes (26): attempt_in(), dead(), durable_intake(), FakeChild, FakeCoordinator, FakeStore, FlakyStore, Recorded (+18 more)

### Community 124 - "aws_lambda_function.webhook"
Cohesion: 0.09
Nodes (43): aws_apigatewayv2_api.webhook, aws_apigatewayv2_integration.webhook, aws_apigatewayv2_route.jira, aws_apigatewayv2_stage.default, aws_cloudwatch_log_group.function, aws_iam_role_policy.webhook, aws_iam_role_policy.webhook_secret, aws_iam_role.webhook (+35 more)

### Community 125 - "mapper.py"
Cohesion: 0.10
Nodes (32): _full_jitter(), _custom_field(), _is_option(), map_attachments(), map_issue(), map_project(), map_user(), _name() (+24 more)

### Community 126 - "finished_parent"
Cohesion: 0.07
Nodes (24): _adf(), _adf_text(), _classify(), CommentResult, JiraOutcomeReporter, _retry_after(), jira_reporter(), test_adf_always_has_a_block_node_even_for_blank_text() (+16 more)

### Community 127 - "org.junit.jupiter.api.Test"
Cohesion: 0.06
Nodes (14): Calculator, CalculatorTest, Calculator, CalculatorTest, Calculator, CalculatorTest, Calculator, CalculatorTest (+6 more)

### Community 128 - "test_slice4_config.py"
Cohesion: 0.11
Nodes (29): build_browser_provider(), settings(), test_a_deployment_that_configured_no_browser_image_starts_without_a_browser(), test_an_issue_without_a_website_never_needs_the_browser_image(), test_the_browser_is_on_by_default(), clean_environment(), settings(), test_a_credentials_file_with_wrong_permissions_stops_start_up() (+21 more)

### Community 129 - "test_reference_hosts.py"
Cohesion: 0.10
Nodes (33): host_allowed(), _hosts(), load_reference_sources(), normalize_host(), ReferenceSources, hop(), _public(), site() (+25 more)

### Community 130 - "FakeDriver"
Cohesion: 0.14
Nodes (26): FakeDriver, one(), req(), run(), test_bad_arguments(), test_bad_ids_are_invalid_request_with_null_id(), test_close_ends_the_loop_and_later_requests_are_not_answered(), test_driver_errors_keep_their_code() (+18 more)

### Community 131 - "test_revision_slots.py"
Cohesion: 0.12
Nodes (31): before_start(), _overlapped(), _set(), test_a_change_before_the_agent_starts_runs_no_model_and_spends_no_slot(), test_a_crash_before_the_record_names_its_attempt_adopts_that_attempt(), test_a_dead_job_before_the_agent_releases_the_reservation_once(), test_a_duplicate_job_of_a_refused_revision_changes_nothing(), test_a_failed_attempt_whose_report_was_lost_is_reported_on_resume() (+23 more)

### Community 132 - "test_reference_search.py"
Cohesion: 0.10
Nodes (24): SearchHit, SearchResult, AnthropicDocumentSearch, _secondary(), FakeMessages, FakeSearcher, provider(), result_block() (+16 more)

### Community 133 - "node.py"
Cohesion: 0.08
Nodes (19): Execution adapters (2026-12-09), project_request(), DependencyToolchain, ExecutionAdapter, java_adapter(), node_adapter(), python_adapter(), FakeDocker (+11 more)

### Community 134 - "ConfigurationError"
Cohesion: 0.08
Nodes (29): Branch names, Configuration (environment contract), Local only: not settings, Repository mapping and the GitHub token, Settings you set, 19. Browser image release identity (implemented; the manifest `release/browser-image.json` is committed), _browser_image(), browser_in_use() (+21 more)

### Community 135 - "aws_local_test.py"
Cohesion: 0.10
Nodes (20): check(), check_instance(), check_resources(), check_sandbox(), check_webhook_to_worker(), post(), check_worker(), Instance (+12 more)

### Community 136 - "test_dependency_manifests.py"
Cohesion: 0.12
Nodes (36): discover_repository_dependencies(), discover_dependencies_from_files(), _reqs(), test_a_constraint_incompatible_with_a_requirement_is_a_conflict(), test_an_unsafe_lock_wins_over_an_unobtainable_target(), test_discover_dependencies_from_files_and_merge(), test_in_memory_mapping_reader_dot_slash_normalization(), test_in_memory_mapping_reader_limits_utf8_and_missing_include() (+28 more)

### Community 138 - "ChangeConflictError"
Cohesion: 0.09
Nodes (9): 5.1 Unit of work, ChangeConflictError, ConcurrentModificationError, _attempt_refused(), failure(), DynamoChangeStore, conflicting(), conflict() (+1 more)

### Community 139 - "test_transient_step_errors.py"
Cohesion: 0.11
Nodes (27): agent_error(), anthropic_status(), at_deliver_github_read(), at_implement_model(), at_implement_store(), at_plan_jira(), at_plan_model(), at_prepare() (+19 more)

### Community 140 - "test_portable_paths.py"
Cohesion: 0.12
Nodes (30): find_repository_root(), ensure_private_root(), checkout(), make_checkout(), notes(), settings(), test_a_dangling_var_symlink_is_not_replaced(), test_a_fresh_clone_gets_a_private_var_and_a_usable_workspace_root() (+22 more)

### Community 141 - "validation/test_evidence.py"
Cohesion: 0.08
Nodes (16): attribute(), baseline_tests(), BaselineTests, paths(), created_files_status(), defines_tests(), Extraction, FrameOutcomes (+8 more)

### Community 142 - "test_change_store_dynamo.py"
Cohesion: 0.12
Nodes (27): attempt_at_plan_approval(), calls(), collection(), seed_request(), service(), StepClock, test_a_base_commit_change_is_refused(), test_a_lost_race_on_the_attempt_is_a_concurrent_modification() (+19 more)

### Community 143 - "test_intake_resolution.py"
Cohesion: 0.13
Nodes (21): live_resolver(), repo_state(), ScriptedAccess, mapping_item(), Intake, Jira, repositories(), test_a_damaged_stored_snapshot_is_refused_once_and_never_re_resolved() (+13 more)

### Community 144 - "test_execution_image.py"
Cohesion: 0.10
Nodes (25): _dockerfile(), FakeDocker, LabelledDocker, launcher_protocol(), _run(), _settings(), test_an_image_built_before_the_result_protocol_is_outdated_and_rebuilt(), test_an_image_with_the_current_protocol_is_present_and_not_rebuilt() (+17 more)

### Community 145 - "test_makefile.py"
Cohesion: 0.13
Nodes (30): _cli(), _parsed(), _phony(), _recipe(), _repo_make(), _targets(), test_acceptance_cleans_up_on_any_exit(), test_approval_key_prints_a_new_key_and_writes_nothing() (+22 more)

### Community 146 - "DurableJiraReporter"
Cohesion: 0.08
Nodes (4): 5.7 Dead hooks and maintenance, DurableJiraReporter, JiraReportStore, _Missing

### Community 147 - "score.py"
Cohesion: 0.13
Nodes (28): _junit(), _terraform(), GateResult, GateSpec, _block(), blocked(), Case, _file_of() (+20 more)

### Community 149 - "java_coverage.py"
Cohesion: 0.09
Nodes (21): add(), paths(), is_java_test_path(), classify(), evaluate(), _listed(), mentions(), needs_test_sources() (+13 more)

### Community 150 - "test_login_runner.py"
Cohesion: 0.08
Nodes (20): granted(), post(), PostRoute, test_a_route_decision_that_raises_is_a_refusal_never_a_hang(), test_a_valid_login_reaches_the_driver_with_the_default_timeout(), test_get_and_head_still_work_while_a_grant_is_open(), test_login_arguments_are_validated_and_errors_never_echo_values(), test_no_grant_expired_grant_and_used_grant_mean_read_only() (+12 more)

### Community 151 - "test_aws_clients.py"
Cohesion: 0.09
Nodes (14): 8.2 Flows, AWS services (DynamoDB, SQS, S3), client_config(), heartbeat_config(), capture(), before_send(), local_settings(), _Raw (+6 more)

### Community 152 - "browser/runner.py"
Cohesion: 0.08
Nodes (21): ErrorCode, redact(), _cookie_domain_matches(), _error(), _fixed_point(), _handle(), _key_names(), _line() (+13 more)

### Community 153 - "test_execution_release_candidate.py"
Cohesion: 0.12
Nodes (25): _browser_runtime(), build_candidate(), CandidateError, _inspect(), main(), _run_chrome(), browser_docker(), docker() (+17 more)

### Community 154 - "test_delivery_without_tests.py"
Cohesion: 0.14
Nodes (28): commit_message(), check(), compiled(), compiler(), manifest_of(), refusals(), test_a_body_over_the_size_limit_is_still_rejected(), test_a_changed_test_file_fails_before_anything_runs() (+20 more)

### Community 155 - "test_the_whole_pipeline_survives_a_crash_a_lost_message_and_a_large_checkpoint"
Cohesion: 0.10
Nodes (21): build_change_service(), all_s3_objects(), assert_token_never_stored(), change_items(), deliver_twice(), depth(), refused_at_intake(), Rig (+13 more)

### Community 156 - "test_resolver_tls.py"
Cohesion: 0.13
Nodes (26): classify_resolver_failure(), corporate_ca_certificates(), ca_file(), _env(), FakeDocker, _mounts(), _pem_certificate(), _preparer() (+18 more)

### Community 157 - "test_java_image_docker.py"
Cohesion: 0.09
Nodes (23): check_image_present(), _docker(), docker_ready(), _exec(), sandbox(), test_a_python_image_is_never_taken_for_the_java_image(), test_the_container_environment_is_the_toolchain_environment(), test_the_effective_controls_are_recorded_for_the_linux_acceptance_run() (+15 more)

### Community 158 - "safety.py"
Cohesion: 0.14
Nodes (24): GitInfo, credentials_are_dummy(), _git(), inspect_safety(), _load(), _place(), _primary(), read_git() (+16 more)

### Community 159 - "test_image_identity.py"
Cohesion: 0.08
Nodes (17): _has_digest(), image_identity_state(), _parse(), docker_client_env(), image_label(), Docker, test_a_different_image_id_is_a_mismatch(), test_a_digest_reference_must_be_among_the_local_image_repo_digests() (+9 more)

### Community 160 - "test_pipeline_floci.py"
Cohesion: 0.10
Nodes (20): docker(), Resources, KillOnFirstCall, main(), child_implementation_script(), _fresh_cli_settings(), rig(), sandboxes_of() (+12 more)

### Community 161 - "json_response"
Cohesion: 0.15
Nodes (30): comment_payload(), comments_page(), json_response(), handler(), _reader(), test_bad_comment_page_shape(), test_comment_total_cap_marks_truncation(), handler() (+22 more)

### Community 162 - "test_engine_fix_wave.py"
Cohesion: 0.16
Nodes (27): _hiding(), test_a_change_that_repairs_a_baseline_collection_error_passes(), answer(), test_a_hook_added_to_a_helper_module_is_compared_with_the_baseline(), test_a_module_named_in_pytest_plugins_is_compared_with_the_baseline(), test_a_plain_source_change_still_needs_no_baseline(), _cmd(), collect() (+19 more)

### Community 163 - "aws/outputs.tf"
Cohesion: 0.10
Nodes (32): aws_cloudwatch_log_group.worker, aws_cloudwatch_metric_alarm.jobs_dlq, aws_dynamodb_table.this, aws_iam_role_policy.worker, aws_s3_bucket_lifecycle_configuration.this, aws_s3_bucket_public_access_block.this, aws_s3_bucket_server_side_encryption_configuration.this, aws_s3_bucket.this (+24 more)

### Community 164 - "pytest"
Cohesion: 0.12
Nodes (26): count_calls(), item(), test_100_items_commit_and_the_101st_is_refused_before_any_call(), test_a_token_replay_applies_once(), test_cancellation_at_index_2_of_3_writes_nothing(), test_commit_conditions_every_item_a_decision_read(), test_deletes_are_version_or_existence_conditioned(), test_explicit_checks_and_guarded_creates_map_to_their_errors() (+18 more)

### Community 165 - "test_verify_cli.py"
Cohesion: 0.10
Nodes (19): add_acceptance_parser(), build_parser(), add_mappings_parser(), add_parsers(), _reason(), hub(), run(), settings() (+11 more)

### Community 166 - "test_a_rate_limited_reference_stores_nothing_and_retries_the_intake_job"
Cohesion: 0.08
Nodes (16): _clean_ref(), _parse(), _split_refs(), annotations(), mappings_of(), selected(), _never(), Resolver (+8 more)

### Community 167 - "test_blocked_validation.py"
Cohesion: 0.13
Nodes (21): assert_blocked_without_delivery(), bad(), FailingAfterImplementation, implement(), kinds(), on_test(), run(), rig_with() (+13 more)

### Community 168 - "test_settings.py"
Cohesion: 0.13
Nodes (28): s(), test_a_deployed_worker_or_cli_loads_without_the_webhook_keys(), test_a_shells_aws_variables_never_configure_the_application(), test_aws_defaults_name_the_local_resources(), test_aws_resource_names_are_validated(), test_configured_github_outside_development_and_test_requires_a_manual_final_gate(), test_cost_settings_are_read_from_the_environment(), test_cost_settings_default_to_the_documented_values() (+20 more)

### Community 169 - "test_checkpointer_dynamo.py"
Cohesion: 0.11
Nodes (12): _blob_graph(), BlobState, _config(), env(), Env, _payload(), test_checkpoints_expire_after_the_configured_retention(), test_floci_enforces_the_dynamodb_item_size_limit() (+4 more)

### Community 170 - "CommentJira"
Cohesion: 0.14
Nodes (25): marker(), report_text(), test_a_stale_claim_is_recovered_once_and_concurrent_claims_get_one_winner(), CommentJira, Rig, test_a_200_posts_once_with_the_marker_and_settles_posted(), test_a_429_waits_retry_after_then_posts_after_checking_for_the_marker(), test_a_comment_by_someone_else_carrying_the_marker_does_not_suppress_the_report() (+17 more)

### Community 171 - "ManifestError"
Cohesion: 0.08
Nodes (18): _java_release_manifest(), _node_release_manifest(), _ImageManifest, JavaReleaseManifest, _load(), load_java_release_manifest(), load_node_release_manifest(), ManifestError (+10 more)

### Community 172 - "test_browser_release.py"
Cohesion: 0.17
Nodes (23): load_browser_release_manifest(), _fresh_cache(), _image_of(), _manifest(), Probe, _settings(), _start(), test_a_local_image_that_is_not_the_approved_artifact_is_refused() (+15 more)

### Community 173 - "ResolverEgress"
Cohesion: 0.11
Nodes (17): egress_hosts(), ResolverEgress, _index_reachable(), _ok(), _requirements(), test_a_proxy_left_by_a_sigkilled_worker_is_removed_by_the_next_route(), test_resolver_route_allows_only_the_index_through_the_proxy(), test_the_resolver_egress_proxy_is_bounded_in_cpu_swap_and_open_files() (+9 more)

### Community 174 - "workflow.py"
Cohesion: 0.09
Nodes (14): FakeReporter, FakeSandbox, FakeSandboxes, StaticProfiles, StubReader, _java_rig(), test_a_maven_project_discovers_and_prepares_its_bundle_without_any_task_option(), test_an_unsupported_java_project_is_blocked_before_any_agent_work() (+6 more)

### Community 175 - "FakeContext"
Cohesion: 0.07
Nodes (7): FakeBrowser, FakeContext, FakeGuard, _Loc, __aenter__(), _targets(), test_a_second_submit_url_with_another_or_state_changing_query_is_refused()

### Community 176 - "test_graphify_hook.py"
Cohesion: 0.20
Nodes (22): repo(), Repo, runs(), test_added_renamed_and_deleted_files_are_reflected(), test_check_fails_when_graphify_fails(), test_check_passes_when_fresh_and_fails_when_stale(), test_commit_all_flag_includes_the_refreshed_graph(), test_commit_without_source_changes_does_not_rebuild() (+14 more)

### Community 177 - "browser_proxy.py"
Cohesion: 0.09
Nodes (12): _close(), close_response_head(), default_gateways(), _Flow, forward_head(), is_upgrade(), log(), _pipe() (+4 more)

### Community 178 - "test_maven_project.py"
Cohesion: 0.16
Nodes (26): _check_well_formed(), detect_maven_project(), MavenProject, _pom_paths(), _refuse(), _too_large(), refused(), repo() (+18 more)

### Community 179 - "test_model_fallback.py"
Cohesion: 0.14
Nodes (19): tool(), build_fallback_model(), answer(), down(), note(), plan_answer(), provider(), respond() (+11 more)

### Community 180 - "WorkflowState"
Cohesion: 0.17
Nodes (4): Nodes, _out(), WorkflowSteps, WorkflowState

### Community 181 - "test_agent_integration.py"
Cohesion: 0.10
Nodes (17): AgentPhase, story(), test_a_multi_repository_run_is_told_what_the_other_repositories_are_for(), test_a_single_repository_run_is_told_what_its_repository_is_for(), test_nothing_is_added_without_a_mapping(), build(), captured(), _Session (+9 more)

### Community 182 - "test_jira_attachments.py"
Cohesion: 0.10
Nodes (15): BasicAuthenticator, _att(), _raw(), _reader(), test_attachment_metadata_is_kept_and_urls_are_dropped(), test_download_errors_map_to_jira_errors(), test_download_refuses_a_non_numeric_id_before_any_request(), test_download_timeouts_are_retried_then_raised_as_retryable() (+7 more)

### Community 183 - "test_delivery_evidence.py"
Cohesion: 0.16
Nodes (24): captured(), honest(), automatic(), awaiting_final(), kinds(), _legacy(), on_test(), _other_attempt() (+16 more)

### Community 184 - "test_env_scripts.py"
Cohesion: 0.23
Nodes (25): assert_no_values(), files(), run(), test_a_file_that_is_not_utf8_is_reported_by_path_only(), test_an_advanced_setting_is_known_and_survives_a_sync(), test_an_empty_required_key_counts_as_missing(), test_an_unclosed_quote_never_turns_value_lines_into_key_names(), test_apply_backs_up_and_rewrites_with_the_example_comments() (+17 more)

### Community 185 - "graphify-validation.yml"
Cohesion: 0.08
Nodes (30): concurrency, cancel-in-progress, group, if, runs-on, steps, timeout-minutes, jobs (+22 more)

### Community 186 - "test_local_status.py"
Cohesion: 0.16
Nodes (20): main(), _client(), _default_queue_name(), _missing(), _outbox_client(), _queue_stub(), _queue_with(), _Stub (+12 more)

### Community 187 - "test_docker_workspace.py"
Cohesion: 0.17
Nodes (21): CleanupResult, _docker(), docker_ready(), leftovers(), make(), probe(), rt(), sample() (+13 more)

### Community 188 - "test_release_manifest.py"
Cohesion: 0.16
Nodes (20): load_release_manifest(), release_image_state(), Docker, _load(), _state(), test_a_different_image_id_is_a_mismatch(), test_a_missing_image_is_missing_and_other_docker_failures_fail_closed(), test_a_missing_manifest_is_refused() (+12 more)

### Community 189 - "test_release_enforcement.py"
Cohesion: 0.19
Nodes (19): ReleaseManifest, _fresh_manifest_cache(), _manifest(), _no_manifest(), Probe, _prod(), _start(), test_a_local_image_that_is_not_the_approved_artifact_is_refused() (+11 more)

### Community 190 - "test_errors.py"
Cohesion: 0.16
Nodes (22): assert_clean(), _Broken, cancelled(), failed(), sleeps(), Sleeps, stubbed(), test_cancellation_for_other_reasons_names_the_reason_only() (+14 more)

### Community 191 - "jira.py"
Cohesion: 0.13
Nodes (16): VerificationResult, JiraCloudSignatureVerifier, adf(), sign(), test_altered_body_mismatch(), test_malformed_signature(), test_missing_signature(), test_rejects_short_secret() (+8 more)

### Community 192 - "to_rich_text"
Cohesion: 0.17
Nodes (24): _attr(), _blocks(), _children(), _inline(), _list(), _render(), _State, to_rich_text() (+16 more)

### Community 193 - "frame"
Cohesion: 0.19
Nodes (24): verify_run(), focus(), frame(), _baseline(), _extract(), test_1001_created_tests_and_a_600_character_id_pass(), test_a_baseline_frame_keeps_per_file_counts_ids_and_deselection(), test_a_config_change_that_deselects_more_is_blocked() (+16 more)

### Community 194 - "test_resolver_tls_docker.py"
Cohesion: 0.13
Nodes (15): EgressViaTestNetwork, Index, Pki, _preparer(), RecordingRunner, _request(), _requirements(), _run() (+7 more)

### Community 195 - "test_repair_cycles.py"
Cohesion: 0.18
Nodes (21): assert_not_delivered(), automatic(), bad(), kinds(), run(), test_a_change_that_passes_first_time_spends_no_repair_cycle(), test_a_failed_run_still_records_its_usage(), implement() (+13 more)

### Community 196 - "test_delivery_eligibility.py"
Cohesion: 0.21
Nodes (24): _evidence(), passed(), baseline(), refusals(), _runner(), test_a_blocked_source_coverage_check_is_refused_whatever_the_decision(), test_a_legacy_report_is_refused_first_as_missing_evidence(), test_a_legacy_report_without_evidence_is_never_deliverable() (+16 more)

### Community 197 - "environment"
Cohesion: 0.07
Nodes (29): name, FLOCI_DEFAULT_REGION, FLOCI_SERVICES_DOCKER_NETWORK, FLOCI_SERVICES_UI_BIND_ADDRESS, FLOCI_SERVICES_UI_IMAGE, FLOCI_STORAGE_MODE, FLOCI_STORAGE_PERSISTENT_PATH, FLOCI_STORAGE_SERVICES_DYNAMODB_ITEM_LAYOUT (+21 more)

### Community 198 - "test_webhook_items.py"
Cohesion: 0.09
Nodes (14): new_job(), NewJob, _index_keys(), projections(), schema(), test_both_tables_are_on_demand_standard_class(), test_indexes_are_sparse(), test_no_index_projects_all_attributes() (+6 more)

### Community 199 - "MemStore"
Cohesion: 0.09
Nodes (4): HandlerChanges, MemStore, Paused, ResumeChanges

### Community 200 - "coding/schemas.py"
Cohesion: 0.13
Nodes (17): 7.4.4 Jira wording, 7.4.6 Source coverage, 7.4 Validation, 2. Failure: `validation_failed` with `plan_scope: outside the approved plan: <test file>`, UnsafePathError, is_protected(), plan_test_path(), validate_relative_path() (+9 more)

### Community 201 - "browser-image-release.yml"
Cohesion: 0.07
Nodes (28): concurrency, cancel-in-progress, group, defaults, run, BUILDX_NO_DEFAULT_ATTESTATIONS, REFERENCE, jobs (+20 more)

### Community 202 - "node-image-release.yml"
Cohesion: 0.07
Nodes (28): concurrency, cancel-in-progress, group, defaults, run, BUILDX_NO_DEFAULT_ATTESTATIONS, REFERENCE, jobs (+20 more)

### Community 203 - "test_paths_fs_policy.py"
Cohesion: 0.11
Nodes (15): DirectoryBaseline, base(), test_a_fifo_in_a_tree_never_blocks_a_read_or_a_write(), test_create_never_overwrites_and_modify_needs_an_existing_file(), test_directory_baseline_refuses_symlinks_and_oversize_trees(), test_directory_baseline_streams_files_and_skips_git(), test_manifest_hashes_files_and_fails_closed_on_special_entries(), test_manifest_limits() (+7 more)

### Community 204 - "GateStatus"
Cohesion: 0.18
Nodes (21): decide(), GateStatus, _filled(), _gate(), _replace(), test_a_blocked_mandatory_gate_is_blocked(), test_a_complete_local_pass_is_approved(), test_a_duplicate_gate_is_incomplete() (+13 more)

### Community 205 - "test_workspace_limits_docker.py"
Cohesion: 0.14
Nodes (15): ContainerLimits, assert_hardened(), Box, box(), _docker(), docker_ready(), inspect(), make() (+7 more)

### Community 206 - "test_a_multi_repository_story_in_manual_mode_completes_its_parent_once"
Cohesion: 0.10
Nodes (15): cli(), small_planning_script(), test_a_grant_revoked_before_publishing_stops_without_any_write(), test_a_multi_repository_story_in_manual_mode_completes_its_parent_once(), at_final(), b_ended(), both_at_plan(), parent_reported() (+7 more)

### Community 207 - "support/crash_worker.py"
Cohesion: 0.15
Nodes (16): entries(), recover(), root(), run_worker(), test_a_crash_after_publication_is_reused_after_verification(), test_a_crash_before_publication_leaves_nothing_usable(), test_a_crashed_partial_bundle_never_verifies_as_a_cache_entry(), test_two_worker_processes_prepare_the_same_set_concurrently() (+8 more)

### Community 208 - "test_revision_webhook.py"
Cohesion: 0.21
Nodes (21): comment_payload(), policy(), send(), story_known(), test_a_comment_event_without_its_issue_or_comment_is_refused(), test_a_comment_in_another_project_is_out_of_scope(), test_a_comment_on_a_story_without_a_request_is_ignored(), test_a_malformed_comment_is_refused() (+13 more)

### Community 209 - "test_stored_target.py"
Cohesion: 0.15
Nodes (16): EditedStoryJira, RefusingPublisher, run(), test_a_branch_pushed_by_an_earlier_delivery_run_is_still_named(), test_a_failure_after_the_branch_was_pushed_names_the_branch(), test_a_failure_before_any_branch_still_says_no_branch_exists(), test_a_grant_revoked_before_publishing_reaches_no_publisher(), test_a_grant_revoked_before_the_baseline_stops_without_a_workspace() (+8 more)

### Community 210 - "test_java_coverage.py"
Cohesion: 0.21
Nodes (22): change(), _coverage(), evidence(), judge(), test_a_deleted_java_source_is_exempt_like_a_deletion_is_for_the_compile_to_judge(), test_a_modified_source_named_by_a_passed_test_is_deliverable(), test_a_name_inside_another_word_is_not_a_mention(), test_a_name_only_in_a_comment_is_not_a_mention() (+14 more)

### Community 211 - "test_jira_architecture.py"
Cohesion: 0.11
Nodes (16): _imports(), test_application_depends_only_inward(), test_domain_has_no_http_or_web_imports(), test_httpx_is_a_runtime_dependency(), test_no_http_route_exposes_jira_rest(), test_no_http_write_calls_in_jira_integration(), test_the_reporter_only_adds_a_comment(), imports() (+8 more)

### Community 212 - "_SafeRepoReader"
Cohesion: 0.11
Nodes (7): DirEntry, _dir_entry(), _is_regular_file(), _SafeRepoReader, validate_manifest_relpath(), _directory_tree(), MappingRepoReader

### Community 213 - "body_bytes"
Cohesion: 0.23
Nodes (23): RejectionCode, body_bytes(), payload(), make(), reject_code(), test_content_type_must_be_json(), test_delivery_id_missing_or_malformed_rejected(), test_duplicate_delivery_is_reported_duplicate() (+15 more)

### Community 214 - "aws/variables.tf"
Cohesion: 0.16
Nodes (25): aws_instance.worker, data.aws_ssm_parameter.ubuntu, local.worker_environment, module.webhook, var.ami_id, var.app_env, var.associate_public_ip_address, var.aws_region (+17 more)

### Community 215 - "test_workspace_reaper_dynamo.py"
Cohesion: 0.18
Nodes (13): claimed(), JobClaim, ServiceAttemptStatus, now(), test_a_completed_job_removes_and_an_unreadable_state_skips(), test_a_lease_held_by_another_worker_is_kept(), test_an_active_lease_keeps_and_an_expired_one_removes(), test_an_expired_lease_within_the_grace_is_kept() (+5 more)

### Community 216 - "WorkflowRunner"
Cohesion: 0.16
Nodes (12): 6.1 LangGraph workflow graph, checked_thread_id(), CheckpointExpiredError, _config(), WorkflowRunner, test_resume_with_a_checkpoint_resumes_the_thread(), test_resume_without_a_checkpoint_raises_checkpoint_expired_and_runs_nothing(), happy() (+4 more)

### Community 217 - "DynamoDB data model, job model and checkpointer"
Cohesion: 0.08
Nodes (25): 10.1 DynamoDB (`docs/services/dynamodb.md` at 2.5.0), 10.2 SQS and S3 (used by the job model and artifact store), 10.3 Bedrock Runtime (`docs/services/bedrock-runtime.md` at 2.5.0), 10.4 Gaps to design and test around, 10. Floci 2.5.0 verification, 11. LLM modes, 12. Where data lives, 13. Cost (+17 more)

### Community 218 - "test_teardown_shield.py"
Cohesion: 0.15
Nodes (12): drain_teardowns(), tear_down(), _teardown_done(), Runtime, Sandboxes, test_a_second_cancellation_cannot_interrupt_the_teardown(), test_a_teardown_cut_off_by_cancellation_can_be_awaited_before_the_loop_closes(), test_both_steps_run_in_order() (+4 more)

### Community 219 - "test_pipeline.py"
Cohesion: 0.22
Nodes (15): h2_status(), test_a_marked_checkbox_is_still_not_granted_by_the_pipeline(), test_a_passing_report_does_not_authorize_anthropic_github_aws_or_h2(), FakeRunner, git_info(), settings(), test_a_changed_owner_document_blocks_the_run(), test_a_failing_suite_stays_blocked_and_owner_stays_unauthorized() (+7 more)

### Community 220 - "_env.sh"
Cohesion: 0.15
Nodes (20): ensure_queue(), queue_attribute(), 10-sqs.sh script, 20-s3.sh script, create_table(), ensure_table(), gsi_layout(), 60-dynamodb.sh script (+12 more)

### Community 221 - "test_story_and_reporting.py"
Cohesion: 0.16
Nodes (15): CommentStatus, ReportOutcome, reporter(), test_a_permanent_comment_failure_is_reported_as_permanent(), test_a_retryable_comment_failure_is_reported_as_failed_not_raised(), test_comment_post_failures_are_classified(), test_comment_post_returns_the_created_comment_id(), test_comment_post_timeout_is_retryable_and_never_retried_inside() (+7 more)

### Community 222 - "test_node_checks_docker.py"
Cohesion: 0.18
Nodes (15): _check(), baseline(), _docker(), docker_ready(), _pkg(), test_a_failing_lint_is_blamed_on_the_change_only_when_the_base_passes(), test_a_js_file_with_jsx_defers_to_the_repository_script(), test_a_jsx_change_is_judged_by_the_repository_lint_script_in_the_sandbox() (+7 more)

### Community 225 - "Multi-repository issues"
Cohesion: 0.09
Nodes (23): Choosing repositories: Summary keywords, Create a multi-repository issue, Cross-repository contracts, Declaration format, Description annotations (optional), Design, Example 1: one repository, Example 2: two independent repositories (+15 more)

### Community 226 - "test_report_attachment_section.py"
Cohesion: 0.19
Nodes (11): AttachmentNote, attachment_report_section(), _shown_type(), _Attachments, _report(), _rig(), test_an_unreadable_manifest_does_not_block_the_report(), test_an_untrusted_mime_type_is_shown_only_as_a_plain_type() (+3 more)

### Community 227 - "JobFailedError"
Cohesion: 0.13
Nodes (14): JobFailedError, test_a_dead_hook_gets_the_code_and_a_failing_one_is_listed_again(), refused(), test_a_failing_on_dead_hook_never_escapes(), refused(), test_a_job_that_ends_dead_runs_its_kind_on_dead_hook_once(), on_dead(), refused() (+6 more)

### Community 228 - "GitHubRequestPolicy"
Cohesion: 0.10
Nodes (3): gate_key(), GitHubRequestPolicy, RateLimit

### Community 229 - "doctor.py"
Cohesion: 0.18
Nodes (11): arch_label(), ca_status(), check_docker(), check_uv(), classify_error(), default_run(), find_python(), find_tool() (+3 more)

### Community 230 - "test_tool_trace.py"
Cohesion: 0.15
Nodes (10): ToolTrace, traced_args(), request(), test_a_call_logs_its_tool_thread_and_outcome_and_passes_through(), test_a_command_is_redacted_and_cut_to_120_characters(), test_an_error_result_or_a_raised_error_is_outcome_error(), test_file_content_and_edit_text_are_never_logged(), test_search_arguments_are_bounded_and_unknown_tools_log_argument_names_only() (+2 more)

### Community 231 - "credentials.py"
Cohesion: 0.18
Nodes (9): Credential, CredentialError, CredentialStore, _host(), _parse(), _ports(), _text(), test_an_empty_store_resolves_nothing() (+1 more)

### Community 232 - ".run_once"
Cohesion: 0.11
Nodes (9): HangingBeatQueue, test_a_handler_that_finishes_after_a_heartbeat_timeout_is_not_completed(), test_a_hung_heartbeat_does_not_delay_a_job_that_finishes_in_time(), quick(), test_a_hung_heartbeat_times_out_before_the_lease_runs_out_and_records_nothing(), slow(), test_each_job_runs_inside_its_own_job_context(), test_inner_timeouts_that_persist_give_up_before_the_lease_expires() (+1 more)

### Community 233 - "test_webhook_ingress_policy.py"
Cohesion: 0.14
Nodes (13): _actions(), _policy(), _statement(), test_dynamodb_grants_exactly_the_intake_actions_on_the_table_only(), test_dynamodb_is_limited_to_the_intake_partitions(), test_every_partition_intake_touches_matches_a_leading_key_prefix(), test_logs_are_limited_to_the_function_log_group(), test_no_other_service_is_granted() (+5 more)

### Community 234 - "test_architecture.py"
Cohesion: 0.17
Nodes (14): files(), imports(), test_github_adapters_use_rest_only_and_keep_the_token_out_of_urls_and_processes(), test_github_writes_never_merge_force_or_touch_other_verbs(), test_no_redis_and_no_static_allowlist(), test_nothing_imports_a_sql_driver_orm_or_migration_tool(), test_only_the_anthropic_and_bedrock_providers_exist(), test_sdk_imports_are_confined() (+6 more)

### Community 235 - "test_execution_references.py"
Cohesion: 0.20
Nodes (18): check(), run(), test_a_deleted_module_still_loaded_by_name_is_blocked(), test_a_hidden_assertion_or_an_aliased_block_is_not_evidence(), test_a_launch_inside_a_test_that_cannot_pass_is_not_evidence(), test_a_literal_dynamic_reference_links_the_module(), test_a_load_whose_failure_is_expected_or_swallowed_is_not_evidence(), test_a_test_helper_that_runs_the_command_counts() (+10 more)

### Community 236 - "AI Code Change Agent: Low-Level Design"
Cohesion: 0.10
Nodes (21): 10. Artifact storage, 12.1 Fields, 12. Configuration reference, 13. CLI reference, 14. Observability, 16. Deferred items, 4.1 Tables, 4.2 Index usage (+13 more)

### Community 237 - "Local end-to-end run: one real Jira issue, one command"
Cohesion: 0.10
Nodes (21): Approval signing key, Approvals, reports and failed jobs, Command reference, Dry run, then the real run, Duplicates, `.env` settings for a real run, Issue Summary, Jira issues, runs and results (+13 more)

### Community 238 - "test_node_dependency_toolchain.py"
Cohesion: 0.20
Nodes (13): decode_inputs(), FakePreparer, project(), tarball(), test_a_bundle_without_a_preparer_is_unavailable_and_nothing_is_a_no_op(), test_an_unsupported_project_is_refused_with_a_fixed_code(), test_every_ecosystem_takes_the_same_discovery_and_bundle_path(), test_no_lockfile_is_refused() (+5 more)

### Community 239 - "test_bedrock_proxy.py"
Cohesion: 0.17
Nodes (10): _docker(), _image(), MemoryStore, Proxy, proxy(), read_file(), settings(), test_a_stream_is_translated_into_bedrock_events() (+2 more)

### Community 240 - "test_checkpointer.py"
Cohesion: 0.16
Nodes (10): _build(), RecordingSaver, test_a_checkpoint_with_an_implementation_plan_round_trips_without_a_warning(), test_the_built_saver_uses_the_allow_listed_serializer_everywhere(), test_the_checkpoint_ttl_follows_acca_checkpoint_ttl_days(), test_the_local_saver_uses_the_app_session_and_the_floci_endpoint_for_s3(), test_the_runner_builds_short_thread_ids(), test_thread_ids_must_stay_under_200_characters() (+2 more)

### Community 241 - "browser_app.py"
Cohesion: 0.12
Nodes (3): Handler, _redirect(), Handler

### Community 242 - "test_doctor.py"
Cohesion: 0.18
Nodes (13): fake_run(), test_ca_status_reports_names_and_never_contents(), test_classify_error(), test_docker_states(), test_main_explain_and_script_runs_with_plain_python(), test_make_doctor_target_exists_and_python_version_pinned(), test_make_guard_reports_missing_uv_instead_of_make_error(), test_python_found_via_uv_then_path_and_wrong_version_rejected() (+5 more)

### Community 243 - "acceptance/report.py"
Cohesion: 0.19
Nodes (13): owner_authorization(), AcceptanceReport, _actual(), build_report(), _focus(), _gate(), _handoff(), _matrix() (+5 more)

### Community 244 - "test_browser_image_release_workflow.py"
Cohesion: 0.15
Nodes (14): _steps(), test_checkout_does_not_keep_the_token(), test_every_third_party_action_is_pinned_to_a_full_commit_sha(), test_exactly_one_published_digest_is_required(), test_it_deploys_nothing_approves_nothing_and_writes_to_no_repository(), test_it_runs_the_existing_harness_unchanged_and_requires_linux(), test_the_evidence_is_kept_even_when_a_step_fails(), test_the_image_is_built_once_and_only_in_the_publish_job() (+6 more)

### Community 245 - "worker.tf"
Cohesion: 0.16
Nodes (18): aws_iam_instance_profile.worker, aws_iam_role_policy_attachment.worker_ssm, aws_iam_role.worker, aws_s3_object.source, aws_security_group.worker, aws_vpc_security_group_egress_rule.worker, data.aws_iam_policy_document.assume_ec2, data.aws_partition.current (+10 more)

### Community 246 - "check_execution_image.py"
Cohesion: 0.21
Nodes (9): build_argv(), ca_file(), _dotenv_value(), expected_protocol(), image_protocol(), inspect_image(), main(), resolve_image() (+1 more)

### Community 247 - "Ctx"
Cohesion: 0.13
Nodes (7): FakePullRequests, RecordingReporter, Ctx, paused_at_final(), test_a_transient_error_in_the_push_recheck_retries_the_job(), test_author_and_pr_are_rechecked_right_before_the_push(), _failing_release()

### Community 248 - "publish"
Cohesion: 0.12
Nodes (18): BUILDX_NO_DEFAULT_ATTESTATIONS, REFERENCE, jobs, publish, verify, reference, contents, packages (+10 more)

### Community 249 - "publish"
Cohesion: 0.12
Nodes (18): BUILDX_NO_DEFAULT_ATTESTATIONS, REFERENCE, jobs, publish, verify, reference, contents, packages (+10 more)

### Community 250 - "parse_task_options"
Cohesion: 0.25
Nodes (11): parse_task_options(), TaskOptionError, checkboxes(), issue_with(), test_a_value_that_is_not_an_option_list_is_refused(), test_an_unknown_label_is_a_typed_refusal(), test_free_text_in_the_description_is_never_an_option(), test_missing_null_or_empty_is_no_option_so_no_tests() (+3 more)

### Community 251 - "Page"
Cohesion: 0.26
Nodes (14): collect_pages(), Page, _fetcher(), fetch(), test_collects_all_pages(), test_empty_first_page(), fetch(), test_exact_boundary_is_not_truncated() (+6 more)

### Community 252 - "test_boundaries.py"
Cohesion: 0.18
Nodes (12): imports(), story(), test_a_story_without_a_url_is_unchanged(), test_the_agent_package_sees_the_browser_only_through_the_port_and_the_url_rules(), test_the_browser_package_is_confined_to_the_worker_and_the_container(), test_the_code_sandbox_and_the_dependency_proxy_do_not_know_about_the_browser(), test_the_proxy_script_starts_with_only_the_two_mounted_files(), test_the_pure_modules_use_only_the_standard_library() (+4 more)

### Community 253 - "JobStatus"
Cohesion: 0.12
Nodes (6): 11.1 Request lifecycle, 11.2 Job lifecycle (`JobStatus`), 11.3 Attempt lifecycle (`AttemptStatus`), 11.4 Durable Jira report lifecycle (`ReportState`), 11. State machines, JobStatus

### Community 254 - "ADR-010: Dynamic dependency provisioning by trusted infrastructure"
Cohesion: 0.12
Nodes (17): ADR-010: Dynamic dependency provisioning by trusted infrastructure, Alternatives, Amendment: manifest discovery (2026-12-04), Behaviour before this ADR (C2), Context, Decision, Hardening and verified behaviour (2026-11-26), Implemented form (+9 more)

### Community 255 - "with"
Cohesion: 0.15
Nodes (17): GITHUB_TOKEN, IMAGE_PIN_SOURCE, steps, env, id, if, name, run (+9 more)

### Community 256 - "with"
Cohesion: 0.15
Nodes (17): GITHUB_TOKEN, IMAGE_PIN_SOURCE, steps, env, id, if, name, run (+9 more)

### Community 257 - "with"
Cohesion: 0.15
Nodes (17): GITHUB_TOKEN, IMAGE_PIN_SOURCE, steps, env, id, if, name, run (+9 more)

### Community 258 - "with"
Cohesion: 0.15
Nodes (17): GITHUB_TOKEN, IMAGE_PIN_SOURCE, steps, env, id, if, name, run (+9 more)

### Community 259 - "floci"
Cohesion: 0.12
Nodes (16): name, name, FLOCI_SERVICES_DOCKER_NETWORK, FLOCI_SERVICES_UI_ENABLED, container_name, environment, networks, ports (+8 more)

### Community 260 - "test_checkpoint_expiry.py"
Cohesion: 0.21
Nodes (8): FakeGraph, paused_rig(), resume_job(), test_a_successful_resume_posts_no_failure_report(), test_an_attempt_waiting_at_a_gate_can_fail(), test_an_expired_checkpoint_is_reported_to_jira_exactly_once(), test_the_cost_report_sees_the_expired_attempt_as_failed(), around()

### Community 261 - "Result"
Cohesion: 0.27
Nodes (3): BrowserDriver, _dispatch(), _parse_args()

### Community 262 - "RepositoryAccessError"
Cohesion: 0.15
Nodes (3): ProviderRepositoryState, RepositoryAccessError, _NoToken

### Community 263 - "test_e2e_support.py"
Cohesion: 0.18
Nodes (7): e2e_ready(), skip_reason(), _docker(), ready(), test_a_live_sandbox_is_a_skip_with_a_reason(), test_everything_ready_means_no_skip(), test_missing_prerequisites_are_skips_with_a_reason()

### Community 264 - "test_result_capture_runtime.py"
Cohesion: 0.18
Nodes (14): _pairs(), _stdin(), test_a_baseline_collect_only_request_is_marked_in_the_request(), test_a_captured_test_command_runs_through_the_launcher(), test_a_child_that_never_reads_stdin_does_not_hang_the_runner(), test_an_image_without_the_launcher_fails_closed(), test_capture_changes_nothing_in_the_sandbox_hardening(), test_stdout_truncation_is_reported_apart_from_stderr() (+6 more)

### Community 265 - "test_workflow.py"
Cohesion: 0.26
Nodes (11): approve(), status(), test_a_profile_without_the_python_toolchain_blocks_the_attempt(), test_a_rejected_plan_ends_the_workflow(), test_a_thread_index_failure_never_fails_the_phase(), test_a_validation_failure_is_repaired_once_with_feedback(), test_an_operator_rejection_at_the_final_gate_names_that_gate(), test_an_operator_rejection_reason_is_shown_in_jira() (+3 more)

### Community 266 - "test_settings_docs.py"
Cohesion: 0.22
Nodes (13): configuration_rows(), documented_names(), env_name(), example_blocks(), secret_names(), setting_names(), test_env_example_assigns_a_short_list_of_settings_once_each(), test_env_example_offers_the_optional_settings_commented_out() (+5 more)

### Community 267 - "AI Code Change Agent: High-Level Design"
Cohesion: 0.12
Nodes (16): 10. Known limitations, 11. Deferred decisions (not implemented), 12. Last verified, 1. Purpose, 2. Scope, 3. System overview, 4. System context, 5. Container and runtime architecture (+8 more)

### Community 268 - "JobRetryableError"
Cohesion: 0.20
Nodes (7): 6.2 Refusal, retry and failure paths, 5.4 Retries and failure, Agent loop semantics, JobRetryableError, DeliveryOutcomeUnknownError, FailureReportError, TransientStepError

### Community 269 - "linux-sandbox-acceptance.yml"
Cohesion: 0.12
Nodes (15): runs-on, timeout-minutes, concurrency, cancel-in-progress, group, defaults, run, jobs (+7 more)

### Community 270 - "test_command_policy.py"
Cohesion: 0.26
Nodes (13): check(), test_allowed_commands(), test_bad_cwd(), test_cross_family_executables_are_rejected(), test_cwd_ok(), test_denied_commands(), test_empty_argv(), test_environment_is_allow_listed() (+5 more)

### Community 271 - "Operations runbook: local commands and troubleshooting"
Cohesion: 0.13
Nodes (15): 1. Daily commands, 3. How to read a failed issue, 5. Why the draft PR line can be empty in `run-issue`, 6. Workspace limits and the workspace reaper, 7. Agent loop: repair cycles, budgets and retries, 8. Review revisions (`/revise`, ADR-022), Commit identity, Operations runbook: local commands and troubleshooting (+7 more)

### Community 272 - "S2138: dynamic browser access (architecture)"
Cohesion: 0.13
Nodes (15): 10. Downloads and uploads, 11. Events, 12. Limitations (stated up front), 16. Security close-out (read-only browsing and denied host addresses), 18. AWS deployment notes (browser), 1. Goal and non-goals, 20. Combined Python + browser boundary review (policy changes), 2. Three execution responsibilities (+7 more)

### Community 273 - "steps"
Cohesion: 0.13
Nodes (15): steps, IMAGE_PIN_SOURCE, REQUIRE_DOCKER, env, if, name, run, uses (+7 more)

### Community 274 - "esm/package.json"
Cohesion: 0.15
Nodes (11): yocto-queue, ms, q, dependencies, ms@2.1.3, yocto-queue@1.1.1, ms, name (+3 more)

### Community 275 - "test_java_prefetch_script_docker.py"
Cohesion: 0.31
Nodes (10): calls(), _ok(), project(), _requirements(), run_script(), test_a_corporate_ca_is_added_to_a_copy_of_the_jdk_trust_store(), test_the_exit_code_is_the_first_failing_mvn_exit_code(), test_the_script_and_probe_are_root_owned_and_not_writable() (+2 more)

### Community 276 - "job_crash_worker.py"
Cohesion: 0.19
Nodes (8): require_loopback(), wait_until(), _dynamo(), main(), test_loopback_endpoints_are_accepted(), test_non_loopback_endpoints_are_refused(), test_unique_names_differ(), test_wait_until_returns_value_and_times_out()

### Community 277 - "._generate"
Cohesion: 0.15
Nodes (3): _bedrock_error(), _generate(), _generate()

### Community 278 - "Architecture decisions (owner-approved 2026-11-25)"
Cohesion: 0.14
Nodes (14): Amendments (2026-11-25, owner-approved), Architecture decisions (owner-approved 2026-11-25), Execution sandbox acceptance (2026-12-09), Java adapter (2026-12-15), Local AWS emulator (2026-11-27), Node.js adapter (2026-12-12), Persistence on DynamoDB, SQS and S3 (2026-11-27), Platform test result capture (2026-12-05) (+6 more)

### Community 279 - "7. Docker execution"
Cohesion: 0.16
Nodes (8): 7.1 Image, 7.2 Agent sandbox (one per phase), 7.5 Dependency provisioning and egress proxy, 7.6 Cleanup, 7. Docker execution, test_project_status_is_the_index_answer(), fetch(), test_project_status_is_unknown_when_the_index_cannot_be_asked()

### Community 280 - "ReportState"
Cohesion: 0.24
Nodes (8): ReportState, rig(), test_a_permanent_failure_is_recorded_once(), test_a_report_is_stored_before_the_post_and_settles_out_of_the_retry_index(), test_cancel_settles_only_a_pending_report(), test_requeue_refuses_a_cancelled_report(), test_requeue_sends_only_a_permanent_failure_back_to_the_retry_index(), test_transient_rounds_are_retried_from_the_index_and_bounded()

### Community 282 - "build_reference_tools"
Cohesion: 0.15
Nodes (7): ADR-011: Harness-side reference fetching for the coding agent, Alternatives, Context, Decision, Security implications, Verification (2026-11-26), build_reference_tools()

### Community 283 - "Getting started: setup and run"
Cohesion: 0.15
Nodes (13): 1. Prerequisites, 2. Install and configure, 3. Local AWS (Floci), images and the webhook Lambda, 4. Jira webhook, 5. Choose repositories (no registration), 6. Run the worker, 7. Create an issue, 8. Operate (+5 more)

### Community 284 - "Code graph (Graphify)"
Cohesion: 0.15
Nodes (12): Changing the Graphify version, CI validation (opt-in), Code graph (Graphify), Commands, Limits, Merge conflicts, Normal use, Required check (administrators) (+4 more)

### Community 285 - "safe_prose"
Cohesion: 0.26
Nodes (9): safe_prose(), test_a_dot_inside_a_name_is_not_a_sentence_end(), test_a_long_text_ends_after_its_last_whole_sentence(), test_a_text_that_fits_is_unchanged_apart_from_its_whitespace(), test_one_unbroken_token_is_cut_where_it_must_be(), test_other_sentence_ends_count(), test_secret_looking_text_is_shown_as_written_the_comment_is_not_scanned(), test_the_limit_is_never_exceeded() (+1 more)

### Community 286 - "test_node_command_policy.py"
Cohesion: 0.31
Nodes (10): check(), test_a_script_command_cannot_use_the_network(), test_brackets_stay_refused_where_a_rule_has_no_use_for_them(), test_everything_else_is_refused(), test_framework_route_paths_are_allowed_for_the_syntax_check(), test_route_path_characters_do_not_open_the_policy(), test_the_allowed_node_commands(), test_the_kind_must_match_the_rule() (+2 more)

### Community 287 - "Advanced: the default is fine"
Cohesion: 0.17
Nodes (12): Advanced: the default is fine, Budgets and limits, Common (all processes), GitHub, Jira REST, Lambda webhook intake, Model provider and Deep Agent, Price file (`LLM_PRICING_FILE`) (+4 more)

### Community 288 - "local/main.tf"
Cohesion: 0.27
Nodes (9): aws_dynamodb_table.local, aws_s3_bucket.artifacts, aws_sqs_queue.jobs, aws_sqs_queue.jobs_dlq, Terraform module: infra/terraform/local, local.dynamodb_tables, local.prefix, provider.aws (+1 more)

### Community 289 - "ts/package.json"
Cohesion: 0.20
Nodes (11): @types/node, typescript, devDependencies, @types/node@22.9.0, typescript@5.6.3, name, private, scripts (+3 more)

### Community 290 - "main"
Cohesion: 0.29
Nodes (6): main(), run(), _report(), test_a_blocked_report_exits_1(), test_acceptance_without_a_command_exits_2(), test_local_exits_0_only_for_technical_approval()

### Community 291 - "build_graph"
Cohesion: 0.24
Nodes (3): build_graph(), after(), after_validate()

### Community 292 - "tests/conftest.py"
Cohesion: 0.24
Nodes (6): _isolated_cwd(), _no_real_github_or_jira(), guarded(), guarded_async(), _refuse_vendors(), settings()

### Community 294 - "test_mappings_cli.py"
Cohesion: 0.44
Nodes (8): listed(), run(), table(), test_a_second_add_fails_and_keeps_the_first(), test_add_list_update_disable_and_enable(), test_an_invalid_keyword_and_an_empty_update_are_refused(), test_an_invalid_repository_is_never_stored(), test_an_unknown_keyword_fails_and_creates_nothing()

### Community 295 - "Docker debugging"
Cohesion: 0.18
Nodes (10): AWS CLI against Floci (read-only checks), Compose: status and logs, ctop (live resource use), dive (image layers), Docker debugging, Floci web console, lazydocker (terminal UI), Sandboxes and other worker containers: safe filters (+2 more)

### Community 297 - "execution-image-release.yml"
Cohesion: 0.18
Nodes (10): concurrency, cancel-in-progress, group, defaults, run, name, on, workflow_dispatch (+2 more)

### Community 298 - "java-image-release.yml"
Cohesion: 0.18
Nodes (10): concurrency, cancel-in-progress, group, defaults, run, name, on, workflow_dispatch (+2 more)

### Community 299 - "AI Code Change Agent"
Cohesion: 0.18
Nodes (11): AI Code Change Agent, Documentation, End-to-end flow, Features, Not built yet, Opt-in and opt-out, Pending testing, Quick start (+3 more)

### Community 300 - "redact_sensitive"
Cohesion: 0.24
Nodes (6): redact_sensitive(), _scrub(), test_a_token_in_any_logged_value_is_masked(), test_every_sensitive_key_family_is_redacted(), test_github_token_and_authorization_log_fields_are_redacted(), test_redacts_sensitive_keys()

### Community 302 - "egress_proxy.py"
Cohesion: 0.33
Nodes (6): decide(), global_addresses(), handle(), log(), main(), pipe()

### Community 303 - "test_java_checks_docker.py"
Cohesion: 0.31
Nodes (6): _docker(), docker_ready(), _exec(), sandbox(), test_a_program_compiles_and_runs_in_the_hardened_network_less_sandbox(), test_a_release_above_the_jdk_is_refused_by_the_compiler()

### Community 304 - "Browser"
Cohesion: 0.18
Nodes (3): Browser, test_a_closed_guard_session_marks_the_runner_crashed(), test_the_guard_is_enabled_for_every_request_before_any_page_opens()

### Community 305 - "FlakyQueue"
Cohesion: 0.18
Nodes (3): FlakyQueue, claim(), claim()

### Community 306 - "Automated Jira-to-draft-PR pipeline"
Cohesion: 0.20
Nodes (10): Automated Jira-to-draft-PR pipeline, Automatic policy gates, Configuration (production-like), Failure, retry and idempotency, Flow, Jira reporting, LLM cost, Onboarding a repository (no registration, no redeploy) (+2 more)

### Community 307 - "Node.js execution (JavaScript and TypeScript, npm only)"
Cohesion: 0.20
Nodes (10): Acceptance, Command selection (deterministic, nothing invented), Deferred and known limits, Dependencies: `npm ci --ignore-scripts`, never in the sandbox, Image (Node 24), Node.js execution (JavaScript and TypeScript, npm only), Scope, Security (+2 more)

### Community 308 - "GitHub setup (personal access token)"
Cohesion: 0.20
Nodes (10): Classic tokens, Create the token, Diagnosing GitHub permission errors, GitHub setup (personal access token), Give it to the worker, How the platform uses the token, Limitations, Live authorisation (how a repository becomes allowed) (+2 more)

### Community 309 - "images"
Cohesion: 0.20
Nodes (9): defaultDockerImage, images, architecture, creationDate, description, dockerImage, guestRuntime, imageId (+1 more)

### Community 310 - "DeliveryPublishers"
Cohesion: 0.24
Nodes (3): DeliveryPublisher, DeliveryPublishers, publishers()

### Community 311 - "cjs/package.json"
Cohesion: 0.22
Nodes (9): dependencies, ms@2.1.3, ms, main, name, private, scripts, lint (+1 more)

### Community 312 - "support/__init__.py"
Cohesion: 0.27
Nodes (3): _record(), test_both_phases_receive_the_validated_attachments_downloaded_once(), test_without_a_collector_the_story_is_text_only_as_before()

### Community 313 - "test_java_command_policy.py"
Cohesion: 0.36
Nodes (7): check(), test_a_java_command_cannot_use_the_network(), test_everything_else_is_refused(), test_other_toolchains_do_not_allow_maven(), test_the_allowed_java_commands(), test_the_java_toolchain_does_not_allow_other_commands(), test_the_kind_must_match_the_rule()

### Community 314 - "Java execution (Maven only, JDK 21)"
Cohesion: 0.22
Nodes (9): Command selection (deterministic, nothing invented), Deferred and known limits, Dependencies: an offline repository bundle, no lockfile, Image (JDK 21, Maven 3.9.16), Java execution (Maven only, JDK 21), Release and acceptance, Scope, Security (+1 more)

### Community 315 - "Python execution and documentation research"
Cohesion: 0.22
Nodes (9): A repository that is already red (baseline attribution), Allowed commands, Dependency preparation (ADR-010), Documentation research (harness side), Execution image, Pytest plugins and validation outcomes, Python execution and documentation research, Sandbox (+1 more)

### Community 316 - "Jira webhook setup"
Cohesion: 0.22
Nodes (9): Jira webhook setup, Local POC demo on Floci, Reporting (optional), Repository declaration in the Summary, Request contract, Responses and duplicate behaviour, Review revisions (`/revise`), Task option: Add tests (optional) (+1 more)

### Community 317 - "_Text"
Cohesion: 0.22
Nodes (3): _Text, html_to_text(), test_html_is_reduced_to_text_without_scripts()

### Community 318 - "scripts/package.json"
Cohesion: 0.28
Nodes (8): bufferutil, esbuild, dependencies, bufferutil@4.0.8, esbuild@0.24.0, name, private, version

### Community 319 - "docker/__init__.py"
Cohesion: 0.28
Nodes (3): test_ordinary_paths_are_not_state_changing(), test_state_changing_paths_are_recognised_after_percent_decoding(), test_the_small_png_chunks_have_fixed_sizes_so_nothing_hides_in_them()

### Community 320 - "compilerOptions"
Cohesion: 0.22
Nodes (8): compilerOptions, module, noEmit, skipLibCheck, strict, target, types, include

### Community 321 - "Architecture"
Cohesion: 0.25
Nodes (8): Architecture, Attempt states, Components, Flow, Issue attachments, Multi-repository issues and research, State and persistence, Why the agent cannot validate itself

### Community 322 - "Deploy ACCA"
Cohesion: 0.25
Nodes (8): 1. Test the whole stack locally on Floci, 2. What you need for AWS, 3. Apply, 4. Set the secrets, 5. Check, 6. Update and destroy, A real run on the local instance (optional; calls Jira, GitHub and a paid model), Deploy ACCA

### Community 323 - "Dynamic dependency provisioning"
Cohesion: 0.25
Nodes (8): Container lifecycle, Dynamic dependency provisioning, Failure codes, Flow, Opaque manifests, Packages that cannot be obtained, Supply chain, Workspace cleanup is a different mechanism

### Community 324 - "How the project works (end to end)"
Cohesion: 0.25
Nodes (8): Components, How the project works (end to end), Local run from a fresh clone, Multi-repository issue, Optional: investigate a website the issue names, Safety in one place, Single-repository issue, Where to go next

### Community 329 - "test_unit_of_work_update.py"
Cohesion: 0.46
Nodes (5): publish(), test_one_operation_per_item_after_an_update(), test_update_is_buffered_seen_by_later_reads_and_sent_as_update(), test_update_needs_an_item_read_and_a_matching_image(), uow_with_draft()

### Community 331 - "AGENTS.md"
Cohesion: 0.29
Nodes (5): Architecture (fixed), Browser targets, Code graph, Engineering, Security invariants

### Community 334 - "test_a_validation_command_over_the_entry_cap_fails_without_a_repair"
Cohesion: 0.33
Nodes (4): small(), test_a_breach_during_implementation_cancels_the_agent_and_fails_the_attempt(), test_a_validation_command_over_the_entry_cap_fails_without_a_repair(), flood()

### Community 335 - "floci"
Cohesion: 0.33
Nodes (5): FLOCI_SERVICES_EC2_IMAGE_CATALOG_PATH, environment, volumes, services, floci

### Community 339 - "_crash_naming_the_attempt"
Cohesion: 0.33
Nodes (4): start(), _crash_naming_the_attempt(), crash(), test_adopting_an_attempt_the_record_names_never_moves_it_back()

### Community 340 - "_refused_start"
Cohesion: 0.40
Nodes (4): _refused_start(), start_attempt(), test_a_job_that_dies_between_claim_and_attempt_releases_the_slot(), test_a_refusal_after_the_claim_releases_the_slot()

### Community 341 - "test_check_image_present_reads_the_result_protocol_label"
Cohesion: 0.40
Nodes (3): test_check_image_present_never_pulls(), fake_run(), test_check_image_present_reads_the_result_protocol_label()

### Community 342 - "ADR-012: LLM usage and cost ledger"
Cohesion: 0.40
Nodes (4): ADR-012: LLM usage and cost ledger, Consequences, Context, Decision

### Community 343 - "ADR-014: Floci as the local AWS emulator"
Cohesion: 0.40
Nodes (5): ADR-014: Floci as the local AWS emulator, Consequences, Context, Decision, Rejected alternatives

### Community 344 - "ADR-015: DynamoDB, SQS and S3 as the application's persistence"
Cohesion: 0.40
Nodes (5): ADR-015: DynamoDB, SQS and S3 as the application's persistence, Bedrock through Floci: canary (2026-11-27, owner-approved), Consequences, Context, Rejected alternatives

### Community 345 - "ADR-017: Jira Story attachments as multimodal agent input"
Cohesion: 0.40
Nodes (5): ADR-017: Jira Story attachments as multimodal agent input, Alternatives rejected, Consequences, Context, Decision

### Community 346 - "ADR-021: Owner-scoped credentials and Jira-field-authoritative repository selection"
Cohesion: 0.40
Nodes (5): ADR-021: Owner-scoped credentials and Jira-field-authoritative repository selection, Consequences, Context, Decision, GitHub App (future, out of scope)

### Community 347 - "ADR-023: The Jira Summary's keywords select repositories through a mapping table"
Cohesion: 0.40
Nodes (5): ADR-023: The Jira Summary's keywords select repositories through a mapping table, Consequences, Context, Decision, Relation to ADR-020

### Community 348 - "ADR-024: Platform-owned test result capture"
Cohesion: 0.40
Nodes (4): ADR-024: Platform-owned test result capture, Consequences, Context, Threat model and what stays open

### Community 349 - "retry_delay_seconds"
Cohesion: 0.40
Nodes (3): backoff_seconds(), retry_delay_seconds(), test_backoff_is_exponential_and_capped()

### Community 352 - "reference_sources.yaml"
Cohesion: 0.50
Nodes (3): allowed_hosts, secondary_hosts, version

### Community 354 - "Architecture documentation"
Cohesion: 0.50
Nodes (4): Architecture documentation, Diagrams, Last verified, Regenerating the diagrams

### Community 355 - "ADR-013-multi-repository-fan-out.md"
Cohesion: 0.50
Nodes (3): ADR-013: Multi-repository Stories by parent/child fan-out, Decision, Rejected alternatives

### Community 356 - "ADR-018: Host-bound browser credentials, a single login POST, screenshots the model can see, browser evidence"
Cohesion: 0.50
Nodes (4): ADR-018: Host-bound browser credentials, a single login POST, screenshots the model can see, browser evidence, Consequences, Context, Decision

### Community 357 - "ADR-019: Live PAT repository resolution"
Cohesion: 0.50
Nodes (4): ADR-019: Live PAT repository resolution, Consequences, Context, Decision

### Community 358 - "ADR-022: Same-PR review revisions triggered by a Jira comment"
Cohesion: 0.50
Nodes (4): ADR-022: Same-PR review revisions triggered by a Jira comment, Consequences, Context, Decision

### Community 360 - "add_member"
Cohesion: 0.67
Nodes (4): add_member(), run(), copy_all(), run()

### Community 361 - "ADR-020: Repository registry removed"
Cohesion: 0.67
Nodes (3): ADR-020: Repository registry removed, Consequences, Context

## Knowledge Gaps
- **17 isolated node(s):** `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_DEFAULT_REGION`, `AWS_REGION`, `AWS_CONFIG_FILE` (+12 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 4460 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **102 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Settings` connect `composition.py` to `test_slice4_config.py`, `test_reference_hosts.py`, `typing`, `CheckKind`, `ConfigurationError`, `Table`, `test_settings_docs.py`, `ArtifactScope`, `test_coding_agent.py`, `AwsClients`, `test_portable_paths.py`, `test_run_issue.py`, `docker/dependencies.py`, `test_execution_image.py`, `deploy_webhook_lambda_floci.py`, `re`, `run`, `test_aws_clients.py`, `RepositorySelectionError`, `build_reference_tools`, `test_the_whole_pipeline_survives_a_crash_a_lost_message_and_a_large_checkpoint`, `test_resolver_tls.py`, `safety.py`, `test_pipeline_floci.py`, `tests/conftest.py`, `test_verify_cli.py`, `test_settings.py`, `test_checkpointer_dynamo.py`, `test_lambda_handler.py`, `test_browser_release.py`, `DestinationPolicy`, `maven_dependencies.py`, `test_token.py`, `GitHub setup (personal access token)`, `test_model_fallback.py`, `test_agent_integration.py`, `test_release_enforcement.py`, `test_browser_e2e_offline.py`, `test_errors.py`, `test_operations.py`, `usage_store.py`, `test_webhook_items.py`, `GateStatus`, `test_a_multi_repository_story_in_manual_mode_completes_its_parent_once`, `operations.py`, `cli.py`, `test_pipeline.py`, `GitHubTokenAuth`, `pathlib`, `test_branch_format.py`, `test_java_image.py`, `lambda_handler.py`, `test_webhook_ingress_policy.py`, `test_node_image.py`, `argparse`, `test_bedrock_proxy.py`, `test_checkpointer.py`, `test_publisher_revision.py`, `test_llm_provider.py`, `Rejection`?**
  _High betweenness centrality (0.026) - this node is a cross-community bridge._
- **Are the 206 inferred relationships involving `Settings` (e.g. with `2.3 Configuration loading` and `Configuration (environment contract)`) actually correct?**
  _`Settings` has 206 INFERRED edges - model-reasoned connections that need verification._
- **What connects `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_DEFAULT_REGION` to the rest of the system?**
  _17 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `workspaces/models.py` be split into smaller, more focused modules?**
  _Cohesion score 0.01778516057585825 - nodes in this community are weakly interconnected._
- **Why does `DependencyPolicyError` connect `DependencyPolicyError` to `composition.py`, `typing`, `node.py`, `CodeChangeAttempt`, `steps.py`, `test_dependency_manifests.py`, `docker/dependencies.py`, `test_resolver_tls.py`, `test_dependency_preparer.py`, `ResolverEgress`, `maven_dependencies.py`, `test_maven_project.py`, `make_rig`, `process.py`, `test_dependency_inventory.py`, `DependencyFailureCode`, `test_resolver_tls_docker.py`, `_Scanner`, `shutil`, `_SafeRepoReader`, `AttemptStatus`, `MetadataVerifier`, `test_node_dependency_toolchain.py`, `test_a_preparation_failure_before_the_agent_spends_no_slot`, `test_dependency_selection.py`, `os`?**
  _High betweenness centrality (0.015) - this node is a cross-community bridge._
- **Are the 16 inferred relationships involving `Table` (e.g. with `DynamoChangeUnitOfWork` and `DynamoJiraReportStore`) actually correct?**
  _`Table` has 16 INFERRED edges - model-reasoned connections that need verification._
- **Should `composition.py` be split into smaller, more focused modules?**
  _Cohesion score 0.01666171666171666 - nodes in this community are weakly interconnected._