# Node.js execution (JavaScript and TypeScript, npm only)

ACCA stays a Python application. A repository whose GitHub primary language is JavaScript or TypeScript runs through the same pipeline as a Python one: the same sandbox hardening, validation engine, evidence contracts and Jira policy. Only the pieces that must know the toolchain are Node-specific, and they sit behind one `ExecutionAdapter` record (family `node`; see [ADR record "Execution adapters"](ARCHITECTURE-DECISIONS.md)). Nothing here is framework-aware: a React/Vite app, an Express service, plain JavaScript and TypeScript are all "an npm project", detected and checked from repository evidence only (`package.json`, `package-lock.json`, scripts, `engines`).

The adapter is registered only when `WORKSPACE_NODE_IMAGE` is set (and `ARTIFACT_ROOT`, for the dependency bundle). Without it the worker is Python-only and a JavaScript/TypeScript repository is refused with `repository_profile_unsupported`. Python behaviour is unchanged.

## Scope

- In: JavaScript and TypeScript, **npm only**, **one project per repository** (the root `package.json`).
- Deferred: pnpm, yarn, bun, deno, monorepos and workspaces, several projects, version matrices, Java, Node test running.
- Language gate: the GitHub primary language must be JavaScript or TypeScript. A repository whose primary language is HTML, CSS or another language is refused, even when it holds a Node project (documented limitation).

## Image (Node 24)

`docker/execution-node/Dockerfile`: `node:24.24.0-bookworm-slim` pinned by its index digest. Node 24 "Krypton" is Maintenance LTS, end of life 2028-04-30 (verified 2026-12-12 against nodejs.org/dist/index.json and the Node release schedule); npm 11.21.3 is the one bundled with it and is not upgraded. The detector's `NODE_RUNTIME_VERSION` (24, 24, 0) and the Dockerfile pin are asserted equal by a test. Added: `python3` from Debian (the Deep Agents sandbox tools run `python3 -c`; `/bin/sh` and `timeout` come from the base), nothing else (no git, no TypeScript, no package manager other than npm). Debian packages are not hash-pinned (the base is). `ENTRYPOINT []`, no `USER` (the runtime injects the non-root user), root-owned content, labels `ai-code-change-agent.toolchain=node`.

Identity: each family has its own pin and release manifest (`WORKSPACE_NODE_IMAGE`, `WORKSPACE_NODE_IMAGE_ID`, `release/node-image.json`, profile `node`). Production and staging require the manifest; the image must carry the `toolchain=node` label (the Python image given as the node image is refused: `wrong_toolchain`); containers run by image id; nothing is pulled and there is no fallback to another family's image, a mutable tag or a local image. The Python and browser images and manifests are untouched.

Build and release: `make image-build-node`; `.github/workflows/node-image-release.yml` builds only the Node image, publishes it and resolves its registry digest (`BUILDX_NO_DEFAULT_ATTESTATIONS`, one single-platform manifest), then on a fresh runner pulls it by digest and runs the Linux acceptance harness with `--profile node`; it writes a candidate manifest artifact and never approves anything. `release/node-image.json` changes only through a reviewed commit after a real publish (it is not committed yet).

## Dependencies: `npm ci --ignore-scripts`, never in the sandbox

The worker prepares dependencies outside the sandbox, exactly like Python's resolver step:

- Required: valid `package.json` and a committed `package-lock.json` (`lockfileVersion` 2 or 3). Refused with an existing-semantics code: a missing lockfile, `yarn.lock`/`pnpm-lock.yaml`/`bun.lock`/`bun.lockb`/`deno.lock` (`package_manager_unsupported`), `workspaces`, several `package.json` outside `node_modules`, `engines.node` excluding the image's Node 24, a lockfile entry that is git, file, link, workspace, remote tarball, another host, plain http or without `integrity` (`lock_source_unsupported`, `lock_integrity_missing`), more than 5000 packages, and **a `package.json` or lockfile over 1 MiB** (`limit_exceeded`; large Create-React-App or Next.js lockfiles can hit this).
- One fixed command in a read-only, non-root, capability-less container on the resolver network behind the allow-list proxy (registry host only, `DEPENDENCY_NODE_REGISTRY_URL`): `npm --prefix /project ci --ignore-scripts --no-audit --no-fund`. No credentials or tokens, no lifecycle scripts, never `npm install`, the repository's lockfile is compared byte for byte afterwards and never changed. A mismatch between lock and `package.json` fails `npm ci` and is a refusal, not a fallback. `devEngines` failures surface as the npm error, not overridden. The real run needed only the registry host.
- The result is a content-addressed, read-only bundle (symlinks such as `.bin` shims included; links leaving the tree are refused), re-verified on every reuse, mounted read-only at `/workspace/node_modules` in the network-less sandbox. Verified with real packages: CommonJS `require`, ESM `import`, `tsc` through `npm run` (PATH injection of `.bin`); a write to the mount fails. Docker creates an empty `node_modules` directory in the host work tree: it is a directory, never listed by the manifest, so it never reaches a diff or delivery. Tools that write caches into `node_modules/.cache` fall back to a temporary location (not verified per tool).
- **hasInstallScript policy (a deviation from "a dependency needing lifecycle scripts BLOCKS").** A lockfile entry with `hasInstallScript` does not block: esbuild, used by Vite and React tooling, has an install script that only validates (its binary arrives as a platform optional dependency). Scripts are never run; packages that have one are logged and reported as the warning `install_scripts_not_run`. Verified for npm 11.21.3: `--ignore-scripts` also skips implicit `node-gyp rebuild` for `binding.gyp` packages. If a later check fails because a native binary was never built, that check is FAILED or BLOCKED with that evidence, never PASSED.
- Limits reuse `DEPENDENCY_MAX_BYTES` and `DEPENDENCY_TIMEOUT_SECONDS`; a big React tree may need tuning. The proxy container uses the Python image (the Node image has only `python3`), so the Python image must be present too.
- The bundle is prepared at plan time only when the baseline `package.json` has a non-empty `typecheck` script (the one check that needs it), whatever the task options. A repository with a `typecheck` script but no valid lockfile is therefore BLOCKED even for a JavaScript-only change. The plan may not add packages (`plan_dependencies_unsupported`).

## Command selection (deterministic, nothing invented)

The command policy for `node` allows exactly: `node --check <file>` and `npm run typecheck|lint|build`. Nothing else runs; scripts are never taken from the model or from a repository file other than those three fixed names. The sandbox sets a fixed npm environment (`HOME=/tmp`, offline, `ignore_scripts`, no audit, fund or update notifier, empty `NODE_OPTIONS`). `pre*`/`post*` scripts do not run (`--ignore-scripts` still lets `npm run typecheck` itself run).

## Validation behaviour

| Change | Check | Outcome |
|---|---|---|
| `.js`, `.mjs`, `.cjs` created or modified | `node --check <file>`, one per file (60 s) | exit 0 passes; any other exit is FAILED `syntax_error`; a path outside the policy pattern (for example `pages/[id].js`) is BLOCKED |
| `.ts`, `.tsx`, `.mts`, `.cts` | the repository's own `npm run typecheck` (600 s), only when the **baseline** `package.json` has the script, the change does not edit it (else FAILED `node_script_changed`) and the bundle exists | type errors FAILED `typecheck_failed`; no script or no bundle BLOCKED `typecheck_unavailable`; tool missing or timeout BLOCKED |
| `.jsx` | nothing proves it | BLOCKED |

Node itself is never given TypeScript: Node 24.24 strips types without checking them and ignores `tsconfig.json`. Measured in the image: `node --check` accepts valid `.js`/`.mjs`/`.cjs`, rejects syntax errors in each, parses module syntax in a plain `.js`, and rejects valid `.ts` and `.jsx`. A `.js` file with JSX (Create-React-App style) therefore fails `node --check`: FAILED `syntax_error` (a repair loop with no way out; needs a decision, deferred). `lint` and `build` are allowed by the policy but are **not run** in any flow today: a script cannot judge one changed file, and a NOT RUN report cannot hold a PASSED command (deferred). The single SYNTAX record's detail names each stage ("node --check: N JavaScript file(s) parsed; typecheck: passed"). Type-check never PASSES without having run.

## Tests: always NOT RUN

There is no Node test launcher or reporter (the result protocol is pytest-shaped). With or without "Add tests", Node tests are **never run and never PASSED**: the existing NOT_VALIDATED path applies unchanged (reason `toolchain_runs_no_tests`, no new status), the delivered report and PR carry the "TESTS NOT RUN" line with Node wording, and Jira options policy is untouched. Planned tests are still written and delivered unrun. The coding agent's prompt states what the platform does instead for the toolchain (Python: compiles each changed file; Node: `node --check` and the repository's `typecheck` script).

## Security

No weakening of the sandbox: `--network none`, read-only root, non-root user, all capabilities dropped, no-new-privileges, default seccomp, cpu/memory/pids/file-size limits, no Docker socket, no secrets; the dependency bundle is read-only. See [SECURITY.md](SECURITY.md#nodejs-execution). Local macOS/Docker Desktop results are not Linux acceptance.

## Acceptance

`scripts/linux_sandbox_acceptance.py --profile node` (hardening, dependency-bundle and validation tests of the Node image; the record must name the pinned image id), the cross-runtime test (the Node sandbox shares no mount, network or socket with the Python and browser runtimes) and the third image pull in `linux-sandbox-acceptance.yml`. Neither workflow has been dispatched yet.

## Deferred and known limits

pnpm, yarn, bun, deno, monorepos, several projects, Java, Node test running, `lint`/`build` as checks, a rule for `.jsx` and JSX-in-`.js`, lockfiles over 1 MiB, typecheck timeout fixed at 600 s, `.cache` writers under `node_modules`, proxy corporate CA (`NODE_EXTRA_CA_CERTS`, unit-tested only), `source_coverage` and test-evidence rules stay Python-only (never reached for Node).
