"""Focused, read-only port. Implementations live in `integrations/jira`."""

from typing import Protocol

from adlc.application.jira.models import JiraIssue


class JiraIssueReader(Protocol):
    async def get_issue(self, issue_ref: str) -> JiraIssue: ...


class JiraAttachmentReader(Protocol):
    async def get_attachment_content(self, attachment_id: str, *, max_bytes: int) -> bytes: ...
