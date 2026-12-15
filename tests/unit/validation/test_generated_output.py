from ai_code_change_agent.application.workspaces.models import ChangeOp, TreeEntry, TreeManifest
from ai_code_change_agent.validation.git_inspector import changed_paths, without_generated_output


def _tree(*paths: str) -> TreeManifest:
    return TreeManifest(tuple(TreeEntry(p, 1, "a" * 64, False) for p in paths))


BASE = _tree("pom.xml", "src/main/java/acme/App.java", "mod/pom.xml", "mod/src/A.java")


def test_maven_build_output_never_enters_the_changeset() -> None:
    work = _tree(
        *(e.path for e in BASE.entries),
        "target/classes/acme/App.class",
        "target/maven-status/x.lst",
        "mod/target/test-classes/ATest.class",
        "mod/target/surefire-reports/TEST-A.xml",
        "src/test/java/acme/AppTest.java",
    )
    ops = without_generated_output(changed_paths(BASE, work), work, ("java",))
    assert ops == {"src/test/java/acme/AppTest.java": ChangeOp.CREATE}


def test_a_package_named_target_is_a_source_not_build_output() -> None:
    work = _tree(*(e.path for e in BASE.entries), "src/main/java/acme/target/Goal.java")
    ops = without_generated_output(changed_paths(BASE, work), work, ("java",))
    assert ops == {"src/main/java/acme/target/Goal.java": ChangeOp.CREATE}


def test_a_deleted_poms_target_is_still_build_output() -> None:
    base = _tree("pom.xml", "mod/pom.xml", "mod/src/A.java")
    work = _tree("pom.xml", "mod/target/classes/A.class")
    ops = without_generated_output(changed_paths(base, work), work, ("java",))
    assert ops == {"mod/pom.xml": ChangeOp.DELETE, "mod/src/A.java": ChangeOp.DELETE}


def test_tracked_target_files_and_other_families_are_left_alone() -> None:
    base = _tree("pom.xml", "target/keep.txt")
    work = _tree("pom.xml", "target/keep.txt", "target/new.class")
    assert without_generated_output(changed_paths(base, work), work, ("python",)) == {
        "target/new.class": ChangeOp.CREATE
    }
    gone = _tree("pom.xml")
    assert without_generated_output(changed_paths(base, gone), gone, ("java",)) == {
        "target/keep.txt": ChangeOp.DELETE
    }
