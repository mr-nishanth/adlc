"""Detection of the Maven project a Java repository must be (read-only, nothing executed).

Everything comes from repository evidence: a root pom.xml. Every pom.xml below it (the reactor) is
collected, except under target/, .mvn/, node_modules/, src/ (test fixture poms) and hidden
directories; a module directory is never called src. Versions, modules and dependencies
are not read: Maven resolves those itself. mvnw and .mvn/wrapper are ignored, never run and never an
error; the container supplies the one Maven. A pom whose build (or a profile's build) declares
<extensions>, or a plugin <extensions>, other than empty or false (a property such as ${x}
included) is refused, since Maven would run that code during dependency preparation; extensions
inherited from a parent pom outside the repository are not detected. A Gradle-only project is
refused. Every refusal is a DependencyPolicyError with a fixed code and detail token; none of them
is ever "tests not run".
"""

import os
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from pathlib import Path

from ai_code_change_agent.domain.dependencies.manifests import _SafeRepoReader
from ai_code_change_agent.domain.dependencies.policy import (
    DependencyFailureCode,
    DependencyPolicyError,
)

# The pinned Java execution runtime: the JDK major of the image base and the Apache Maven release
# in it (docker/execution-java/Dockerfile is tested against both; one definition).
JAVA_RUNTIME_MAJOR = 21
MAVEN_VERSION = "3.9.16"

MAX_POMS = 200
MAX_TOTAL_POM_BYTES = 8 * 1_048_576
_MAX_WALK_ENTRIES = 20_000
_ROOT_POM = "pom.xml"
_GRADLE_FILES = ("build.gradle", "build.gradle.kts", "settings.gradle", "settings.gradle.kts")
_PRUNED_DIRS = frozenset({"target", ".mvn", "node_modules", "src"})
_FORBIDDEN_DECLARATIONS = ("<!doctype", "<!entity")


@dataclass(frozen=True)
class MavenProject:
    poms: tuple[str, ...]  # every reactor pom, relative paths, sorted; root_pom is one of them
    root_pom: str


def _refuse(code: DependencyFailureCode, detail: str) -> DependencyPolicyError:
    return DependencyPolicyError(code, detail=detail)


def _too_large() -> DependencyPolicyError:
    return _refuse(DependencyFailureCode.LIMIT_EXCEEDED, "repository_too_large")


def _pom_paths(root: Path) -> list[str]:
    found: list[str] = []
    seen = 0
    for current, dirs, files in os.walk(root, followlinks=False):
        dirs[:] = sorted(d for d in dirs if d not in _PRUNED_DIRS and not d.startswith("."))
        seen += len(dirs) + len(files)
        if seen > _MAX_WALK_ENTRIES:
            raise _too_large()
        if _ROOT_POM in files:
            found.append(Path(current, _ROOT_POM).relative_to(root).as_posix())
            if len(found) > MAX_POMS:
                raise _too_large()
    return sorted(found)


def _check_well_formed(raw: bytes) -> None:
    """A pom is UTF-8 XML with a <project> root and no DOCTYPE or ENTITY declaration."""
    try:
        text = raw.decode("utf-8").lower()
        if any(marker in text for marker in _FORBIDDEN_DECLARATIONS):
            raise ValueError("declaration")
        root = ET.fromstring(raw)  # noqa: S314 - declarations refused above
    except (UnicodeError, ValueError, LookupError, ET.ParseError, RecursionError):
        raise _refuse(DependencyFailureCode.MANIFEST_INVALID, "pom_invalid") from None
    if root.tag.rpartition("}")[2] != "project":
        raise _refuse(DependencyFailureCode.MANIFEST_INVALID, "pom_invalid")
    if _declares_build_extensions(root):
        # a build extension or a plugin with extensions=true is loaded and run by Maven for any
        # goal, including during dependency preparation: refused, never run
        raise _refuse(DependencyFailureCode.JAVA_UNSUPPORTED, "pom_extensions_unsupported")


def _declares_build_extensions(project: ET.Element) -> bool:
    """True when this pom declares `<build><extensions>` or a plugin `<extensions>` (in build,
    pluginManagement, or the same under a profile) that is not empty or false. Plugin
    configuration elements that merely carry the name are not build extensions. A property
    (`${x}`) is interpolated by Maven, so any other text is refused. Extensions inherited from a
    parent pom outside the repository are not seen here."""
    builds = [*project.findall("{*}build"), *project.findall("{*}profiles/{*}profile/{*}build")]
    for build in builds:
        found = [
            *build.findall("{*}extensions"),
            *build.findall("{*}plugins/{*}plugin/{*}extensions"),
            *build.findall("{*}pluginManagement/{*}plugins/{*}plugin/{*}extensions"),
        ]
        if any(len(e) or (e.text or "").strip().lower() not in ("", "false") for e in found):
            return True
    return False


def detect_maven_project(repo_root: Path) -> MavenProject:
    reader = _SafeRepoReader(repo_root)
    if not reader.exists_regular(_ROOT_POM):
        if any(reader.exists_regular(name) for name in _GRADLE_FILES):
            raise _refuse(DependencyFailureCode.JAVA_UNSUPPORTED, "build_system_unsupported")
        raise _refuse(DependencyFailureCode.MANIFEST_INVALID, "pom_missing")
    poms = _pom_paths(repo_root)
    total = 0
    for relpath in poms:
        try:
            raw = reader.read_bytes(relpath)
        except DependencyPolicyError as exc:
            if exc.code == DependencyFailureCode.LIMIT_EXCEEDED:
                raise _refuse(DependencyFailureCode.LIMIT_EXCEEDED, "pom_too_large") from None
            raise
        total += len(raw)
        if total > MAX_TOTAL_POM_BYTES:
            raise _too_large()
        _check_well_formed(raw)
    return MavenProject(poms=tuple(poms), root_pom=_ROOT_POM)
