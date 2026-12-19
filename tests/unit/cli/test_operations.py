"""Operator CLI wiring on DynamoDB, SQS and S3 (unit level; Floci scenarios live in
`tests/integration/floci/test_cli_dynamo.py`)."""

import argparse
import asyncio
import contextlib
import io
import json
import logging
import sys
import uuid
from collections.abc import AsyncIterator, Sequence
from pathlib import Path
from types import SimpleNamespace
from typing import Any

import pytest
import structlog

from adlc.application.costs.pricing import PriceTable
from adlc.application.costs.report import CostRow
from adlc.application.costs.service import CostReporter
from adlc.application.multirepo.coordinator import MultiRepoBlockedError
from adlc.cli import main as cli_main
from adlc.cli import operations
from adlc.cli import operations as cli_operations
from adlc.cli.stores import CliStores
from adlc.core.config import Settings
from adlc.core.logging import REDACTED, get_logger
from adlc.domain.webhooks.models import PersistenceError
from adlc.execution.s3_artifacts import S3ArtifactStore
from adlc.persistence.dynamodb.job_queue import DynamoSqsJobQueue
from adlc.persistence.dynamodb.usage_store import DynamoUsageStore

CLI_SRC = Path(operations.__file__).parent


def local(**env: object) -> Settings:
    return Settings.model_validate(
        {"app_env": "test", "APP_AWS_ENDPOINT_URL": "http://127.0.0.1:4566", **env}
    )


def run(*argv: str) -> tuple[int, str, str]:
    out, err = io.StringIO(), io.StringIO()
    code = cli_main.main(list(argv), out=out, err_out=err)
    return code, out.getvalue(), err.getvalue()


class FakeChanges:
    def __init__(self, error: Exception | None = None) -> None:
        self.error = error
        self.revoked: list[tuple[uuid.UUID, uuid.UUID]] = []

    async def revoke(self, attempt_id: uuid.UUID, approval_id: uuid.UUID) -> None:
        if self.error is not None:
            raise self.error
        self.revoked.append((attempt_id, approval_id))


class FakeStores:
    def __init__(self, changes: FakeChanges, coordinator: Any = None) -> None:
        self.settings = local(job_max_attempts=4)
        self.changes = changes
        self._coordinator = coordinator

    def coordinator(self) -> Any:
        return self._coordinator


def use(monkeypatch: pytest.MonkeyPatch, stores: FakeStores) -> None:
    monkeypatch.setattr(operations, "CliStores", lambda _settings: stores)


def test_there_are_no_approve_or_reject_commands(capsys: pytest.CaptureFixture[str]) -> None:
    """The workflow is fully autonomous (ADR-025): no person decides a gate."""
    for command in ("approve", "reject"):
        code, out, _ = run("changes", command, str(uuid.uuid4()), "--gate", "PLAN")
        assert code == 2 and out == "" and "invalid choice" in capsys.readouterr().err


def test_revoke_is_the_operator_kill_switch_for_one_approval(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    stores = FakeStores(FakeChanges())
    use(monkeypatch, stores)
    aid, approval = uuid.uuid4(), uuid.uuid4()
    code, out, err = run("changes", "revoke", str(aid), str(approval))
    assert (code, err) == (0, "")
    assert out == f"revoked {approval} on attempt {aid}\n"
    assert stores.changes.revoked == [(aid, approval)]


def test_a_refused_revocation_changes_nothing(monkeypatch: pytest.MonkeyPatch) -> None:
    from adlc.domain.changes.errors import ChangeValidationError

    stores = FakeStores(FakeChanges(ChangeValidationError("approval_not_authentic")))
    use(monkeypatch, stores)
    code, _, err = run("changes", "revoke", str(uuid.uuid4()), str(uuid.uuid4()))
    assert code == 1 and "approval_not_authentic" in err and stores.changes.revoked == []


def test_storage_failures_print_only_the_error_code(monkeypatch: pytest.MonkeyPatch) -> None:
    use(monkeypatch, FakeStores(FakeChanges(PersistenceError("ResourceNotFoundException"))))
    code, out, err = run("changes", "revoke", str(uuid.uuid4()), str(uuid.uuid4()))
    assert (code, out, err) == (1, "", "error: storage: ResourceNotFoundException\n")


def test_retry_child_goes_through_the_coordinator(monkeypatch: pytest.MonkeyPatch) -> None:
    child_id = uuid.uuid4()

    class Coordinator:
        async def retry(self, cid: uuid.UUID) -> Any:
            if cid != child_id:
                raise MultiRepoBlockedError("child_not_found", str(cid))
            return SimpleNamespace(
                id=cid, repository_key="shop-api", status=SimpleNamespace(value="WAITING")
            )

    use(monkeypatch, FakeStores(FakeChanges(), Coordinator()))
    assert run("changes", "retry-child", str(child_id)) == (
        0,
        f"child {child_id} (shop-api) is WAITING\n",
        "",
    )
    code, _, err = run("changes", "retry-child", str(uuid.uuid4()))
    assert code == 1 and err == "error: child_not_found\n"


def test_storage_failures_exit_1_with_the_code_only(monkeypatch: pytest.MonkeyPatch) -> None:
    def broken(args: Any, out: Any) -> int:
        raise PersistenceError("ThrottlingException")

    monkeypatch.setattr(cli_operations, "run", broken)
    out, err = io.StringIO(), io.StringIO()
    code = cli_main.main(["worker"], out=out, err_out=err)
    assert (code, err.getvalue()) == (1, "error: storage: ThrottlingException\n")


def test_there_is_no_repositories_command() -> None:
    err = io.StringIO()
    assert cli_main.main(["repositories", "list"], out=io.StringIO(), err_out=err) == 2


def test_stores_are_dynamodb_sqs_and_s3_adapters_from_settings() -> None:
    settings = local(
        DYNAMODB_TABLE_NAME="s2116-cli-unit",
        SQS_JOB_QUEUE_NAME="s2116-cli-jobs",
        S3_BUCKET_NAME="s2116-cli-bucket",
    )
    stores = CliStores(settings)  # builds clients only: no AWS call
    assert stores.table.name == "s2116-cli-unit"
    assert stores.aws.endpoint_url == "http://127.0.0.1:4566"
    assert isinstance(stores.usage, DynamoUsageStore)
    queue = stores.job_queue()
    assert isinstance(queue, DynamoSqsJobQueue)
    assert queue._queue_url == stores.aws.queue_url  # resolved by name on first send
    artifact_store = stores.artifacts()._store
    assert isinstance(artifact_store, S3ArtifactStore)
    assert artifact_store._bucket == "s2116-cli-bucket"
    coordinator = stores.coordinator()
    assert isinstance(coordinator._queue, DynamoSqsJobQueue)
    assert coordinator._store.__class__.__name__ == "DynamoMultiRepoStore"


def test_the_cli_has_no_sql_database_code() -> None:
    for path in CLI_SRC.glob("*.py"):
        text = path.read_text()
        for word in ("Postgres", "SqlAlchemy", "sqlalchemy", "create_engine", "DATABASE_URL"):
            assert word not in text, (path.name, word)


def test_the_worker_writes_its_output_line_by_line(monkeypatch: pytest.MonkeyPatch) -> None:
    """A worker redirected to a log file must not hold lines in a block buffer until exit
    (observed: empty log files unless PYTHONUNBUFFERED=1)."""
    out = io.TextIOWrapper(io.BytesIO(), encoding="utf-8")
    err = io.TextIOWrapper(io.BytesIO(), encoding="utf-8")
    assert not out.line_buffering
    monkeypatch.setattr(sys, "stdout", out)
    monkeypatch.setattr(sys, "stderr", err)
    ran: list[bool] = []

    async def worker(once: bool) -> None:
        ran.append(once)

    monkeypatch.setattr(operations, "_worker", worker)
    assert operations.run(argparse.Namespace(area="worker", once=True), out) == 0
    assert ran == [True] and out.line_buffering and err.line_buffering


def test_the_worker_configures_redacting_logs_before_it_runs(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    structlog.reset_defaults()  # what a fresh process has: no redaction processor
    settings = local().model_copy(update={"log_level": "INFO", "log_json": True})
    monkeypatch.setattr(operations, "get_settings", lambda: settings)

    class Worker:
        async def run_once(self) -> None:
            get_logger("worker").info("job_started", api_token="abc123secret", job="j1")

    class Costs:
        async def print_session_summary(self) -> None:
            return None

    @contextlib.asynccontextmanager
    async def worker_app(_settings: Settings) -> AsyncIterator[Any]:
        yield SimpleNamespace(worker=Worker(), costs=Costs())

    monkeypatch.setattr(operations, "worker_app", worker_app)
    asyncio.run(operations._worker(once=True))
    out = capsys.readouterr().out
    line = json.loads(next(ln for ln in out.splitlines() if "job_started" in ln))
    assert line["api_token"] == REDACTED and line["job"] == "j1"
    assert "abc123secret" not in out


@pytest.mark.parametrize("first", ["SIGINT", "SIGTERM"])
def test_sigint_and_sigterm_stop_the_worker_and_a_second_signal_forces_it(
    monkeypatch: pytest.MonkeyPatch, first: str
) -> None:
    """Both signals stop claiming (stop); a second one sets force, which cancels a running job at
    once instead of after the shutdown grace. The worker returns: nothing waits for minutes."""
    import os
    import signal

    seen: dict[str, bool] = {}
    monkeypatch.setattr(operations, "get_settings", lambda: local())
    armed: list[float] = []

    class Timer:  # the real one would end the test process after the deadline
        def __init__(self, seconds: float, *_: Any) -> None:
            armed.append(seconds)
            self.daemon = False

        def start(self) -> None:
            pass

    monkeypatch.setattr("adlc.cli.operations.threading.Timer", Timer)

    class Worker:
        async def run(self, stop: asyncio.Event, force: asyncio.Event) -> None:
            os.kill(os.getpid(), getattr(signal, first))
            await asyncio.wait_for(stop.wait(), 5)
            seen["stopped"] = True
            os.kill(os.getpid(), signal.SIGTERM if first == "SIGINT" else signal.SIGINT)
            await asyncio.wait_for(force.wait(), 5)
            seen["forced"] = True

    class Costs:
        async def print_session_summary(self) -> None:
            seen["summary"] = True

    @contextlib.asynccontextmanager
    async def worker_app(_settings: Settings) -> AsyncIterator[Any]:
        yield SimpleNamespace(worker=Worker(), costs=Costs())

    monkeypatch.setattr(operations, "worker_app", worker_app)
    asyncio.run(operations._worker(once=False))
    assert seen == {"stopped": True, "forced": True, "summary": True}
    assert armed == [operations.SHUTDOWN_DEADLINE_SECONDS]  # armed by the first signal only


class _ExecutorCostQuery:
    """Cost reads go through the loop's default executor, as the Dynamo usage store does."""

    def __init__(self) -> None:
        self.calls = 0

    async def rows(
        self,
        *,
        attempt_ids: Sequence[uuid.UUID] | None = None,
        issue_keys: Sequence[str] | None = None,
        session_id: uuid.UUID | None = None,
    ) -> list[CostRow]:
        del attempt_ids, issue_keys, session_id
        self.calls += 1
        await asyncio.get_running_loop().run_in_executor(None, lambda: None)
        return []


def test_the_session_cost_summary_runs_before_the_worker_executor_shuts_down(
    monkeypatch: pytest.MonkeyPatch, caplog: pytest.LogCaptureFixture
) -> None:
    """Shutdown used to close the default executor, then query session cost on it.
    That raised RuntimeError and was logged as session_cost_summary_failed."""
    monkeypatch.setattr(operations, "get_settings", lambda: local())
    query = _ExecutorCostQuery()
    written: list[str] = []

    async def status(_attempt: uuid.UUID) -> tuple[str, bool]:
        return "COMPLETED", True

    costs = CostReporter(
        query,
        PriceTable(),
        provider="anthropic",
        primary_model="claude-haiku",
        session_id=uuid.uuid4(),
        status_of=status,
        write=written.append,
    )

    class Worker:
        async def run(self, stop: asyncio.Event, _force: asyncio.Event) -> None:
            stop.set()

    @contextlib.asynccontextmanager
    async def worker_app(_settings: Settings) -> AsyncIterator[Any]:
        yield SimpleNamespace(worker=Worker(), costs=costs)

    monkeypatch.setattr(operations, "worker_app", worker_app)
    with caplog.at_level(logging.WARNING, logger="adlc.application.costs.service"):
        asyncio.run(operations._worker(once=False))
    assert query.calls == 1
    assert written and "EXECUTION SESSION COST SUMMARY" in written[0]
    assert "session_cost_summary_failed" not in caplog.text


def test_a_third_signal_or_the_deadline_exits_the_process_at_once(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """A worker stuck in a blocking call (asyncio.run would wait up to 300 s for its executor
    threads) still ends: the first signal arms a hard deadline, the third exits immediately."""
    import signal

    exits: list[int] = []
    timers: list[Any] = []

    class Timer:
        def __init__(self, seconds: float, fn: Any, args: tuple[Any, ...]) -> None:
            self.seconds, self.fn, self.args, self.daemon = seconds, fn, args, False
            timers.append(self)

        def start(self) -> None:
            pass

    monkeypatch.setattr("adlc.cli.operations.threading.Timer", Timer)
    monkeypatch.setattr("adlc.cli.operations.os._exit", exits.append)
    stop, force = asyncio.Event(), asyncio.Event()
    signals = operations._Signals(stop, force)
    signals.received(signal.SIGTERM)
    assert stop.is_set() and not force.is_set() and exits == []
    (timer,) = timers
    assert timer.daemon and timer.seconds == operations.SHUTDOWN_DEADLINE_SECONDS
    signals.received(signal.SIGINT)
    assert force.is_set() and exits == []
    signals.received(signal.SIGINT)
    assert exits == [130]
    timer.fn(*timer.args)  # the deadline fires the same way
    assert exits == [130, 130]


def test_reports_requeue_goes_through_the_store_and_says_when_it_refuses(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    asked: list[str] = []

    class Reports:
        async def requeue(self, report_id: str) -> bool:
            asked.append(report_id)
            return report_id == "attempt-ok"

    monkeypatch.setattr(operations, "CliStores", lambda _s: SimpleNamespace(reports=Reports))
    code, out, _ = run("reports", "requeue", "attempt-ok")
    assert (
        code == 0
        and out == "report attempt-ok requeued; the worker posts it on its next maintenance sweep\n"
    )
    code, out, _ = run("reports", "requeue", "attempt-posted")
    assert code == 0 and out.startswith("report attempt-posted not requeued")
    assert asked == ["attempt-ok", "attempt-posted"]


def test_jobs_dlq_peeks_without_receiving_for_real_and_names_every_kind_of_message(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    known, unknown = uuid.uuid4(), uuid.uuid4()
    calls: list[dict[str, Any]] = []

    class Sqs:
        def get_queue_attributes(self, **kw: Any) -> dict[str, Any]:
            return {"Attributes": {"ApproximateNumberOfMessages": "3"}}

        def receive_message(self, **kw: Any) -> dict[str, Any]:
            calls.append(kw)
            bodies = [json.dumps({"job_id": str(known)}), json.dumps({"job_id": str(unknown)}), "x"]
            return {"Messages": [{"Body": b} for b in bodies]}

    class Table:
        async def get(self, key: Any) -> Any:
            if str(known) not in key.pk:
                return None
            return {
                "kind": "k.test", "status": "DEAD", "attempts": 3, "max_attempts": 3,
                "last_error": "boom",
            }  # fmt: skip

    stores = SimpleNamespace(
        dlq_url=lambda: "http://dlq", aws=SimpleNamespace(sqs=Sqs()), table=Table()
    )
    monkeypatch.setattr(operations, "CliStores", lambda _s: stores)
    code, out, _ = run("jobs", "dlq", "--max", "3")
    assert code == 0
    assert "dlq messages: 3" in out
    assert f"job {known}: kind=k.test status=DEAD attempts=3/3 last_error=boom" in out
    assert f"job {unknown}: unknown (no job item)" in out
    assert "message: not a job message (poison)" in out
    assert calls[0]["VisibilityTimeout"] == 0 and calls[0]["MaxNumberOfMessages"] == 3
