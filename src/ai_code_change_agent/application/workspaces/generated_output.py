"""Build output a toolchain's own commands leave in the work tree: the one definition.

Python avoids it at the source (PYTHONDONTWRITEBYTECODE) and Node mounts node_modules read-only;
Maven has no such switch, so a `target/` directory beside a pom.xml is generated output. It is
never a change (the changeset leaves it out) and it is not counted toward the work-tree limits
(the manifest does not walk it), unless the baseline itself tracks files there."""

from collections.abc import Iterable
from dataclasses import dataclass

# toolchain family -> (project file, output directory beside it)
_OUTPUT = {"java": ("pom.xml", "target")}


def output_prefixes(toolchains: Iterable[str], paths: Iterable[str]) -> tuple[str, ...]:
    """The directory prefixes (with a trailing slash) of generated output: the output directory
    beside every project file among `paths`, for the given toolchain families."""
    rules = [rule for family in toolchains if (rule := _OUTPUT.get(family)) is not None]
    found: set[str] = set()
    for path in paths:
        head, _, name = path.rpartition("/")
        for project_file, dirname in rules:
            if name == project_file:
                found.add(f"{head}/{dirname}/" if head else f"{dirname}/")
    return tuple(sorted(found))


@dataclass(frozen=True)
class GeneratedOutput:
    """Which directories a tree walk leaves out: the generated output of `toolchains`, except a
    directory under which the baseline (`tracked` paths) holds files, which is walked as usual."""

    toolchains: tuple[str, ...] = ()
    tracked: frozenset[str] = frozenset()

    def skipped(self, rel_dir: str, dirs: Iterable[str], files: Iterable[str]) -> frozenset[str]:
        """The subdirectory names of `rel_dir` (`""` is the root) the walk must not enter."""
        here = f"{rel_dir}/" if rel_dir else ""
        prefixes = set(output_prefixes(self.toolchains, (f"{here}{name}" for name in files)))
        return frozenset(
            d
            for d in dirs
            if f"{here}{d}/" in prefixes
            and not any(t.startswith(f"{here}{d}/") for t in self.tracked)
        )
