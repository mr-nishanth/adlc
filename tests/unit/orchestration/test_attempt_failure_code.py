"""An attempt that ends on a workspace runtime error records the error's own cause, not the
generic class code (the KAN batch showed only `workspace_runtime_failed`)."""

import pytest

from adlc.application.workspaces.errors import WorkspaceLimitError, WorkspaceRuntimeError
from adlc.orchestration.steps import _cause_chain, _code


@pytest.mark.parametrize("cause", ["docker_unavailable", "sandbox_start_failed", "disk_exhausted"])
def test_a_runtime_error_names_its_cause(cause: str) -> None:
    assert _code(WorkspaceRuntimeError(cause)) == cause


def test_a_runtime_error_without_a_code_message_keeps_the_class_code() -> None:
    assert _code(WorkspaceRuntimeError()) == "workspace_runtime_failed"
    assert _code(WorkspaceRuntimeError("/host/path says no")) == "workspace_runtime_failed"


def test_other_errors_keep_their_fixed_code() -> None:
    assert _code(WorkspaceLimitError()) == "workspace_limit_exceeded"
    assert _code(ValueError("x")) == "valueerror"


def test_the_log_names_the_cause_chain_by_class_never_by_message() -> None:
    try:
        try:
            raise OSError("/secret/path refused")
        except OSError as inner:
            raise WorkspaceRuntimeError("docker_unavailable") from inner
    except WorkspaceRuntimeError as exc:
        assert _cause_chain(exc) == ["WorkspaceRuntimeError", "OSError"]
