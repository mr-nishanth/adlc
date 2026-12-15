# Java execution (Maven only, JDK 21)

ACCA stays a Python application. A repository whose GitHub primary language is Java runs through the same pipeline as a Python or Node one: the same sandbox hardening, validation engine, evidence contracts and Jira policy. Only the pieces that must know the toolchain are Java-specific, and they sit behind one `ExecutionAdapter` record (family `java`; see the ADR table row "Java adapter (2026-12-15)" in [ARCHITECTURE-DECISIONS.md](ARCHITECTURE-DECISIONS.md)). Nothing here is framework-aware: a Spring Boot service, a Quarkus app and a plain library are all "a Maven project", judged from the poms and the Surefire reports only.

The adapter is registered only when `WORKSPACE_JAVA_IMAGE` is set (and `ARTIFACT_ROOT`, for the dependency bundle). Without it the worker does not accept Java and a Java repository is refused with `repository_profile_unsupported`. Python and Node behaviour is unchanged. On the AWS worker, Terraform's `java_enabled = true` sets `WORKSPACE_JAVA_IMAGE` and `WORKSPACE_JAVA_IMAGE_ID` from `release/java-image.json` and loads the image by digest; off by default, and the plan is valid while that manifest does not exist yet ([aws/DEPLOY.md](aws/DEPLOY.md)).

## Scope

- In: Java, **Maven only**, **JDK 21 only** (Eclipse Temurin 21 LTS, Apache Maven 3.9.16), a root `pom.xml`. A multi-module reactor is accepted: every `pom.xml` (any depth, not under `target/`, `.mvn/`, `node_modules/` or `src/`; at most 200 poms and 8 MiB) is copied to the dependency step and the reactor runs unchanged. No module selection.
- Language gate: the GitHub primary language must be Java. Kotlin, Scala and Groovy repositories are refused (the gate), and a repository whose primary language is something else is refused even when it holds a Maven project.
- Not supported (refused, never silently chosen): **Gradle** (no `pom.xml`: `dependency_java_unsupported`, detail `build_system_unsupported`), a missing root pom (`dependency_manifest_invalid`, `pom_missing`), a pom with build `<extensions>` or a plugin with `extensions` true (`dependency_java_unsupported`, `pom_extensions_unsupported`), a malformed pom (`pom_invalid`; a DOCTYPE or entity declaration is refused), a `maven.compiler.release` or target above 21 (BLOCKED `java_release_unsupported`, read from the compiler output: no pom parsing, no second JDK, no silent upgrade), private or custom Maven repositories, Maven 4, other JDKs, Failsafe integration tests.
- The **Maven Wrapper is ignored**: `mvnw`, `mvnw.cmd` and `.mvn/wrapper` are never executed and never downloaded; the image carries one checksum- and signature-verified Maven. `.mvn/maven.config`, `.mvn/jvm.config` and `.mvn/extensions.xml` are neutralised too (Maven's base directory is an empty root-owned directory of the image).

## Image (JDK 21, Maven 3.9.16)

`docker/execution-java/Dockerfile`: `eclipse-temurin:21-jdk-noble` pinned by its multi-arch index digest; Apache Maven 3.9.16 downloaded at build time and verified against the Apache `.sha512` and `.asc` signature with the Apache KEYS; `python3` from Ubuntu (the Deep Agents sandbox tools run `python3 -c`); no git, no Gradle, no other build tool. Ubuntu packages are not hash-pinned (the base is). `ENTRYPOINT []`, no `USER` (the runtime injects the non-root user), root-owned content, label `ai-code-change-agent.toolchain=java`. The detector's `JAVA_RUNTIME_MAJOR` and `MAVEN_VERSION` and the Dockerfile pins are asserted equal by tests.

Identity: its own pin and release manifest (`WORKSPACE_JAVA_IMAGE`, `WORKSPACE_JAVA_IMAGE_ID`, `release/java-image.json`, profile `java`). The image must carry the `toolchain=java` label (the Python image given as the Java image is refused: `wrong_toolchain`); containers run by image id; nothing is pulled and there is no fallback to another family's image, a mutable tag or a local image. The other images and manifests are untouched.

**Platform.** The manifest convention is `linux/amd64` (the real worker is an amd64 `t3.large`). The image has been built and tested locally on the developer's arm64 host only, natively; it has not been built or tested as amd64, and no multi-platform support is claimed. The Floci EC2 emulation is arm64: keep `java_enabled = false` there. **There has been no Linux acceptance run and no published image yet** (see Release and acceptance).

Build: `make image-build-java` (`python3 scripts/check_execution_image.py build --target java`), tag `ai-code-change-agent/execution-java:0.1.0`.

## Dependencies: an offline repository bundle, no lockfile

The worker prepares dependencies outside the sandbox, like Python's resolver step and Node's `npm ci`:

- **Maven has no lockfile with integrity, so there is no hash-locking here.** The versions are the poms' own: a version range or a `LATEST` style version resolves to whatever Maven Central serves at preparation time. Integrity evidence is Maven's strict checksum verification (`-C`) of each downloaded artifact against the checksum Central publishes (a transport-level check, the same host that serves the artifact), plus a SHA-256 tree digest of the resulting repository recorded in `lock.json` (provenance `transport_checksums_only`). The bundle is tamper-evident after preparation, not pinned before it.
- One fixed script of the image (`/opt/acca/acca-maven-prefetch`) runs on the resolver network behind the allow-list proxy (CONNECT 443, one host: `repo.maven.apache.org`, `DEPENDENCY_MAVEN_REPOSITORY_URL`), in a read-only, non-root, capability-less container, with **only the poms** (no sources, no `.mvn`, no `mvnw`) and a generated `settings.xml` (the proxy, and a mirror of every repository to the approved one, so a repository a pom names is never contacted). It runs two direct-goal invocations, never lifecycle phases, so a plugin a pom binds to a phase (exec, antrun) never runs at preparation. **Plugins and extensions are downloaded at preparation from Central only**; build plugins therefore come from Central too, and a plugin or dependency from another repository is unavailable (`dependency_unavailable_offline`).
- The poms are compared byte for byte afterwards and never changed. The result is a content-addressed, read-only Maven local repository mounted read-only at `/m2` in the network-less sandbox (`mvn -B -ntp -o -C -Dmaven.repo.local=/m2`, fixed by the toolchain), re-verified on every reuse.
- The plan may not add dependencies (a new package changes a pom, which is a harness control): `plan_dependencies_unsupported`.
- Limits reuse `DEPENDENCY_MAX_BYTES` and `DEPENDENCY_TIMEOUT_SECONDS`. The proxy container uses the Python image, so the Python image must be present too. A corporate CA (`CORPORATE_CA_FILE`) reaches the JVM at preparation through a temporary truststore the prefetch script builds with `keytool` (unit-tested; not verified against a real TLS-intercepting proxy).
- Project detection runs for **every** Java attempt at plan time: a Gradle-only or pom-less repository is BLOCKED `dependency_java_unsupported` / `dependency_manifest_invalid` before any agent run, never delivered unchecked. The Jira comment carries a fixed hint for `dependency_java_unsupported`; the details (`build_system_unsupported`, `pom_extensions_unsupported`, `pom_missing`, `pom_invalid`) are in the worker log, as for Node.

## Command selection (deterministic, nothing invented)

The command policy for `java` allows exactly `mvn test-compile` (BUILD) and `mvn test` (TEST), no flag, no goal, no profile. Nothing else runs: never `verify`, `install`, `deploy`, `exec:java`, a Failsafe integration test or a repository script. The sandbox sets a fixed environment (`HOME=/tmp`, `MAVEN_ARGS`, empty `MAVEN_OPTS`, `JAVA_TOOL_OPTIONS`, `JDK_JAVA_OPTIONS` and `_JAVA_OPTIONS`) that a repository cannot extend. `mvn test-compile` compiles main and test sources.

## Validation behaviour

| Story | What runs | Outcome |
|---|---|---|
| without "Add tests" | `mvn test-compile` only (the syntax check of the change) | exit 0 passes; a compile error is FAILED `syntax_error` (repairable); a missing dependency or an unsupported release is BLOCKED (`dependency_unavailable_offline`, `java_release_unsupported`) |
| with "Add tests" | `mvn test-compile`, then `mvn test`; a compile that does not pass stops the run (the test command is SKIPPED, never started) | PASSED only with verified Surefire evidence (below) |

**Tests run, through Surefire, and the evidence is self-reported.** There is no launcher. After `mvn test` the Surefire reports that run wrote (`target/surefire-reports/TEST-*.xml`, any module) are read from the validated work tree and become the existing `ResultEvidence` (attestation `in_process`, counts from the `testsuite` attributes, a digest of exactly the reports read). A test command PASSES only when it exited 0, every report parsed, no test failed or errored, and at least one test executed and passed; a skipped test is never counted as passed. **Trust level: the same as the pytest plugin's record, i.e. reported by the run itself.** Repository build code runs in that container and writes those files, so a repository that wants to lie can; the platform narrows this with the tamper rules (added lines in `.java`/`pom.xml`: `System.exit`, `Runtime.halt`, `ProcessBuilder`, reflection on Surefire, `@Disabled`, `Assumptions` with `false`, ...), the harness controls (`pom.xml`, `junit-platform.properties`, `.mvn/*`, `testng.xml` and the ServiceLoader files that register a listener or extension may be edited only when the approved plan names them), report freshness and consistency checks, and baseline attribution. XML is parsed with the standard library, DOCTYPE and entities are refused, and size (1 MiB per file, 16 MiB, 500 files) and count are capped. Exit 0 with no executed test is BLOCKED `no_tests_found` (or, when the change created or modified a test file, the repairable FAILED `changeset_tests_not_collected`; Surefire runs only classes named `**/Test*.java`, `**/*Test.java`, `**/*Tests.java`, `**/*TestCase.java`).

**Integration tests are not run** (no Failsafe, no `verify`).

**Source coverage.** A changed `.java` source is covered when a passed test source file names its simple class name (comments stripped): a name-mention link, weaker than the Python import walker; reflection and framework wiring are invisible and can wrongly BLOCK. Resources, `package-info.java`, `module-info.java`, tests and the shared exempt lists are exempt; `pom.xml`, Kotlin and other files are BLOCKED `unsupported_source_technology`.

**A check that was already red before the change.** A required command that fails with `tests_failed` or `command_failed` and whose output names no changed file is run once more on the untouched base tree (the shared `validation/baseline_attribution.py`): red there too is BLOCKED `check_failed_before_change`, no verdict there is `check_baseline_unavailable`, green there keeps FAILED. A compile error in a changed file is never attributed to the base.

## Security

No weakening of the sandbox: `--network none`, read-only root, non-root user, all capabilities dropped, no-new-privileges, default seccomp, cpu/memory/pids/file-size limits, no Docker socket, no secrets; the Maven repository is mounted read-only. The repository's own tests, annotation processors and plugins execute at validation only inside that network-less container; dependency preparation also executes the plugins and test-classpath code the poms select (see SECURITY.md, Java execution), at the same trust level (hardened container, resolver network, Central only, no credentials). See [SECURITY.md](SECURITY.md#java-execution). Local macOS/Docker Desktop results are not Linux acceptance.

## Release and acceptance

1. `.github/workflows/java-image-release.yml` (manual; a copy of the Node one): builds only the Java image, publishes it to GHCR and resolves its digest, then on a fresh runner pulls it by digest and runs the Linux harness with `--profile java`; it writes a candidate manifest (`scripts/execution_release_candidate.py --profile java`) and never approves anything. Like the Node one, the workflow file must exist on the default branch before it can be dispatched, and the new GHCR package `acca-execution-java` must be public (or the pull must authenticate).
2. `release/java-image.json` is committed only by a reviewed commit after a real publish. **It does not exist yet**; `linux-sandbox-acceptance.yml` pulls it by digest and fails until it does.
3. `scripts/linux_sandbox_acceptance.py --profile java` runs `tests/integration/test_java_image_docker.py`, `test_java_dependency_bundle_docker.py` (needs the Python image for the proxy and Maven Central reachable from the runner: a skip fails the profile) and `test_java_checks_docker.py`; the record must name the pinned image id. The cross-runtime test has a Java leg (the Java sandbox shares no mount, network or socket with the Python and browser runtimes).

Status: the unit tests and the local Docker tests (`-m docker`, Docker Desktop on arm64) pass; **no Linux acceptance run and no image publication has happened.**

## Deferred and known limits

Gradle, Kotlin/Scala/Groovy, private Maven repositories and credentials, other JDKs and multi-JDK images, Maven 4, Failsafe integration tests, Surefire flake reruns, hash-locked dependencies (no Maven lockfile), a host-architecture check at worker start (an amd64 image on an arm64 host fails at the first container exec), name-mention source coverage, Surefire-evidence trust level, `DEPENDENCY_*` limits tuned for large reactors.

Known limits, not verified on real repositories:

- **Preparation fetches less than validation's lifecycle may need.** Preparation runs `dependency:go-offline` and fixed direct goals; `mvn test` in validation runs every plugin bound up to `test` (enforcer, build-helper, jacoco, code generators such as protobuf or openapi), and such plugins can resolve artifacts at execution time that `go-offline` does not prefetch. A repository that needs one ends BLOCKED `dependency_unavailable_offline` (fail closed, never a verdict on the change), so many Spring or enterprise poms may not be usable yet. No smoke test on real public Maven projects has been run.
- **`${maven.multiModuleProjectDirectory}`** points at the image's empty base directory (`MAVEN_BASEDIR`), not the repository; poms that use it for checkstyle or spotless configuration paths or shared resources fail or behave differently.
- **The Linux acceptance workflow pulls `release/java-image.json` unconditionally**, so it fails at that pull step until the manifest exists, and the Python, browser and Node acceptance cannot be rerun through it until then.
