"""Discovery, merge and bundle of the npm dependency toolchain, against the ecosystem fixtures
(package.json + lockfile only; no download, no npm)."""

import json
from pathlib import Path
from typing import Any

import pytest

from ai_code_change_agent.application.dependencies.node import (
    INSTALL_SCRIPTS_WARNING,
    NODE_PROJECT_REQUEST,
    NodeDependencyToolchain,
    decode_inputs,
    encode_inputs,
)
from ai_code_change_agent.application.dependencies.ports import DependencyBundle, NodeProjectFiles
from ai_code_change_agent.domain.dependencies.manifests import ManifestDiscoveryResult
from ai_code_change_agent.domain.dependencies.policy import DependencyPolicyError, DependencyRequest
from ai_code_change_agent.orchestration.steps import RepositoryDependenciesDoc

REGISTRY = "https://registry.npmjs.org/"
INTEGRITY = "sha512-" + "A" * 86 + "=="


def tarball(name: str, **extra: Any) -> dict[str, Any]:
    return {
        "version": "1.0.0",
        "resolved": f"{REGISTRY}{name}/-/{name}-1.0.0.tgz",
        "integrity": INTEGRITY,
        **extra,
    }


def project(
    tmp_path: Path, package: dict[str, Any], packages: dict[str, Any], **files: str
) -> Path:
    (tmp_path / "package.json").write_text(json.dumps(package))
    lock = {
        "lockfileVersion": 3,
        "packages": {
            "": {
                "dependencies": package.get("dependencies", {}),
                "devDependencies": package.get("devDependencies", {}),
            },
            **{f"node_modules/{k}": v for k, v in packages.items()},
        },
    }
    (tmp_path / "package-lock.json").write_text(json.dumps(lock))
    for name, text in files.items():
        (tmp_path / name).write_text(text)
    return tmp_path


class FakePreparer:
    def __init__(self) -> None:
        self.staged: list[NodeProjectFiles] = []
        self.prepared: list[tuple[DependencyRequest, ...]] = []

    def stage(self, files: NodeProjectFiles) -> None:
        self.staged.append(files)

    async def prepare(self, requests: tuple[DependencyRequest, ...]) -> DependencyBundle | None:
        self.prepared.append(requests)
        return DependencyBundle("key", "lock", "/bundle/node_modules", ())


def toolchain(preparer: FakePreparer | None = None) -> NodeDependencyToolchain:
    return NodeDependencyToolchain(registry_url=REGISTRY, preparer=preparer)


# React/Vite-style, Express-style, plain JS and TypeScript are all "an npm project": the same
# path, no per-framework code.
ECOSYSTEMS = {
    "react-vite": (
        {
            "scripts": {"build": "vite build", "lint": "eslint ."},
            "dependencies": {"react": "18.3.1", "react-dom": "18.3.1"},
            "devDependencies": {"vite": "5.4.0", "esbuild": "0.24.0"},
        },
        {
            "react": tarball("react"),
            "react-dom": tarball("react-dom"),
            "vite": tarball("vite"),
            "esbuild": tarball("esbuild", hasInstallScript=True),
        },
    ),
    "express": (
        {"scripts": {"start": "node server.js"}, "dependencies": {"express": "4.21.0"}},
        {"express": tarball("express")},
    ),
    "plain-js": ({"dependencies": {"ms": "2.1.3"}}, {"ms": tarball("ms")}),
    "typescript": (
        {"scripts": {"typecheck": "tsc --noEmit"}, "devDependencies": {"typescript": "5.6.3"}},
        {"typescript": tarball("typescript")},
    ),
}


@pytest.mark.parametrize("name", sorted(ECOSYSTEMS))
async def test_every_ecosystem_takes_the_same_discovery_and_bundle_path(
    tmp_path: Path, name: str
) -> None:
    package, packages = ECOSYSTEMS[name]
    root = project(tmp_path, {"name": name, **package}, packages)
    preparer = FakePreparer()
    chain = toolchain(preparer)

    found = await chain.discover(root)
    requests = chain.merge(found, [])
    bundle = await chain.bundle(requests)

    assert found.source_kind == "package-lock.json"
    assert found.sources == ("package.json", "package-lock.json")
    assert [r.name for r in found.categories.runtime] == sorted(package.get("dependencies", {}))
    assert (INSTALL_SCRIPTS_WARNING in found.warnings) == (name == "react-vite")
    (request,) = requests
    assert request.name == NODE_PROJECT_REQUEST and len(request.hashes) == 2
    assert preparer.staged == [decode_inputs(found.node_inputs)]
    assert preparer.prepared == [requests]
    assert bundle is not None


async def test_the_lockfile_is_carried_byte_for_byte_through_the_stored_document(
    tmp_path: Path,
) -> None:
    root = project(tmp_path, {"dependencies": {"ms": "2.1.3"}}, {"ms": tarball("ms")})
    found = await toolchain().discover(root)
    again = RepositoryDependenciesDoc.from_result(found)
    restored = RepositoryDependenciesDoc.model_validate_json(again.model_dump_json()).to_result()
    files = decode_inputs(restored.node_inputs)
    assert files.package_lock == (root / "package-lock.json").read_bytes()
    assert files.package_json == (root / "package.json").read_bytes()


@pytest.mark.parametrize(
    ("package", "packages", "detail"),
    [
        (
            {"dependencies": {"x": "github:o/r"}},
            {"x": tarball("x", resolved="git+ssh://g/x")},
            None,
        ),
        ({"dependencies": {"x": "1.0.0"}}, {"x": tarball("x", integrity="")}, None),
        ({"workspaces": ["a"], "dependencies": {}}, {}, "workspaces_unsupported"),
        ({"packageManager": "pnpm@9.0.0"}, {}, "package_manager_unsupported"),
    ],
)
async def test_an_unsupported_project_is_refused_with_a_fixed_code(
    tmp_path: Path, package: dict[str, Any], packages: dict[str, Any], detail: str | None
) -> None:
    root = project(tmp_path, package, packages)
    with pytest.raises(DependencyPolicyError) as caught:
        await toolchain().discover(root)
    assert caught.value.code in {"dependency_node_unsupported"}
    if detail:
        assert caught.value.detail == detail


async def test_no_lockfile_is_refused(tmp_path: Path) -> None:
    (tmp_path / "package.json").write_text("{}")
    with pytest.raises(DependencyPolicyError, match="dependency_manifest_invalid"):
        await toolchain().discover(tmp_path)


def test_the_plan_cannot_add_packages(tmp_path: Path) -> None:
    with pytest.raises(DependencyPolicyError) as caught:
        toolchain().merge(ManifestDiscoveryResult(), ["left-pad"])
    assert caught.value.detail == "plan_dependencies_unsupported"


def test_nothing_discovered_means_nothing_to_bundle() -> None:

    assert toolchain().merge(ManifestDiscoveryResult(), []) == ()


async def test_a_bundle_without_a_preparer_is_unavailable_and_nothing_is_a_no_op() -> None:
    assert await toolchain().bundle(()) is None
    with pytest.raises(DependencyPolicyError, match="dependency_preparation_unavailable"):
        await toolchain().bundle((DependencyRequest(NODE_PROJECT_REQUEST),))


def test_the_stored_inputs_round_trip_and_garbage_is_refused() -> None:
    files = NodeProjectFiles(b'{"a":1}', b'{"b":2}')
    assert decode_inputs(encode_inputs(files)) == files
    for blob in ("", "not base64!", "AAAA", encode_inputs(files)[:-8]):
        with pytest.raises(DependencyPolicyError, match="dependency_manifest_invalid"):
            decode_inputs(blob)
