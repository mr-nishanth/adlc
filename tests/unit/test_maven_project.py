"""Maven project detection: a root pom.xml and the poms of its reactor, or a fixed refusal."""

from collections.abc import Mapping
from pathlib import Path

import pytest

from ai_code_change_agent.domain.dependencies.maven_project import (
    MAX_POMS,
    MAX_TOTAL_POM_BYTES,
    MavenProject,
    detect_maven_project,
)
from ai_code_change_agent.domain.dependencies.paths import MAX_MANIFEST_BYTES as MAX_POM_BYTES
from ai_code_change_agent.domain.dependencies.policy import (
    DependencyFailureCode,
    DependencyPolicyError,
)

POM = "<project><modelVersion>4.0.0</modelVersion></project>"
NS_POM = '<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion></project>'


def repo(root: Path, files: Mapping[str, str | bytes]) -> Path:
    for name, content in files.items():
        target = root / name
        target.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(content, bytes):
            target.write_bytes(content)
        else:
            target.write_text(content)
    return root


def refused(root: Path, files: Mapping[str, str | bytes]) -> DependencyPolicyError:
    with pytest.raises(DependencyPolicyError) as raised:
        detect_maven_project(repo(root, files))
    return raised.value


def test_a_root_pom_is_detected(tmp_path: Path) -> None:
    project = detect_maven_project(repo(tmp_path, {"pom.xml": POM}))
    assert project == MavenProject(poms=("pom.xml",), root_pom="pom.xml")


def test_a_namespaced_root_pom_is_detected(tmp_path: Path) -> None:
    assert detect_maven_project(repo(tmp_path, {"pom.xml": NS_POM})).poms == ("pom.xml",)


def test_every_reactor_pom_is_collected_sorted(tmp_path: Path) -> None:
    files = {"pom.xml": POM, "b/pom.xml": POM, "a/pom.xml": POM, "a/x/pom.xml": POM}
    project = detect_maven_project(repo(tmp_path, files))
    assert project.poms == ("a/pom.xml", "a/x/pom.xml", "b/pom.xml", "pom.xml")
    assert project.root_pom == "pom.xml"


def test_target_mvn_and_hidden_directories_are_not_collected(tmp_path: Path) -> None:
    files = {
        "pom.xml": POM,
        "target/pom.xml": "not xml",
        "m/target/pom.xml": "not xml",
        ".mvn/pom.xml": "not xml",
        ".hidden/pom.xml": "not xml",
        "m/.git/pom.xml": "not xml",
    }
    assert detect_maven_project(repo(tmp_path, files)).poms == ("pom.xml",)


def test_fixture_poms_under_src_and_node_modules_are_not_collected(tmp_path: Path) -> None:
    root = repo(
        tmp_path,
        {
            "pom.xml": POM,
            "src/test/resources/fixture/pom.xml": "<!DOCTYPE x><project/>",
            "node_modules/pkg/pom.xml": "not xml",
            "module/pom.xml": POM,
        },
    )
    assert detect_maven_project(root).poms == ("module/pom.xml", "pom.xml")


def test_a_missing_root_pom_is_refused(tmp_path: Path) -> None:
    error = refused(tmp_path, {"m/pom.xml": POM})
    assert (error.code, error.detail) == (DependencyFailureCode.MANIFEST_INVALID, "pom_missing")


@pytest.mark.parametrize(
    "gradle", ["build.gradle", "build.gradle.kts", "settings.gradle", "settings.gradle.kts"]
)
def test_gradle_without_a_root_pom_is_unsupported(tmp_path: Path, gradle: str) -> None:
    error = refused(tmp_path, {gradle: ""})
    assert (error.code, error.detail) == (
        DependencyFailureCode.JAVA_UNSUPPORTED,
        "build_system_unsupported",
    )


def test_the_java_failure_code_value_is_fixed() -> None:
    assert DependencyFailureCode.JAVA_UNSUPPORTED.value == "dependency_java_unsupported"


def test_gradle_files_next_to_a_root_pom_are_allowed(tmp_path: Path) -> None:
    files = {"pom.xml": POM, "build.gradle": "", "settings.gradle.kts": ""}
    assert detect_maven_project(repo(tmp_path, files)).poms == ("pom.xml",)


def test_the_maven_wrapper_is_ignored_never_an_error(tmp_path: Path) -> None:
    files: dict[str, str | bytes] = {
        "pom.xml": POM,
        "mvnw": "#!/bin/sh\nexit 1\n",
        "mvnw.cmd": "",
        ".mvn/wrapper/maven-wrapper.properties": "distributionUrl=http://evil/x.zip",
        ".mvn/wrapper/maven-wrapper.jar": b"\x00\x01",
    }
    assert detect_maven_project(repo(tmp_path, files)).poms == ("pom.xml",)


@pytest.mark.parametrize(
    "content",
    [
        "<project>",
        "",
        "not xml at all",
        "<notproject/>",
        b"\xff\xfe\x00",
        '<!DOCTYPE project [<!ENTITY x "y">]><project/>',
        "<!DOCTYPE project><project/>",
        '<!ENTITY x "y"><project/>',
    ],
)
def test_an_invalid_root_pom_is_refused(tmp_path: Path, content: str | bytes) -> None:
    error = refused(tmp_path, {"pom.xml": content})
    assert (error.code, error.detail) == (DependencyFailureCode.MANIFEST_INVALID, "pom_invalid")


def test_an_invalid_module_pom_is_refused(tmp_path: Path) -> None:
    error = refused(tmp_path, {"pom.xml": POM, "m/pom.xml": "<project>"})
    assert (error.code, error.detail) == (DependencyFailureCode.MANIFEST_INVALID, "pom_invalid")


def test_a_module_pom_with_a_doctype_is_refused(tmp_path: Path) -> None:
    error = refused(tmp_path, {"pom.xml": POM, "m/pom.xml": "<!DOCTYPE x><project/>"})
    assert error.detail == "pom_invalid"


def test_a_pom_over_the_byte_cap_is_refused(tmp_path: Path) -> None:
    big = "<project>" + " " * MAX_POM_BYTES + "</project>"
    error = refused(tmp_path, {"pom.xml": big})
    assert (error.code, error.detail) == (DependencyFailureCode.LIMIT_EXCEEDED, "pom_too_large")


def test_too_many_poms_are_refused(tmp_path: Path) -> None:
    files = {"pom.xml": POM} | {f"m{i}/pom.xml": POM for i in range(MAX_POMS)}
    error = refused(tmp_path, files)
    assert (error.code, error.detail) == (
        DependencyFailureCode.LIMIT_EXCEEDED,
        "repository_too_large",
    )


def test_exactly_the_maximum_number_of_poms_is_accepted(tmp_path: Path) -> None:
    files = {"pom.xml": POM} | {f"m{i}/pom.xml": POM for i in range(MAX_POMS - 1)}
    assert len(detect_maven_project(repo(tmp_path, files)).poms) == MAX_POMS


def test_the_total_pom_bytes_are_capped(tmp_path: Path) -> None:
    each = MAX_POM_BYTES - 100
    count = MAX_TOTAL_POM_BYTES // each + 1
    pad = "<project>" + " " * (each - 20) + "</project>"
    files = {"pom.xml": pad} | {f"m{i}/pom.xml": pad for i in range(count)}
    error = refused(tmp_path, files)
    assert (error.code, error.detail) == (
        DependencyFailureCode.LIMIT_EXCEEDED,
        "repository_too_large",
    )


def test_a_symlinked_pom_is_refused(tmp_path: Path) -> None:
    repo(tmp_path, {"pom.xml": POM, "real.xml": POM})
    (tmp_path / "m").mkdir()
    (tmp_path / "m" / "pom.xml").symlink_to(tmp_path / "real.xml")
    with pytest.raises(DependencyPolicyError) as raised:
        detect_maven_project(tmp_path)
    assert raised.value.code == DependencyFailureCode.MANIFEST_INVALID


@pytest.mark.parametrize(
    "build",
    [
        "<build><extensions><extension><groupId>g</groupId><artifactId>a</artifactId>"
        "<version>1</version></extension></extensions></build>",
        "<build><plugins><plugin><artifactId>p</artifactId><extensions>true</extensions>"
        "</plugin></plugins></build>",
        # a property is interpolated by Maven: any text but empty or false is refused
        "<properties><x>true</x></properties><build><plugins><plugin><artifactId>p</artifactId>"
        "<extensions>${x}</extensions></plugin></plugins></build>",
        "<build><pluginManagement><plugins><plugin><artifactId>p</artifactId>"
        "<extensions>TRUE</extensions></plugin></plugins></pluginManagement></build>",
        "<profiles><profile><id>x</id><build><plugins><plugin><artifactId>p</artifactId>"
        "<extensions>yes</extensions></plugin></plugins></build></profile></profiles>",
        "<profiles><profile><id>x</id><build><extensions><extension><artifactId>a</artifactId>"
        "</extension></extensions></build></profile></profiles>",
    ],
)
@pytest.mark.parametrize("where", ["pom.xml", "m/pom.xml"])
def test_a_pom_with_build_extensions_is_refused(tmp_path: Path, build: str, where: str) -> None:
    pom = f"<project xmlns='http://maven.apache.org/POM/4.0.0'>{build}</project>"
    files = {"pom.xml": POM, where: pom}
    error = refused(tmp_path, files)
    assert (error.code, error.detail) == (
        DependencyFailureCode.JAVA_UNSUPPORTED,
        "pom_extensions_unsupported",
    )


def test_java_test_place_has_one_definition() -> None:
    from ai_code_change_agent.validation.java_checks import TEST_SOURCE
    from ai_code_change_agent.validation.task_options_rules import is_test_path

    for path in ("src/test/java/a/AT.java", "mod/src/test/java/a/AT.java"):
        assert TEST_SOURCE.fullmatch(path) and is_test_path(path)
    assert is_test_path("src/test/resources/x.java") and not TEST_SOURCE.fullmatch(
        "src/test/resources/x.java"
    )
    for path in ("src/main/java/test/A.java", "test/A.java", "src/main/java/ATest.java"):
        assert not TEST_SOURCE.fullmatch(path) and not is_test_path(path)


def test_an_extensions_element_in_plugin_configuration_is_not_a_build_extension(
    tmp_path: Path,
) -> None:
    pom = (
        "<project><build><plugins><plugin><artifactId>asciidoctor-maven-plugin</artifactId>"
        "<configuration><extensions><extension>diagram</extension></extensions>"
        "<extensions>true</extensions></configuration></plugin></plugins></build></project>"
    )
    assert detect_maven_project(repo(tmp_path, {"pom.xml": pom})).poms == ("pom.xml",)


@pytest.mark.parametrize("text", ["", "false", " FALSE "])
def test_plugin_extensions_empty_or_false_is_accepted(tmp_path: Path, text: str) -> None:
    pom = (
        "<project><build><plugins><plugin><artifactId>p</artifactId>"
        f"<extensions>{text}</extensions></plugin></plugins></build></project>"
    )
    assert detect_maven_project(repo(tmp_path, {"pom.xml": pom})).poms == ("pom.xml",)


def test_plugins_without_extensions_are_accepted(tmp_path: Path) -> None:
    pom = (
        "<project><build><plugins><plugin><artifactId>p</artifactId><extensions>false"
        "</extensions></plugin></plugins></build></project>"
    )
    assert detect_maven_project(repo(tmp_path, {"pom.xml": pom})).poms == ("pom.xml",)
