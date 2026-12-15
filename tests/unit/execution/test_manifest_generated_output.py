"""A Maven target/ beside a pom.xml is not walked: it is not counted toward the work-tree limits."""

from pathlib import Path

import pytest

from ai_code_change_agent.application.workspaces.errors import WorkspaceLimitError
from ai_code_change_agent.application.workspaces.generated_output import GeneratedOutput
from ai_code_change_agent.execution import fs

JAVA = GeneratedOutput(("java",))


def _write(root: Path, *paths: str) -> None:
    for p in paths:
        (root / p).parent.mkdir(parents=True, exist_ok=True)
        (root / p).write_bytes(b"x")


def _tree(root: Path, build_files: int) -> None:
    _write(root, "pom.xml", "src/main/java/A.java", "mod/pom.xml", "mod/src/B.java")
    _write(root, *(f"target/classes/C{i}.class" for i in range(build_files)))
    _write(root, *(f"mod/target/surefire-reports/T{i}.xml" for i in range(build_files)))


def test_build_output_alone_crosses_the_entry_cap_without_the_rule(tmp_path: Path) -> None:
    _tree(tmp_path, 30)
    with pytest.raises(WorkspaceLimitError):
        fs.manifest(tmp_path, max_entries=20, max_bytes=10_000)


def test_build_output_is_not_counted_with_the_rule(tmp_path: Path) -> None:
    _tree(tmp_path, 30)
    got = fs.manifest(tmp_path, max_entries=20, max_bytes=10_000, generated=JAVA)
    assert [e.path for e in got.entries] == [
        "mod/pom.xml",
        "mod/src/B.java",
        "pom.xml",
        "src/main/java/A.java",
    ]


def test_build_output_is_not_counted_toward_the_byte_cap(tmp_path: Path) -> None:
    _write(tmp_path, "pom.xml")
    (tmp_path / "target").mkdir()
    (tmp_path / "target" / "big.jar").write_bytes(b"x" * 5000)
    assert fs.manifest(tmp_path, max_entries=10, max_bytes=100, generated=JAVA).paths == {"pom.xml"}


def test_a_target_without_a_pom_beside_it_and_other_families_are_walked(tmp_path: Path) -> None:
    _write(tmp_path, "pom.xml", "src/target/X.java", "lib/target/Y.txt")
    assert fs.manifest(tmp_path, max_entries=10, max_bytes=100, generated=JAVA).paths == {
        "pom.xml",
        "src/target/X.java",
        "lib/target/Y.txt",
    }
    _write(tmp_path, "target/A.class")
    py = GeneratedOutput(("python",))
    assert (
        "target/A.class" in fs.manifest(tmp_path, max_entries=10, max_bytes=100, generated=py).paths
    )


def test_a_target_the_baseline_tracks_is_walked(tmp_path: Path) -> None:
    _write(tmp_path, "pom.xml", "target/keep.txt", "target/new.class")
    rule = GeneratedOutput(("java",), frozenset({"target/keep.txt"}))
    got = fs.manifest(tmp_path, max_entries=10, max_bytes=100, generated=rule)
    assert got.paths == {"pom.xml", "target/keep.txt", "target/new.class"}


def test_a_symlinked_target_still_fails_closed(tmp_path: Path) -> None:
    from ai_code_change_agent.application.workspaces.errors import UnsupportedEntryError

    _write(tmp_path, "pom.xml")
    (tmp_path / "elsewhere").mkdir()
    (tmp_path / "target").symlink_to(tmp_path / "elsewhere")
    with pytest.raises(UnsupportedEntryError):
        fs.manifest(tmp_path, max_entries=10, max_bytes=100, generated=JAVA)


def test_without_the_rule_the_manifest_is_unchanged(tmp_path: Path) -> None:
    _tree(tmp_path, 2)
    assert len(fs.manifest(tmp_path, max_entries=100, max_bytes=10_000).entries) == 4 + 4
