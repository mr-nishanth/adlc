# Execution image for the "java" toolchain profile (Java 21 LTS, Apache Maven): the Deep Agent
# sandbox and the independent validation workspace both run it.
#
# Built once by an operator (network at BUILD time only: the Ubuntu package index and the Apache
# archive). At RUN time the application starts it exactly like the Python and Node images:
# --network none, a read-only root filesystem, all capabilities dropped, no-new-privileges, Docker's
# default seccomp profile, resource limits and a non-root --user injected at run time (no USER
# here). It contains no credentials and no application dependencies: a repository's Maven local
# repository is prepared outside and mounted read-only.
# Build: make image-build-java  (docker build -t ai-code-change-agent/execution-java:0.1.0 docker/execution-java)
# The base is the official Eclipse Temurin 21 JDK on Ubuntu 24.04 "noble", pinned by the multi-arch
# index digest of eclipse-temurin:21-jdk-noble (linux/amd64 and linux/arm64 are both in the index).
ARG JDK_IMAGE=eclipse-temurin:21-jdk-noble@sha256:43151467884a80872f6b3683c08969a8d07188ce3d0c357da52bb7e931c350c1

# ---- stage 1: fetch and verify Apache Maven (nothing from this stage but /opt/maven is kept) ----
FROM ${JDK_IMAGE} AS maven
ARG MAVEN_VERSION=3.9.16
ARG MAVEN_BASE=https://archive.apache.org/dist/maven/maven-3/${MAVEN_VERSION}/binaries
ARG MAVEN_KEYS=https://downloads.apache.org/maven/KEYS
# The corporate CA (optional BuildKit secret, never a layer) is trusted by this download step only.
RUN --mount=type=secret,id=corporate_ca,required=false \
    set -eu; \
    apt-get update; \
    apt-get install -y --no-install-recommends gnupg; \
    ca=/run/secrets/corporate_ca; \
    if [ -s "$ca" ]; then \
        cat /etc/ssl/certs/ca-certificates.crt "$ca" > /tmp/ca-bundle.crt; \
        export CURL_CA_BUNDLE=/tmp/ca-bundle.crt; \
    fi; \
    f=apache-maven-${MAVEN_VERSION}-bin.tar.gz; \
    cd /tmp; \
    curl -fsSL -O "${MAVEN_BASE}/$f"; \
    curl -fsSL -O "${MAVEN_BASE}/$f.sha512"; \
    curl -fsSL -O "${MAVEN_BASE}/$f.asc"; \
    curl -fsSL -o KEYS "${MAVEN_KEYS}"; \
    echo "$(cat "$f.sha512")  $f" | sha512sum -c -; \
    export GNUPGHOME=$(mktemp -d); \
    gpg --batch --import KEYS; \
    gpg --batch --verify "$f.asc" "$f"; \
    mkdir -p /opt/maven; \
    tar -xzf "$f" -C /opt/maven --strip-components=1 --no-same-owner; \
    chown -R root:root /opt/maven; \
    chmod -R go-w /opt/maven; \
    /opt/maven/bin/mvn -version

# ---- stage 2: the execution image ----
FROM ${JDK_IMAGE}

# The Deep Agents sandbox tools (ls/read/write/edit/glob/grep) run `python3 -c` inside the
# container, so python3 is installed from Ubuntu. /bin/sh, coreutils `timeout` and `sleep`, grep
# and find come from the base image. git is not installed: the sandbox never needs it. Ubuntu
# packages are not hash-pinned here (the base image is).
RUN set -eu; \
    apt-get update; \
    apt-get install -y --no-install-recommends python3; \
    rm -rf /var/lib/apt/lists/*

COPY --from=maven /opt/maven /opt/maven
RUN ln -s /opt/maven/bin/mvn /usr/local/bin/mvn

# An empty, root-owned directory: MAVEN_BASEDIR points at it so a repository's .mvn is ignored.
RUN mkdir /opt/maven-basedir && chmod 555 /opt/maven-basedir

# The trusted prefetch step (execution/docker/maven_dependencies.py runs it on the resolver network
# only): an empty probe test class, compiled here for any JVM (--release 8), and the script that
# runs the two fixed direct-goal Maven invocations. Both are root-owned and not writable.
COPY AccaProbeTest.java /tmp/AccaProbeTest.java
RUN mkdir /opt/acca \
    && javac --release 8 -d /opt/acca /tmp/AccaProbeTest.java \
    && rm /tmp/AccaProbeTest.java \
    && chmod 555 /opt/acca
COPY --chmod=0555 --chown=root:root acca-maven-prefetch /opt/acca/acca-maven-prefetch

# Constants only. HOME, the local repository, MAVEN_OPTS and the tmp directory are chosen per run by
# the toolchain, never here.
ENV MAVEN_HOME=/opt/maven

# The runtime starts `sleep` and `docker exec` commands directly, as it does for the other images.
ENTRYPOINT []
WORKDIR /workspace
LABEL ai-code-change-agent.toolchain="java" \
      org.opencontainers.image.title="ai-code-change-agent-execution-java" \
      org.opencontainers.image.description="Network-less execution sandbox (java toolchain: Temurin JDK 21, Apache Maven 3.9.16; no dependencies, no test result capture)"
