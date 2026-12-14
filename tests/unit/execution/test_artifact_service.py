"""Central redaction, per-kind policy and limits in front of any store."""

import hashlib
import json
import uuid
from pathlib import Path

import pytest

from ai_code_change_agent.agents.coding.schemas import ImplementationPlan, PlannedChange
from ai_code_change_agent.application.artifacts.errors import (
    ArtifactRedactionError,
    ArtifactTooLargeError,
)
from ai_code_change_agent.application.artifacts.hashing import (
    canonical_dumps,
    load_verified,
    store_model,
)
from ai_code_change_agent.application.artifacts.models import ArtifactKind, ArtifactScope
from ai_code_change_agent.application.artifacts.redaction import find_secrets, redact_text
from ai_code_change_agent.application.artifacts.service import (
    REDACT_ON_SECRET,
    STORE_VERBATIM,
    ArtifactService,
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
    # only untrusted input bytes, nothing platform-made: Story attachments and page screenshots
    assert {K.JIRA_ATTACHMENT, K.BROWSER_SCREENSHOT} == STORE_VERBATIM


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
    import hashlib

    assert meta.sha256 == hashlib.sha256(stored).hexdigest()  # the hash of what was really stored


SUMMARY_FALSE_POSITIVE = "builds the header {'tekion-api-token': tekion_token} for the call"
REAL_LOOKING_KEY = "ghp_" + "a1B2c3D4e5f6G7h8I9j0K1l2M3n4O5p6Q7r8"[:36]


def _plan(summary: str) -> ImplementationPlan:
    return ImplementationPlan(
        summary=summary[:2000],
        changes=[PlannedChange(path="src/app.py", operation="modify", purpose="wire the header")],
    )


def _contract(text: str) -> ContractDoc:
    return ContractDoc(
        parent_id="p",
        repository_key="r",
        attempt_id="a",
        implementation_report_sha256="0" * 64,
        contract=text,
    )


@pytest.mark.parametrize("summary", [SUMMARY_FALSE_POSITIVE, f"uses {REAL_LOOKING_KEY} as key"])
async def test_a_plan_with_secret_looking_text_is_stored_redacted_and_loads_again(
    service: ArtifactService, summary: str
) -> None:
    scope = ArtifactScope(uuid.uuid4(), uuid.uuid4())
    stored = await store_model(service, scope, K.IMPLEMENTATION_PLAN, _plan(summary))
    loaded = await load_verified(service, scope, stored.ref, stored.sha256, ImplementationPlan)
    assert loaded.changes[0].path == "src/app.py"
    assert REAL_LOOKING_KEY not in loaded.summary and "[REDACTED:" in loaded.summary
    assert not find_secrets(loaded.summary)  # the benign identifier is redacted too: deterministic
    assert REAL_LOOKING_KEY.encode() not in await service.get(scope, stored.ref)


@pytest.mark.parametrize("text", [SUMMARY_FALSE_POSITIVE, f"call with {REAL_LOOKING_KEY}"])
async def test_a_published_contract_with_secret_looking_text_is_stored_redacted(
    service: ArtifactService, text: str
) -> None:
    scope = ArtifactScope(uuid.uuid4(), uuid.uuid4())
    stored = await store_model(service, scope, K.CROSS_REPO_CONTRACT, _contract(text))
    loaded = await load_verified(service, scope, stored.ref, stored.sha256, ContractDoc)
    assert "[REDACTED:" in loaded.contract and REAL_LOOKING_KEY not in loaded.contract


NASTY = [
    SUMMARY_FALSE_POSITIVE,
    f"uses {REAL_LOOKING_KEY} as key",
    'raises ValueError(\\"invalid token: expired_credential\\") on bad input',
    'logs "password=hunter2hunter2" at warning',
    'x password=abcdefgh"y',
    'ends with token: abcdefgh"',
    "truncated key -----BEGIN RSA PRIVATE KEY-----\nMIIEabc",
    "token=abcdefgh " * 1300,
]
FORMER_REFUSE = [
    K.REPOSITORY_SNAPSHOT,
    K.REPOSITORY_DEPENDENCIES,
    K.IMPLEMENTATION_PLAN,
    K.CHANGESET,
    K.DELIVERY_MANIFEST,
    K.CROSS_REPO_CONTRACT,
]


@pytest.mark.parametrize("kind", FORMER_REFUSE)
@pytest.mark.parametrize("text", NASTY)
async def test_json_artifacts_stay_valid_json_after_redaction_for_every_former_refuse_kind(
    tmp_path: Path, kind: ArtifactKind, text: str
) -> None:
    svc = ArtifactService(LocalFilesystemArtifactStore(tmp_path / "a"))
    scope = ArtifactScope(uuid.uuid4(), uuid.uuid4())
    document = {"summary": text, "items": [text, 1, None], "n": 2}
    meta = await svc.put(scope, kind, canonical_dumps(document))
    stored = await svc.get(scope, meta.id)
    loaded = json.loads(stored)
    assert meta.sha256 == hashlib.sha256(stored).hexdigest() and meta.redactions >= 1
    assert loaded["n"] == 2 and loaded["items"][1:] == [1, None]
    assert not find_secrets(loaded["summary"]) and not find_secrets(loaded["items"][0])
    assert len(loaded["summary"]) <= len(text)  # a redaction never grows a field


@pytest.mark.parametrize("text", NASTY)
async def test_plan_and_contract_with_nasty_text_round_trip_through_load_verified(
    service: ArtifactService, text: str
) -> None:
    scope = ArtifactScope(uuid.uuid4(), uuid.uuid4())
    stored = await store_model(service, scope, K.IMPLEMENTATION_PLAN, _plan(text))
    plan = await load_verified(service, scope, stored.ref, stored.sha256, ImplementationPlan)
    assert not find_secrets(plan.summary)
    stored = await store_model(service, scope, K.CROSS_REPO_CONTRACT, _contract(text))
    doc = await load_verified(service, scope, stored.ref, stored.sha256, ContractDoc)
    assert not find_secrets(doc.contract) and len(doc.contract) <= len(text)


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
        await service.put(SCOPE, K.IMPLEMENTATION_PLAN, b'{"a":"x"}')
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
