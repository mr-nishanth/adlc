"""Central redaction, per-kind policy and limits in front of any store."""

import hashlib
import uuid
from pathlib import Path

import pytest
from pydantic import BaseModel

from ai_code_change_agent.agents.coding.schemas import ImplementationPlan, PlannedChange
from ai_code_change_agent.application.artifacts.errors import (
    ArtifactRedactionError,
    ArtifactTooLargeError,
)
from ai_code_change_agent.application.artifacts.hashing import (
    canonical_json,
    load_verified,
    store_model,
)
from ai_code_change_agent.application.artifacts.models import ArtifactKind, ArtifactScope
from ai_code_change_agent.application.artifacts.redaction import find_secrets, redact_text
from ai_code_change_agent.application.artifacts.service import (
    REDACT_ON_SECRET,
    STORE_VERBATIM,
    ArtifactService,
    prepare_for_storage,
)
from ai_code_change_agent.application.multirepo.models import ContractDoc
from tests.support.local_artifact_store import LocalFilesystemArtifactStore

K = ArtifactKind
SCOPE = ArtifactScope(uuid.uuid4(), uuid.uuid4())
AWS = "AKIAABCDEFGHIJKLMNOP"
GH = "ghp_" + "a1B2c3D4e5" * 4
PAT = "github_pat_" + "11ABCDEFG0" + "a1B2_c3D4e" * 8  # fine-grained PAT shape (fake)
PEM = "-----BEGIN RSA PRIVATE KEY-----\nMIIEabc\n-----END RSA PRIVATE KEY-----"


@pytest.fixture
def service(tmp_path: Path) -> ArtifactService:
    return ArtifactService(
        LocalFilesystemArtifactStore(tmp_path / "a"),
        max_artifact_bytes=2048,
        max_attempt_bytes=3000,
    )


@pytest.mark.parametrize(
    ("text", "kind"),
    [
        (f"key={AWS}", "aws_access_key"),
        (f"token {GH}", "github_token"),
        (f"APP_GITHUB_TOKEN={PAT}", "github_token"),
        (f"Authorization: Bearer {PAT}", "github_token"),
        (PEM, "private_key"),
        ("sk-ant-" + "x1" * 20, "anthropic_key"),
        ("sk-" + "Ab1" * 10, "api_key"),
        ("xoxb-1234567890-abcdef", "slack_token"),
        ("eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiIxMjM0NTY3ODkwIn0.abcdefghijklmnop", "jwt"),
        ("postgres://app:hunter22@db:5432/x", "url_credentials"),
        ('password = "correct-horse-battery"', "assigned_secret"),
        ("API_KEY: 9f8e7d6c5b4a", "assigned_secret"),
    ],
)
def test_known_secret_shapes_are_found(text: str, kind: str) -> None:
    assert [f.kind for f in find_secrets(text)] == [kind]


@pytest.mark.parametrize(
    "text",
    [
        "def greet(name): return f'Hello, {name}'",
        "password = '<your-password>'",
        "token: ${TOKEN}",
        "secret = changeme",
        "api_key = None",
        "the quick brown fox",
        "sha256 abc123",
        "# set the token to xxxxxxxx",
        "token = get_token()",
        "password = config.password",
        'api_key = os.environ["API_KEY"]',
        "secret = settings.secret_value",
    ],
)
def test_ordinary_code_and_placeholders_are_not_secrets(text: str) -> None:
    assert find_secrets(text) == []


def test_redaction_replaces_values_and_keeps_surrounding_text() -> None:
    cleaned, count = redact_text(f"a {AWS} b {GH} c")
    assert count == 2 and AWS not in cleaned and GH not in cleaned
    assert cleaned.startswith("a [REDACTED:aws_access_key] b ") and cleaned.endswith(" c")


def test_a_fine_grained_pat_is_redacted_from_artifact_text() -> None:
    cleaned, count = redact_text(f"cfg {PAT}\nnext")
    assert count == 1 and PAT not in cleaned and "github_pat_" not in cleaned
    assert cleaned == "cfg [REDACTED:github_token]\nnext"


def test_every_artifact_kind_has_exactly_one_policy() -> None:
    assert set(K) == REDACT_ON_SECRET | STORE_VERBATIM
    assert not STORE_VERBATIM & REDACT_ON_SECRET
    # untrusted binary input, plus the platform's own hashed documents (owner decision 2026-12-14)
    assert {K.JIRA_ATTACHMENT, K.BROWSER_SCREENSHOT, *AS_WRITTEN_KINDS} == STORE_VERBATIM


async def test_attachment_bytes_are_stored_verbatim_and_never_decoded(
    service: ArtifactService,
) -> None:
    scope = ArtifactScope(uuid.uuid4(), uuid.uuid4())
    binary = b"\x89PNG\r\n\x1a\n\xff\xfe" + PAT.encode()  # not UTF-8, with a token-like run
    meta = await service.put(scope, K.JIRA_ATTACHMENT, binary)
    assert await service.get(scope, meta.id) == binary and meta.redactions == 0


@pytest.mark.parametrize("kind", sorted(REDACT_ON_SECRET))
async def test_reports_and_evidence_are_stored_redacted_with_the_stored_hash(
    service: ArtifactService, kind: ArtifactKind
) -> None:
    meta = await service.put(SCOPE, kind, f"leaked {GH} here".encode())
    stored = await service.get(SCOPE, meta.id)
    assert GH.encode() not in stored and b"[REDACTED:github_token]" in stored
    assert meta.redactions == 1 and meta.redaction_version == "1"

    assert meta.sha256 == hashlib.sha256(stored).hexdigest()  # the hash of what was really stored


SUMMARY_FALSE_POSITIVE = "builds the header {'tekion-api-token': tekion_token} for the call"
REAL_LOOKING_KEY = "ghp_" + "a1B2c3D4e5f6G7h8I9j0K1l2M3n4O5p6Q7r8"[:36]
AS_WRITTEN = [
    SUMMARY_FALSE_POSITIVE,
    'raises ValueError(\\"invalid token: expired_credential\\") on bad input',
    'logs "password=hunter2hunter2" at warning',
    'x password=abcdefgh"y',
    'ends with token: abcdefgh"',
    "truncated key -----BEGIN RSA PRIVATE KEY-----\nMIIEabc",
    f"uses {REAL_LOOKING_KEY} as key",
]
AS_WRITTEN_KINDS = [
    K.REPOSITORY_SNAPSHOT,
    K.REPOSITORY_DEPENDENCIES,
    K.IMPLEMENTATION_PLAN,
    K.CHANGESET,
    K.DELIVERY_MANIFEST,
    K.CROSS_REPO_CONTRACT,
]


class _Doc(BaseModel):
    summary: str
    items: list[str]


@pytest.mark.parametrize("kind", AS_WRITTEN_KINDS)
@pytest.mark.parametrize("text", AS_WRITTEN)
async def test_plans_contracts_and_the_like_are_stored_exactly_as_written(
    service: ArtifactService, kind: ArtifactKind, text: str
) -> None:
    scope = ArtifactScope(uuid.uuid4(), uuid.uuid4())
    doc = _Doc(summary=text, items=[text])
    stored = await store_model(service, scope, kind, doc)
    assert await service.get(scope, stored.ref) == canonical_json(doc)  # bytes unchanged
    assert (await service.meta(scope, stored.ref)).redactions == 0
    assert await load_verified(service, scope, stored.ref, stored.sha256, _Doc) == doc


async def test_a_real_looking_key_in_a_plan_is_stored_unchanged_by_owner_decision(
    service: ArtifactService,
) -> None:
    scope = ArtifactScope(uuid.uuid4(), uuid.uuid4())
    plan = ImplementationPlan(
        summary=f"uses {REAL_LOOKING_KEY}",
        changes=[PlannedChange(path="src/app.py", operation="modify", purpose="wire it")],
    )
    stored = await store_model(service, scope, K.IMPLEMENTATION_PLAN, plan)
    loaded = await load_verified(service, scope, stored.ref, stored.sha256, ImplementationPlan)
    assert loaded == plan and REAL_LOOKING_KEY in loaded.summary
    contract = ContractDoc(
        parent_id="p",
        repository_key="r",
        attempt_id="a",
        implementation_report_sha256="0" * 64,
        contract=SUMMARY_FALSE_POSITIVE + REAL_LOOKING_KEY,
    )
    stored = await store_model(service, scope, K.CROSS_REPO_CONTRACT, contract)
    assert await load_verified(service, scope, stored.ref, stored.sha256, ContractDoc) == contract


def test_a_kind_without_a_policy_fails_closed() -> None:
    with pytest.raises(ArtifactRedactionError):
        prepare_for_storage("not_a_kind", b"{}")  # type: ignore[arg-type]


async def test_clean_content_is_stored_unchanged(service: ArtifactService) -> None:
    meta = await service.put(SCOPE, K.IMPLEMENTATION_PLAN, b'{"summary":"fine"}')
    assert await service.get(SCOPE, meta.id) == b'{"summary":"fine"}' and meta.redactions == 0


async def test_binary_content_cannot_be_scanned_so_it_is_refused(service: ArtifactService) -> None:
    with pytest.raises(ArtifactRedactionError):
        await service.put(SCOPE, K.VALIDATION_EVIDENCE, b"\xff\xfe\x00binary")
    assert await service.list(SCOPE) == []


async def test_scanner_failure_fails_closed(
    service: ArtifactService, monkeypatch: pytest.MonkeyPatch
) -> None:
    def boom(_: str) -> tuple[str, int]:
        raise RuntimeError("scanner crashed")

    monkeypatch.setattr("ai_code_change_agent.application.artifacts.service.redact_text", boom)
    with pytest.raises(ArtifactRedactionError):
        await service.put(SCOPE, K.VALIDATION_REPORT, b"{}")
    assert await service.list(SCOPE) == []


async def test_size_limits_per_artifact_and_per_attempt(service: ArtifactService) -> None:
    with pytest.raises(ArtifactTooLargeError):
        await service.put(SCOPE, K.IMPLEMENTATION_PLAN, b"x" * 2049)
    await service.put(SCOPE, K.IMPLEMENTATION_PLAN, b"x" * 2000)
    with pytest.raises(ArtifactTooLargeError, match="quota"):
        await service.put(SCOPE, K.IMPLEMENTATION_PLAN, b"x" * 1500)


async def test_service_delegates_reads_to_the_scoped_store(service: ArtifactService) -> None:
    meta = await service.put(SCOPE, K.IMPLEMENTATION_PLAN, b"hello")
    assert await service.get(SCOPE, meta.id) == b"hello"
    assert await service.meta(SCOPE, meta.id) == meta
    assert await service.exists(SCOPE, meta.id)
    assert await service.verify(SCOPE, meta.id) == meta
    assert await service.list(SCOPE) == [meta]
