"""The worker's host install directory is /opt/adlc; /opt/acca is only inside the execution image."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HOST_FILES = (
    "infra/terraform/aws/user-data.sh.tftpl",
    "infra/terraform/aws/worker/adlc-worker.service",
    "scripts/aws_local_test.py",
    "docs/aws/DEPLOY.md",
)


def test_the_host_install_path_is_opt_adlc() -> None:
    for name in HOST_FILES:
        text = (ROOT / name).read_text()
        assert "/opt/adlc" in text and "/opt/acca" not in text, name
