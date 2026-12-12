"""The lockfile policy of the npm dependency path: only approved-registry https tarballs with an
integrity value; every other source is refused, never skipped (no network, no npm)."""

import copy
from typing import Any

import pytest

from ai_code_change_agent.domain.dependencies.node_project import (
    NODE_MAX_PACKAGES,
    validate_node_lock,
)
from ai_code_change_agent.domain.dependencies.policy import DependencyPolicyError

REGISTRY = "https://registry.npmjs.org/"
INTEGRITY = "sha512-" + "A" * 86 + "=="


def entry(name: str, **extra: Any) -> dict[str, Any]:
    return {
        "version": "1.0.0",
        "resolved": f"https://registry.npmjs.org/{name}/-/{name}-1.0.0.tgz",
        "integrity": INTEGRITY,
        **extra,
    }


def lock(**packages: dict[str, Any]) -> dict[str, Any]:
    return {
        "lockfileVersion": 3,
        "packages": {
            "": {"dependencies": {"ms": "1.0.0"}, "devDependencies": {"typescript": "5.0.0"}},
            **{f"node_modules/{k}": v for k, v in packages.items()},
        },
    }


def refusal(document: dict[str, Any], **kw: Any) -> DependencyPolicyError:
    with pytest.raises(DependencyPolicyError) as caught:
        validate_node_lock(document, REGISTRY, **kw)
    return caught.value


def test_a_registry_lock_is_accepted_and_summarised() -> None:
    found = validate_node_lock(
        lock(ms=entry("ms"), esbuild=entry("esbuild", hasInstallScript=True)), REGISTRY
    )
    assert found.packages == 2
    assert found.install_scripts == ("esbuild",)  # reported, not refused
    assert found.dependencies == ("ms",)
    assert found.dev_dependencies == ("typescript",)


def test_a_scoped_and_a_nested_package_are_accepted() -> None:
    document = lock(**{"@types/node": entry("@types/node"), "a/node_modules/b": entry("b")})
    assert validate_node_lock(document, REGISTRY).packages == 2


@pytest.mark.parametrize(
    "resolved",
    [
        "git+ssh://git@github.com/o/r.git#abc",
        "git+https://github.com/o/r.git",
        "file:../local",
        "http://registry.npmjs.org/ms/-/ms-1.0.0.tgz",
        "https://evil.example.com/ms-1.0.0.tgz",
        "https://registry.npmjs.org.evil.example.com/ms-1.0.0.tgz",
        "https://user:pw@registry.npmjs.org/ms/-/ms-1.0.0.tgz",
        "https://registry.npmjs.org:8443/ms/-/ms-1.0.0.tgz",
        "https://example.com/pkg.tgz",
        "",
    ],
)
def test_a_source_other_than_the_approved_registry_over_https_is_refused(resolved: str) -> None:
    error = refusal(lock(ms=entry("ms", resolved=resolved)))
    assert (error.code, error.detail) == ("dependency_node_unsupported", "lock_source_unsupported")


def test_a_link_a_workspace_and_an_entry_without_a_source_are_refused() -> None:
    link = {"resolved": "packages/lib", "link": True}
    for document in (
        lock(lib=link),
        {**lock(), "packages": {"": {}, "packages/lib": {"version": "1.0.0"}}},
        lock(ms={"version": "1.0.0", "integrity": INTEGRITY}),
    ):
        assert refusal(document).detail == "lock_source_unsupported"


def test_a_bundled_package_without_a_source_is_part_of_its_parent() -> None:
    assert validate_node_lock(lock(ms=entry("ms"), b={"version": "1", "inBundle": True}), REGISTRY)


@pytest.mark.parametrize("integrity", [None, "", "sha1-abc=", "md5-abc", 5, "sha512-"])
def test_a_missing_or_weak_integrity_is_refused(integrity: object) -> None:
    document = lock(ms=entry("ms"))
    document["packages"]["node_modules/ms"]["integrity"] = integrity
    assert refusal(document).detail == "lock_integrity_missing"


def test_a_malformed_lock_is_refused() -> None:
    documents: list[dict[str, Any]] = [
        {},
        {"packages": []},
        {"packages": {}},
        {"packages": {"": 1}},
    ]
    for document in documents:
        assert refusal(copy.deepcopy(document)).code == "dependency_manifest_invalid"


def test_a_lock_larger_than_the_limit_is_refused() -> None:
    document = lock(**{f"p{i}": entry("p") for i in range(4)})
    assert refusal(document, max_packages=3).code == "dependency_limit_exceeded"
    assert NODE_MAX_PACKAGES >= 1000  # an npm closure is large; the limit is a bound, not a few
