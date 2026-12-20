"""The DynamoDB, SQS and S3 adapters the operator CLI uses, built from Settings via `AwsClients`.

Everything goes through the application's ports: attempts through
`CodeChangeService`, costs through `CostQuery`, multi-repository retries through `Coordinator`.
The CLI is a worker-side producer: a child job is written to the table with its outbox entry and
sent to SQS directly; when that send fails the worker's relay sends it. No SQL database is
involved."""

import json

from adlc.application.artifacts.service import ArtifactService
from adlc.application.changes.service import CodeChangeService
from adlc.application.git_providers.ports import (
    ProviderRepositoryState,
    RepositoryAccessError,
)
from adlc.application.jira.reports import DurableJiraReporter
from adlc.application.multirepo.coordinator import Coordinator
from adlc.application.repositories.live_resolver import LiveRepositoryResolver
from adlc.composition import (
    build_coordinator,
    build_github_auth,
    build_jira_reporter,
    build_live_repository_resolver,
    build_repository_mappings,
    execution_families,
)
from adlc.core.config import Settings
from adlc.execution.s3_artifacts import S3ArtifactStore
from adlc.integrations.aws import AwsClients
from adlc.persistence.dynamodb import Table
from adlc.persistence.dynamodb.change_store import DynamoChangeUnitOfWork
from adlc.persistence.dynamodb.jira_report_store import DynamoJiraReportStore
from adlc.persistence.dynamodb.job_queue import DynamoSqsJobQueue
from adlc.persistence.dynamodb.multirepo_store import DynamoMultiRepoStore
from adlc.persistence.dynamodb.repository_mapping_store import (
    DynamoRepositoryMappingStore,
)
from adlc.persistence.dynamodb.usage_store import DynamoUsageStore


class _NoToken:
    """The live check without a GitHub token (no request)."""

    async def read_repository(self, *, owner: str, name: str) -> ProviderRepositoryState:
        raise RepositoryAccessError("github_not_configured", advice="APP_GITHUB_TOKEN is not set.")


class CliStores:
    """One process's adapters over the application table, the job queue and the artifact bucket."""

    def __init__(self, settings: Settings, aws: AwsClients | None = None) -> None:
        self.settings = settings
        self.aws = aws or AwsClients(settings)
        self.table = Table(self.aws.dynamodb, settings.dynamodb_table_name)
        self.changes = CodeChangeService(
            lambda: DynamoChangeUnitOfWork(self.table), max_repairs=settings.max_repair_attempts
        )
        self.usage = DynamoUsageStore(self.table)

    def repository_mappings(self) -> DynamoRepositoryMappingStore:
        return build_repository_mappings(self.settings, self.aws)

    def live_resolver(self) -> LiveRepositoryResolver:
        """The worker's own resolver (same GET /repos/{owner}/{name} with the
        configured token); read-only. Without a token every check is github_not_configured."""
        auth = build_github_auth(self.settings)
        return (
            build_live_repository_resolver(auth, None, execution_families(self.settings))
            if auth is not None
            else LiveRepositoryResolver(_NoToken())
        )

    def job_queue(self) -> DynamoSqsJobQueue:
        return DynamoSqsJobQueue(self.table, self.aws.sqs, self.aws.queue_url)

    def reports(self) -> DynamoJiraReportStore:
        return DynamoJiraReportStore(self.table)

    def dlq_url(self) -> str:
        """The job queue's DLQ, from its redrive policy (infra/floci/init/10-sqs.sh)."""
        attrs = self.aws.sqs.get_queue_attributes(
            QueueUrl=self.aws.queue_url(), AttributeNames=["RedrivePolicy"]
        )["Attributes"]
        arn = str(json.loads(attrs["RedrivePolicy"])["deadLetterTargetArn"])
        return str(self.aws.sqs.get_queue_url(QueueName=arn.rsplit(":", 1)[-1])["QueueUrl"])

    def artifacts(self) -> ArtifactService:
        s = self.settings
        return ArtifactService(
            S3ArtifactStore(self.aws.s3, s.s3_bucket_name, max_artifact_bytes=s.artifact_max_bytes),
            max_artifact_bytes=s.artifact_max_bytes,
            max_attempt_bytes=s.artifact_max_attempt_bytes,
        )

    def coordinator(self) -> Coordinator:
        return build_coordinator(
            self.settings,
            store=DynamoMultiRepoStore(self.table),
            queue=self.job_queue(),
            usage=self.usage,
            changes=self.changes,
            artifacts=self.artifacts(),
            resolver=self.live_resolver(),
            reporter=DurableJiraReporter(build_jira_reporter(self.settings), self.reports()),
        )
