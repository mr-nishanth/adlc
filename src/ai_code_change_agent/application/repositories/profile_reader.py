"""The repository profile an attempt runs with: a built-in default profile, by its version id.

There is no other profile source. Each id is derived from its built-in document's content, so an
attempt that stored the id of an earlier default fails closed instead of silently switching."""

import uuid

from ai_code_change_agent.application.errors import WorkflowPreconditionError
from ai_code_change_agent.domain.repositories.profile import RepositoryProfile
from ai_code_change_agent.domain.repositories.templates import (
    BUILTIN_PROFILE_VERSION_ID,
    JAVA_PROFILE_VERSION_ID,
    NODE_PROFILE_VERSION_ID,
    builtin_profile,
    java_profile,
    node_profile,
)


class ProfileReader:
    async def get(self, version_id: uuid.UUID) -> RepositoryProfile:
        if version_id == BUILTIN_PROFILE_VERSION_ID:
            return builtin_profile()
        if version_id == NODE_PROFILE_VERSION_ID:
            return node_profile()
        if version_id == JAVA_PROFILE_VERSION_ID:
            return java_profile()
        # an id this build does not know: a request stored by an earlier release, or a
        # built-in profile that changed since
        raise WorkflowPreconditionError("profile_version_unknown_rerun_the_story")
