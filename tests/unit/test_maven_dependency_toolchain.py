"""Discovery, merge and bundle of the Maven dependency toolchain, against the Java fixtures (poms
only; nothing is downloaded and no Maven runs)."""

import shutil
from pathlib import Path

import pytest

from ai_code_change_agent.application.dependencies.maven import (
    MAVEN_PROJECT_REQUEST,
    MavenDependencyToolchain,
    decode_inputs,
    encode_inputs,
    project_digest,
)
from ai_code_change_agent.application.dependencies.ports import DependencyBundle, MavenProjectFiles
from ai_code_change_agent.domain.dependencies.policy import DependencyPolicyError, DependencyRequest
from ai_code_change_agent.orchestration.steps import RepositoryDependenciesDoc

FIXTURES = Path(__file__).parent.parent / "fixtures" / "java"
REPOSITORY = "https://repo.maven.apache.org/maven2"


class FakePreparer:
    def __init__(self) -> None:
        self.staged: list[MavenProjectFiles] = []
        self.prepared: list[tuple[DependencyRequest, ...]] = []

    def stage(self, files: MavenProjectFiles) -> None:
        self.staged.append(files)

    async def prepare(self, requests: tuple[DependencyRequest, ...]) -> DependencyBundle | None:
        self.prepared.append(requests)
        return DependencyBundle("key", "digest", "/bundle", ())


def toolchain(preparer: FakePreparer | None = None) -> MavenDependencyToolchain:
    return MavenDependencyToolchain(repository_url=REPOSITORY, preparer=preparer)


def repo(tmp_path: Path, name: str) -> Path:
    shutil.copytree(FIXTURES / name, tmp_path / "repo")
    return tmp_path / "repo"


@pytest.mark.parametrize("name", ["junit5", "junit4", "multimodule", "bound-plugin"])
async def test_every_maven_project_takes_the_same_discovery_and_bundle_path(
    tmp_path: Path, name: str
) -> None:
    root = repo(tmp_path, name)
    preparer = FakePreparer()
    chain = toolchain(preparer)

    found = await chain.discover(root)
    requests = chain.merge(found, [])
    bundle = await chain.bundle(requests)

    expected = sorted(
        p.relative_to(root).as_posix() for p in root.rglob("pom.xml") if "src" not in p.parts
    )
    assert found.source_kind == "pom.xml"
    assert list(found.sources) == expected
    assert found.provisioned == () and found.categories.runtime == ()  # Maven resolves them
    (request,) = requests
    assert request.name == MAVEN_PROJECT_REQUEST and len(request.hashes) == 1
    (staged,) = preparer.staged
    assert staged == decode_inputs(found.maven_inputs)
    assert [path for path, _ in staged.poms] == expected
    assert preparer.prepared == [requests]
    assert bundle is not None


async def test_only_poms_are_carried_and_byte_for_byte(tmp_path: Path) -> None:
    root = repo(tmp_path, "multimodule")
    (root / "mvnw").write_text("#!/bin/sh\nexit 1\n")
    (root / ".mvn").mkdir()
    (root / ".mvn" / "maven.config").write_text("-Dx=y")
    found = await toolchain().discover(root)
    again = RepositoryDependenciesDoc.from_result(found)
    restored = RepositoryDependenciesDoc.model_validate_json(again.model_dump_json()).to_result()
    files = decode_inputs(restored.maven_inputs)
    assert restored.source_kind == "pom.xml"
    assert {p for p, _ in files.poms} == {"pom.xml", "module-a/pom.xml", "module-b/pom.xml"}
    for path, raw in files.poms:
        assert raw == (root / path).read_bytes()
    assert project_digest(files) == project_digest(decode_inputs(found.maven_inputs))


async def test_the_request_names_the_exact_poms(tmp_path: Path) -> None:
    root = repo(tmp_path, "junit5")
    chain = toolchain()
    first = chain.merge(await chain.discover(root), [])
    (root / "pom.xml").write_text((root / "pom.xml").read_text() + "<!-- changed -->")
    second = chain.merge(await chain.discover(root), [])
    assert first != second


async def test_a_plan_that_adds_packages_is_refused(tmp_path: Path) -> None:
    chain = toolchain(FakePreparer())
    found = await chain.discover(repo(tmp_path, "junit5"))
    with pytest.raises(DependencyPolicyError) as caught:
        chain.merge(found, ["commons-io"])
    assert caught.value.code == "dependency_java_unsupported"
    assert caught.value.detail == "plan_dependencies_unsupported"


async def test_without_a_preparer_a_bundle_is_unavailable(tmp_path: Path) -> None:
    chain = toolchain(None)
    requests = chain.merge(await chain.discover(repo(tmp_path, "junit5")), [])
    with pytest.raises(DependencyPolicyError, match="dependency_preparation_unavailable"):
        await chain.bundle(requests)
    assert await chain.bundle(()) is None


async def test_a_gradle_only_repository_is_refused_not_ignored(tmp_path: Path) -> None:
    (tmp_path / "build.gradle").write_text("plugins {}")
    with pytest.raises(DependencyPolicyError) as caught:
        await toolchain().discover(tmp_path)
    assert caught.value.code == "dependency_java_unsupported"


@pytest.mark.parametrize(
    "poms",
    [
        (("../pom.xml", b"<project/>"),),
        (("pom.xml", b"<project/>"), ("/etc/pom.xml", b"<project/>")),
        (("pom.xml", b"<project/>"), (".hidden/pom.xml", b"<project/>")),
        (("pom.xml", b"<project/>"), ("a/../pom.xml", b"<project/>")),
        (("pom.xml", b"<project/>"), ("a/settings.xml", b"<project/>")),
        (("module/pom.xml", b"<project/>"),),  # no root pom
        (("pom.xml", b"<project/>"), ("pom.xml", b"<project/>")),  # duplicate
        (("pom.xml", b"<project/>"), ("a b/pom.xml", b"<project/>")),
        (),
    ],
)
def test_pom_paths_are_checked_whatever_produced_them(poms: tuple[tuple[str, bytes], ...]) -> None:
    with pytest.raises(DependencyPolicyError) as caught:
        MavenProjectFiles(poms)
    assert caught.value.code == "dependency_manifest_invalid"


def test_a_corrupt_blob_is_refused() -> None:
    for blob in (
        "not base64!",
        "AAAA",
        encode_inputs(MavenProjectFiles((("pom.xml", b"x"),)))[:-8],
    ):
        with pytest.raises(DependencyPolicyError) as caught:
            decode_inputs(blob)
        assert caught.value.code == "dependency_manifest_invalid"
