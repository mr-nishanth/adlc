"""Artifact service: size limits, central redaction and policy in front of any ArtifactStore.

Composition always wires adapters through this service, so redaction cannot be skipped by a caller.
Every kind is **redacted** (a secret-looking match becomes `[REDACTED:<kind>]` and the run goes on),
except untrusted binary input, which is stored verbatim. The hash that is recorded is the hash of
the redacted bytes that were actually stored.
"""

import json

from ai_code_change_agent.application.artifacts.errors import (
    ArtifactRedactionError,
    ArtifactTooLargeError,
)
from ai_code_change_agent.application.artifacts.hashing import canonical_dumps
from ai_code_change_agent.application.artifacts.models import (
    ArtifactKind,
    ArtifactMeta,
    ArtifactScope,
)
from ai_code_change_agent.application.artifacts.ports import ArtifactStore
from ai_code_change_agent.application.artifacts.redaction import (
    REDACTION_VERSION,
    redact_text,
)

MetaList = list[ArtifactMeta]  # the class defines a method named `list`
K = ArtifactKind
REDACT_ON_SECRET: frozenset[ArtifactKind] = frozenset(
    {
        K.REPOSITORY_SNAPSHOT,
        K.REPOSITORY_DEPENDENCIES,
        K.IMPLEMENTATION_PLAN,
        K.CHANGESET,
        K.DELIVERY_MANIFEST,
        K.CROSS_REPO_CONTRACT,
        K.IMPLEMENTATION_REPORT,
        K.VALIDATION_REPORT,
        K.VALIDATION_EVIDENCE,
        K.DELIVERY_RESULT,
        K.DELIVERY_PROGRESS,
        K.DEPENDENCY_LOCK,
        K.DEPENDENCY_UNAVAILABLE,
        K.AUTOMATIC_DECISION,
        K.JIRA_REPORT,
        K.JIRA_ATTACHMENTS,
        K.BROWSER_EVIDENCE,  # JSON metadata about a screenshot: never page text or form values
    }
)
# Untrusted input stored exactly as received (binary): never decoded, scanned or altered, never
# delivered anywhere; only the coding agent sees it, framed as evidence.
# BROWSER_SCREENSHOT is a PNG of an untrusted page, kept as captured (validated before storage).
STORE_VERBATIM: frozenset[ArtifactKind] = frozenset({K.JIRA_ATTACHMENT, K.BROWSER_SCREENSHOT})


def prepare_for_storage(kind: ArtifactKind, content: bytes) -> tuple[bytes, int]:
    """The central policy: redact, store verbatim or reject. Used by the service and test doubles,
    so a fake can never be more permissive than production.

    Fail closed: content that cannot be scanned as text, a scanner failure, or a kind without a
    policy is rejected.
    """
    if kind in STORE_VERBATIM:
        return content, 0
    try:
        text = content.decode("utf-8")
        if kind in REDACT_ON_SECRET:
            try:
                document = json.loads(text)
            except ValueError:
                cleaned, count = redact_text(text)
                return cleaned.encode("utf-8"), count
            return _redact_document(document, content)
    except Exception as exc:
        raise ArtifactRedactionError from exc
    raise ArtifactRedactionError


def _redact_strings(value: object) -> tuple[object, int]:
    """Redact every string value of a parsed document (keys are left alone), so a redaction can
    never touch an escape sequence or a quote of the serialised JSON. A string never grows."""
    if isinstance(value, str):
        cleaned, count = redact_text(value)
        return (cleaned[: len(value)] if count else value), count
    if isinstance(value, list):
        items = [_redact_strings(v) for v in value]
        return [v for v, _ in items], sum(n for _, n in items)
    if isinstance(value, dict):
        pairs = {k: _redact_strings(v) for k, v in value.items()}
        return {k: v for k, (v, _) in pairs.items()}, sum(n for _, n in pairs.values())
    return value, 0


def _redact_document(document: object, original: bytes) -> tuple[bytes, int]:
    cleaned, count = _redact_strings(document)
    if not count:
        return original, 0  # untouched bytes stay byte-identical
    out = canonical_dumps(cleaned)
    json.loads(out)  # fail closed: broken bytes are never stored
    return out, count


class ArtifactService:
    def __init__(
        self,
        store: ArtifactStore,
        *,
        max_artifact_bytes: int = 5 * 1024 * 1024,
        max_attempt_bytes: int = 50 * 1024 * 1024,
    ) -> None:
        self._store = store
        self._max = max_artifact_bytes
        self._max_attempt = max_attempt_bytes

    async def put(self, scope: ArtifactScope, kind: ArtifactKind, content: bytes) -> ArtifactMeta:
        if len(content) > self._max:
            raise ArtifactTooLargeError
        prepared, redactions = prepare_for_storage(kind, content)
        used = sum(m.size for m in await self._store.list(scope))
        if used + len(prepared) > self._max_attempt:
            raise ArtifactTooLargeError("attempt_artifact_quota_exceeded")
        return await self._store.put(
            scope, kind, prepared, redactions=redactions, redaction_version=REDACTION_VERSION
        )

    async def get(self, scope: ArtifactScope, artifact_id: str) -> bytes:
        return await self._store.get(scope, artifact_id)

    async def meta(self, scope: ArtifactScope, artifact_id: str) -> ArtifactMeta:
        return await self._store.meta(scope, artifact_id)

    async def exists(self, scope: ArtifactScope, artifact_id: str) -> bool:
        return await self._store.exists(scope, artifact_id)

    async def verify(self, scope: ArtifactScope, artifact_id: str) -> ArtifactMeta:
        return await self._store.verify(scope, artifact_id)

    async def list(self, scope: ArtifactScope) -> MetaList:
        return await self._store.list(scope)
