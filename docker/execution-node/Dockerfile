# Execution image for the "node" toolchain profile (JavaScript and TypeScript, npm only): the Deep
# Agent sandbox and the independent validation workspace both run it.
#
# Built once by an operator (network at BUILD time only: the Debian package index). At RUN time the
# application starts it exactly like the Python image: --network none, a read-only root filesystem,
# all capabilities dropped, no-new-privileges, Docker's default seccomp profile, resource limits and
# a non-root --user injected at run time (no USER here). It contains no credentials and no
# application dependencies: a repository's node_modules is prepared outside and mounted read-only.
# Build: make image-build-node  (docker build -t ai-code-change-agent/execution-node:0.1.0 docker/execution-node)
# The base is the official Node 24 "Krypton" Maintenance LTS image, pinned by the multi-arch index
# digest of node:24.24.0-bookworm-slim (the Node major and patch the repository detector assumes,
# NODE_RUNTIME_VERSION). npm is the one bundled with that Node release; it is not upgraded.
FROM node:24.24.0-bookworm-slim@sha256:115c0283a4266dd3efe6c0cd3841738842d8fd66fb8b4fd2eebbaee2ff7d27b8

# The Deep Agents sandbox tools (ls/read/write/edit/glob/grep) run `python3 -c` inside the
# container, so python3 is installed from Debian (the slim Node image has none). /bin/sh, coreutils
# `timeout` and `sleep`, grep and find come from the base image. git is not installed: the
# sandbox never needs it. Debian packages are not hash-pinned here (the base image is).
RUN set -eu; \
    apt-get update; \
    apt-get install -y --no-install-recommends python3; \
    rm -rf /var/lib/apt/lists/*

# The official image's ENTRYPOINT (docker-entrypoint.sh) may reinterpret the argv; the runtime
# starts `sleep` and `docker exec` commands directly, as it does for the Python image.
ENTRYPOINT []
WORKDIR /workspace
LABEL ai-code-change-agent.toolchain="node" \
      org.opencontainers.image.title="ai-code-change-agent-execution-node" \
      org.opencontainers.image.description="Network-less execution sandbox (node toolchain: node 24, npm; no dependencies, no test result capture)"
