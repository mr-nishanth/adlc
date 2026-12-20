"""The AWS stack (infra/terraform/aws): the worker's IAM policy, the environment variable names it
sets and the script that turns the worker secret into an env file. No Terraform or AWS needed."""

import json
import os
import re
import stat
import subprocess
from pathlib import Path
from string import Template
from typing import Any

import pytest

from adlc.core.config import Settings

REPO = Path(__file__).resolve().parents[2]
STACK = REPO / "infra" / "terraform" / "aws"
PREPARE = STACK / "worker" / "adlc-prepare.sh"
ARNS = {
    name: f"arn:aws:test:::{name}"
    for name in (
        "app_table_arn",
        "checkpoint_table_arn",
        "mappings_table_arn",
        "queue_arn",
        "bucket_arn",
        "secret_arn",
        "log_group_arn",
    )
}
MODELS = ["arn:aws:bedrock:us-east-1::foundation-model/example"]
# Read by the deployment itself, not by core/config.py.
NOT_SETTINGS = {
    "AWS_ENDPOINT_URL",  # the AWS CLI on the instance (local Floci test only)
    "AWS_LAMBDA_EXEC_WRAPPER",
    "JIRA_WEBHOOK_SECRET_ARN",
    "WORKER_SECRET_ID",
    "WORKER_SECRET_REGION",
}


def statements() -> list[dict[str, Any]]:
    template = Template((STACK / "worker-policy.json.tftpl").read_text())
    rendered = template.substitute(ARNS, bedrock_model_arns=json.dumps(MODELS))
    result: list[dict[str, Any]] = json.loads(rendered)["Statement"]
    return result


def allowed(resource_suffix: str) -> set[str]:
    """Every action allowed on resources ending in `resource_suffix`."""
    actions: set[str] = set()
    for statement in statements():
        resources = statement["Resource"]
        resources = [resources] if isinstance(resources, str) else resources
        if statement["Effect"] == "Allow" and any(r.endswith(resource_suffix) for r in resources):
            action = statement["Action"]
            actions |= {action} if isinstance(action, str) else set(action)
    return actions


def test_artifacts_are_write_once() -> None:
    assert allowed("/artifacts/*") == {"s3:PutObject", "s3:GetObject"}


def test_the_bucket_itself_grants_no_delete_and_no_lifecycle_write() -> None:
    assert allowed(ARNS["bucket_arn"]) == {"s3:ListBucket", "s3:GetLifecycleConfiguration"}


def test_delete_item_is_limited_to_the_guard_and_child_link_partitions() -> None:
    (statement,) = [s for s in statements() if s["Sid"] == "DeleteOnlyGuardPartitions"]
    assert statement["Effect"] == "Allow" and statement["Action"] == "dynamodb:DeleteItem"
    assert statement["Resource"] == ARNS["app_table_arn"]
    keys = statement["Condition"]["ForAllValues:StringLike"]["dynamodb:LeadingKeys"]
    assert keys == ["REQ#*", "CHILDATT#*"]
    assert not [s for s in statements() if s["Effect"] == "Deny"]


def test_only_the_configured_models_may_be_invoked() -> None:
    bedrock = [s for s in statements() if "bedrock" in json.dumps(s["Action"])]
    assert [(s["Action"], s["Resource"]) for s in bedrock] == [("bedrock:InvokeModel", MODELS)]


def test_no_wildcard_action_resource_or_scan() -> None:
    for statement in statements():
        text = json.dumps(statement["Action"])
        assert "*" not in text and "dynamodb:Scan" not in text, statement["Sid"]
        assert statement["Resource"] != "*", statement["Sid"]


def setting_names() -> set[str]:
    names = set()
    for name, field in Settings.model_fields.items():
        alias = field.validation_alias
        names.add(alias if isinstance(alias, str) else name.upper())
    return names


@pytest.mark.parametrize(
    "path",
    [
        STACK / "worker.tf",
        STACK / "floci" / "floci.tfvars",
        STACK.parent / "webhook-ingress/main.tf",
    ],
    ids=lambda p: p.name,
)
def test_every_environment_variable_the_stack_sets_is_a_setting(path: Path) -> None:
    """A renamed setting fails here instead of being silently ignored on the instance."""
    names = set(re.findall(r"^\s+([A-Z][A-Z0-9_]+)\s+=", path.read_text(), re.M))
    assert names
    assert names - NOT_SETTINGS <= setting_names()


def run_prepare(tmp_path: Path, secret: str, **extra: str) -> subprocess.CompletedProcess[str]:
    """adlc-prepare.sh with stand-ins for the AWS CLI and docker. The docker stand-in records its
    arguments in tmp_path/docker.log and has no image yet, so every load is a pull."""
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    (tmp_path / "secret").write_text(secret)
    docker = f'echo "$*" >>"{tmp_path}/docker.log"; [ "$1" != image ]'
    for name, body in (("aws", f'cat "{tmp_path}/secret"'), ("docker", docker)):
        (bin_dir / name).write_text(f"#!/bin/sh\n{body}\n")
        (bin_dir / name).chmod(0o755)
    env = {
        "PATH": f"{bin_dir}:{os.environ['PATH']}",
        "ADLC_RUN_DIR": str(tmp_path / "run"),
        "WORKER_SECRET_ID": "adlc/worker",
        "WORKER_SECRET_REGION": "us-east-1",
        "WORKSPACE_IMAGE": "example/image",
        **extra,
    }
    return subprocess.run(  # noqa: S603 - our own script
        ["/bin/sh", str(PREPARE)], env=env, capture_output=True, text=True, check=False
    )


def test_prepare_writes_a_private_quoted_env_file(tmp_path: Path) -> None:
    secret = {"JIRA_API_TOKEN": 'a"b\\c$d`e', "ANTHROPIC_API_KEY": "plain"}
    done = run_prepare(tmp_path, json.dumps(secret))

    assert done.returncode == 0, done.stderr
    env_file = tmp_path / "run" / "secrets.env"
    assert stat.S_IMODE(env_file.stat().st_mode) == 0o600
    assert env_file.read_text().splitlines() == [
        'JIRA_API_TOKEN="a\\"b\\\\c\\$d\\`e"',
        'ANTHROPIC_API_KEY="plain"',
    ]
    assert done.stdout == ""


@pytest.mark.parametrize(
    "secret",
    ['{"LD_PRELOAD": "hunter2"}', '{"JIRA_API_TOKEN": "hunter2\\nPATH=x"}', "hunter2"],
    ids=["unknown key", "newline", "not json"],
)
def test_prepare_refuses_a_bad_secret_without_printing_it(tmp_path: Path, secret: str) -> None:
    done = run_prepare(tmp_path, secret)

    assert done.returncode != 0
    assert "hunter2" not in done.stdout + done.stderr
    assert not (tmp_path / "run" / "secrets.env").exists()


# ---- the Node execution image (optional; off keeps a Python-only worker unchanged) ---------------

NODE_MANIFEST = json.loads((REPO / "release" / "node-image.json").read_text())
IMAGE_ID = re.compile(r"sha256:[0-9a-f]{64}")


def variable_block(name: str) -> str:
    match = re.search(
        rf'^variable "{name}" {{\n(.*?)^}}', (STACK / "variables.tf").read_text(), re.M | re.S
    )
    assert match, name
    return match.group(1)


def test_node_is_optional_and_off_by_default() -> None:
    block = variable_block("node_enabled")
    assert re.search(r"^\s+type\s+= bool$", block, re.M)
    assert re.search(r"^\s+default\s+= false$", block, re.M)
    # the local Floci instance is arm64 and the approved node image linux/amd64, like the browser
    assert re.search(
        r"^node_enabled\s+= false$", (STACK / "floci" / "floci.tfvars").read_text(), re.M
    )


def test_node_settings_are_the_reviewed_manifest_by_digest_and_image_id() -> None:
    worker = (STACK / "worker.tf").read_text()
    assert 'file("${path.module}/../../../release/node-image.json")' in worker
    assert re.search(
        r'WORKSPACE_NODE_IMAGE\s+= "\$\{local\.node_image\.repository\}@\$\{local\.node_image\.digest\}"',
        worker,
    )
    assert re.search(r"WORKSPACE_NODE_IMAGE_ID\s+= local\.node_image\.image_id", worker)
    # an immutable digest reference, never a mutable tag, and a full image id
    assert IMAGE_ID.fullmatch(NODE_MANIFEST["digest"])
    assert IMAGE_ID.fullmatch(NODE_MANIFEST["image_id"])
    assert ":" not in NODE_MANIFEST["repository"].rsplit("/", 1)[-1]
    # Terraform refuses a manifest that is not digest + image id before the instance changes
    assert 'regex("^sha256:[0-9a-f]{64}$", local.node_image.digest)' in worker
    assert 'regex("^sha256:[0-9a-f]{64}$", local.node_image.image_id)' in worker
    assert (
        Settings(
            _env_file=None,
            workspace_node_image=f"{NODE_MANIFEST['repository']}@{NODE_MANIFEST['digest']}",
            workspace_node_image_id=NODE_MANIFEST["image_id"],
        ).workspace_node_image_id
        == NODE_MANIFEST["image_id"]
    )


def test_node_settings_are_set_only_when_node_is_enabled() -> None:
    worker = (STACK / "worker.tf").read_text()
    node = re.search(
        r"\{\s*for key, value in \{(.*?)\} : key => value if var\.node_enabled\s*\}", worker, re.S
    )
    assert node, "the Node settings must be a map that is empty unless var.node_enabled"
    assert set(re.findall(r"^\s+([A-Z][A-Z0-9_]+)\s+=", node.group(1), re.M)) == {
        "WORKSPACE_NODE_IMAGE",
        "WORKSPACE_NODE_IMAGE_ID",
    }
    outside = worker.replace(node.group(0), "")
    assert "WORKSPACE_NODE" not in outside


def test_prepare_loads_no_node_image_when_node_is_off(tmp_path: Path) -> None:
    done = run_prepare(tmp_path, json.dumps({"JIRA_API_TOKEN": "k"}))

    assert done.returncode == 0, done.stderr
    assert (tmp_path / "docker.log").read_text().splitlines() == [
        "image inspect example/image",
        "pull --quiet example/image",
    ]


def test_prepare_pulls_the_node_image_by_digest(tmp_path: Path) -> None:
    node = f"{NODE_MANIFEST['repository']}@{NODE_MANIFEST['digest']}"
    done = run_prepare(
        tmp_path,
        json.dumps({"JIRA_API_TOKEN": "k"}),
        WORKSPACE_NODE_IMAGE=node,
        WORKSPACE_NODE_IMAGE_ID=NODE_MANIFEST["image_id"],
    )

    assert done.returncode == 0, done.stderr
    assert (tmp_path / "docker.log").read_text().splitlines()[-2:] == [
        f"image inspect {node}",
        f"pull --quiet {node}",
    ]


# ---- the Java execution image (optional; off keeps the plan valid without release/java-image.json) ----

JAVA_MANIFEST_PATH = REPO / "release" / "java-image.json"


def test_java_is_optional_and_off_by_default() -> None:
    block = variable_block("java_enabled")
    assert re.search(r"^\s+type\s+= bool$", block, re.M)
    assert re.search(r"^\s+default\s+= false$", block, re.M)
    # the local Floci instance is arm64 and the approved java image linux/amd64, like node
    assert re.search(
        r"^java_enabled\s+= false$", (STACK / "floci" / "floci.tfvars").read_text(), re.M
    )
    assert "java_enabled" in (STACK / "terraform.tfvars.example").read_text()


def test_java_settings_come_from_the_reviewed_manifest_by_digest_and_image_id() -> None:
    worker = (STACK / "worker.tf").read_text()
    assert "release/java-image.json" in worker
    assert re.search(
        r'WORKSPACE_JAVA_IMAGE\s+= "\$\{try\(local\.java_image\.repository, ""\)\}@', worker
    )
    assert re.search(r'WORKSPACE_JAVA_IMAGE_ID\s+= try\(local\.java_image\.image_id, ""\)', worker)
    # Terraform refuses a missing or malformed manifest before the instance changes
    assert "local.java_image != null" in worker
    assert 'regex("^sha256:[0-9a-f]{64}$", local.java_image.digest)' in worker
    assert 'regex("^sha256:[0-9a-f]{64}$", local.java_image.image_id)' in worker
    digest = "sha256:" + "a" * 64
    assert (
        Settings(
            _env_file=None,
            workspace_java_image=f"ghcr.io/example/acca-execution-java@{digest}",
            workspace_java_image_id=digest,
        ).workspace_java_image_id
        == digest
    )
    if JAVA_MANIFEST_PATH.exists():  # approved by a reviewed commit, later than this code
        manifest = json.loads(JAVA_MANIFEST_PATH.read_text())
        assert IMAGE_ID.fullmatch(manifest["digest"]) and IMAGE_ID.fullmatch(manifest["image_id"])
        assert ":" not in manifest["repository"].rsplit("/", 1)[-1]


def test_a_missing_java_manifest_does_not_break_the_plan_while_java_is_off() -> None:
    worker = (STACK / "worker.tf").read_text()
    # the manifest is read through try(): its absence is null, never an error at plan time
    assert re.search(
        r'java_image\s+= try\(jsondecode\(file\("\$\{path\.module\}/\.\./\.\./\.\./release/java-image\.json"\)\), null\)',
        worker,
    )
    # and the only readers of the value are the map that is empty unless java_enabled and the
    # precondition that is true unless java_enabled
    assert "!var.java_enabled ||" in worker
    assert not JAVA_MANIFEST_PATH.exists() or json.loads(JAVA_MANIFEST_PATH.read_text())


def test_java_settings_are_set_only_when_java_is_enabled() -> None:
    worker = (STACK / "worker.tf").read_text()
    java = re.search(
        r"\{\s*for key, value in \{((?:(?!for key, value).)*?)\} : key => value if var\.java_enabled\s*\}",
        worker,
        re.S,
    )
    assert java, "the Java settings must be a map that is empty unless var.java_enabled"
    assert set(re.findall(r"^\s+([A-Z][A-Z0-9_]+)\s+=", java.group(1), re.M)) == {
        "WORKSPACE_JAVA_IMAGE",
        "WORKSPACE_JAVA_IMAGE_ID",
    }
    outside = worker.replace(java.group(0), "")
    assert "WORKSPACE_JAVA" not in outside


def test_prepare_loads_no_java_image_when_java_is_off(tmp_path: Path) -> None:
    done = run_prepare(tmp_path, json.dumps({"JIRA_API_TOKEN": "k"}))

    assert done.returncode == 0, done.stderr
    assert "java" not in (tmp_path / "docker.log").read_text()


def test_prepare_pulls_the_java_image_by_digest(tmp_path: Path) -> None:
    java = "ghcr.io/example/acca-execution-java@sha256:" + "a" * 64
    done = run_prepare(
        tmp_path,
        json.dumps({"JIRA_API_TOKEN": "k"}),
        WORKSPACE_JAVA_IMAGE=java,
        WORKSPACE_JAVA_IMAGE_ID="sha256:" + "b" * 64,
    )

    assert done.returncode == 0, done.stderr
    assert (tmp_path / "docker.log").read_text().splitlines()[-2:] == [
        f"image inspect {java}",
        f"pull --quiet {java}",
    ]
