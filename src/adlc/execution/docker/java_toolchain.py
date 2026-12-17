"""The Java container toolchain: the environment of the Java execution image (Maven, offline).

Like the Node one it supplies only environment and the dependency mount; hardening, mounts of the
workspace, limits and lifecycle stay fixed in code. Test results are not captured through a
launcher: capture_argv is None, the evidence is read from Surefire XML by the Java checks."""

from collections.abc import Mapping, Sequence
from pathlib import Path

# Where the read-only Maven local repository is mounted, and where it sits in a prepared bundle
# (<bundle>/repo). Both are fixed here and nowhere else.
MAVEN_REPOSITORY_MOUNT = "/m2"
MAVEN_BUNDLE_REPOSITORY = "repo"
# An empty, root-owned directory of the image (docker/execution-java/Dockerfile): pointing
# MAVEN_BASEDIR at it makes Maven ignore the repository's .mvn (maven.config, jvm.config,
# extensions.xml).
MAVEN_BASEDIR = "/opt/maven-basedir"

# Fixed by the platform, never by a repository or a model: applied after the profile env. Maven is
# offline and uses only the mounted repository; no JVM or Maven option can be injected.
_FIXED_ENV = {
    "HOME": "/tmp",  # noqa: S108 - a path inside the container
    "MAVEN_BASEDIR": MAVEN_BASEDIR,
    "MAVEN_ARGS": f"-B -ntp -o -C -Dmaven.repo.local={MAVEN_REPOSITORY_MOUNT}",
    "MAVEN_OPTS": "",
    "JAVA_TOOL_OPTIONS": "",
    "JDK_JAVA_OPTIONS": "",
    "_JAVA_OPTIONS": "",
}


class JavaContainerToolchain:
    """`ContainerToolchain` of the Java execution image."""

    def sandbox_env(self, work: Path, dependency_dir: str | None) -> dict[str, str]:
        return dict(_FIXED_ENV)

    def command_env(
        self,
        argv: Sequence[str],
        env: Mapping[str, str],
        work: Path,
        dependency_dir: str | None,
    ) -> dict[str, str]:
        return {**env, **_FIXED_ENV}

    def capture_argv(self, argv: Sequence[str]) -> list[str] | None:
        return None

    def dependency_args(self, dependency_dir: str | None) -> list[str]:
        """Docker arguments for a verified bundle (empty when there is none): its Maven local
        repository, read-only."""
        if dependency_dir is None:
            return []
        source = f"{dependency_dir}/{MAVEN_BUNDLE_REPOSITORY}"
        return ["--mount", f"type=bind,src={source},dst={MAVEN_REPOSITORY_MOUNT},readonly"]


JAVA_CONTAINER = JavaContainerToolchain()
