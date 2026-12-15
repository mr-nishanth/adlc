# ruff: noqa: S607, S108 - drives the docker CLI against a local image
"""The image's acca-maven-prefetch script (task W2b), run with a fake `mvn` that records what it was
given: no network and no real Maven. Skipped when Docker or the Java image is missing."""

import os
import shutil
import stat
import subprocess
from pathlib import Path

import pytest

pytestmark = pytest.mark.docker
JAVA_IMAGE = os.environ.get("WORKSPACE_JAVA_IMAGE", "ai-code-change-agent/execution-java:0.1.0")
SCRIPT = "/opt/acca/acca-maven-prefetch"
FAKE_MVN = """#!/bin/sh
{
    echo "ARGS $*"
    echo "BASEDIR $MAVEN_BASEDIR"
    echo "HOME $HOME"
    echo "OPTS $MAVEN_OPTS"
} >> /out/calls
[ "$(grep -c '^ARGS' /out/calls)" = "${FAIL_ON:-0}" ] && exit ${FAIL_CODE:-1}
exit 0
"""


def _ok(*argv: str) -> bool:
    return subprocess.run(argv, capture_output=True, check=False, timeout=60).returncode == 0  # noqa: S603


@pytest.fixture(scope="module", autouse=True)
def _requirements() -> None:
    if shutil.which("docker") is None or not _ok("docker", "info"):
        pytest.skip("docker daemon not reachable")
    if not _ok("docker", "image", "inspect", JAVA_IMAGE):
        pytest.skip(f"image '{JAVA_IMAGE}' is not built")


def run_script(
    tmp_path: Path, *, env: tuple[str, ...] = (), extra_mount: tuple[str, ...] = ()
) -> subprocess.CompletedProcess[str]:
    (tmp_path / "out").mkdir(exist_ok=True)
    fake = tmp_path / "fakebin"
    fake.mkdir(exist_ok=True)
    (fake / "mvn").write_text(FAKE_MVN)
    (fake / "mvn").chmod((fake / "mvn").stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
    for path in (tmp_path / "out", fake, tmp_path / "project"):
        path.chmod(0o777)
    argv = [
        "docker", "run", "--rm", "--pull", "never", "--network", "none", "--read-only",
        "--cap-drop", "ALL", "--security-opt", "no-new-privileges",
        "--user", f"{os.getuid()}:{os.getgid()}", "--tmpfs", "/tmp:rw,nosuid,nodev,size=64m",
        "--mount", f"type=bind,src={tmp_path / 'project'},dst=/project",
        "--mount", f"type=bind,src={fake},dst=/fakebin,readonly",
        "--mount", f"type=bind,src={tmp_path / 'out'},dst=/out",
        *extra_mount,
        "--env", "PATH=/fakebin:/opt/java/openjdk/bin:/usr/bin:/bin",
        "--env", "MAVEN_OPTS=-Xmx512m", "--env", "MAVEN_BASEDIR=/hostile",
        *(f"--env={item}" for item in env),
        JAVA_IMAGE, SCRIPT, "/project", "/repo", "/project/.adlc-settings.xml",
    ]  # fmt: skip
    return subprocess.run(argv, capture_output=True, text=True, check=False, timeout=120)  # noqa: S603


def project(tmp_path: Path) -> Path:
    root = tmp_path / "project"
    (root / "module-a").mkdir(parents=True)
    (root / "module-a" / "no-pom").mkdir()
    for pom in ("pom.xml", "module-a/pom.xml"):
        (root / pom).write_text("<project/>")
    return root


def calls(tmp_path: Path) -> list[str]:
    return (tmp_path / "out" / "calls").read_text().splitlines()


def test_two_direct_goal_invocations_and_a_probe_class_in_every_module(tmp_path: Path) -> None:
    root = project(tmp_path)
    run = run_script(tmp_path)
    assert run.returncode == 0, run.stdout + run.stderr
    args = [line for line in calls(tmp_path) if line.startswith("ARGS")]
    common = (
        "-B -ntp -C -s /project/.adlc-settings.xml -Dmaven.repo.local=/repo -f /project/pom.xml"
    )
    assert args == [
        f"ARGS {common} dependency:go-offline",
        f"ARGS {common} -DfailIfNoTests=false -Dsurefire.failIfNoSpecifiedTests=false"
        " resources:resources compiler:compile resources:testResources compiler:testCompile"
        " jar:jar surefire:test",
    ]
    assert "BASEDIR /opt/maven-basedir" in calls(tmp_path)  # a hostile value is overridden
    assert "HOME /tmp" in calls(tmp_path)
    for module in (".", "module-a"):
        probe = root / module / "target" / "test-classes" / "AccaProbeTest.class"
        assert probe.read_bytes()[:4] == b"\xca\xfe\xba\xbe"
    assert not (root / "module-a" / "no-pom" / "target").exists()  # only dirs with a pom.xml
    # class file major version 52 (Java 8): any module's JVM can load it
    assert probe.read_bytes()[6:8] == b"\x00\x34"


def test_the_exit_code_is_the_first_failing_mvn_exit_code(tmp_path: Path) -> None:
    project(tmp_path)
    first = run_script(tmp_path, env=("FAIL_ON=1", "FAIL_CODE=7"))
    assert first.returncode == 7
    assert len([c for c in calls(tmp_path) if c.startswith("ARGS")]) == 1  # the second never ran
    shutil.rmtree(tmp_path / "out")
    second = run_script(tmp_path, env=("FAIL_ON=2", "FAIL_CODE=9"))
    assert second.returncode == 9


def test_a_corporate_ca_is_added_to_a_copy_of_the_jdk_trust_store(tmp_path: Path) -> None:
    project(tmp_path)
    if shutil.which("openssl") is None:
        pytest.skip("openssl is not available to make a CA")
    ca = tmp_path / "ca"
    ca.mkdir()
    made = subprocess.run(  # noqa: S603
        ["openssl", "req", "-x509", "-newkey", "rsa:2048", "-nodes", "-days", "1",
         "-subj", "/CN=adlc-test-ca", "-keyout", str(ca / "k.pem"), "-out", str(ca / "bundle.pem")],
        capture_output=True, check=False,
    )  # fmt: skip
    if made.returncode != 0:
        pytest.skip("openssl could not make a CA")
    (ca / "bundle.pem").chmod(0o644)
    run = run_script(
        tmp_path,
        env=("ACCA_CA_FILE=/adlc-ca/bundle.pem",),
        extra_mount=("--mount", f"type=bind,src={ca},dst=/adlc-ca,readonly"),
    )
    assert run.returncode == 0, run.stdout + run.stderr
    opts = [line for line in calls(tmp_path) if line.startswith("OPTS")]
    assert len(opts) == 2
    for line in opts:  # both invocations
        assert line.startswith("OPTS -Xmx512m ")
        assert "-Djavax.net.ssl.trustStore=/tmp/acca-trust.jks" in line
        assert "-Djavax.net.ssl.trustStorePassword=changeit" in line


def test_without_a_ca_file_the_trust_store_is_untouched(tmp_path: Path) -> None:
    project(tmp_path)
    run = run_script(tmp_path, env=("ACCA_CA_FILE=/nonexistent.pem",))
    assert run.returncode == 0
    assert all("trustStore" not in line for line in calls(tmp_path))


def test_the_script_and_probe_are_root_owned_and_not_writable() -> None:
    out = subprocess.run(  # noqa: S603
        ["docker", "run", "--rm", "--pull", "never", "--network", "none", JAVA_IMAGE,
         "stat", "-c", "%U %a %n", SCRIPT, "/opt/acca/AccaProbeTest.class", "/opt/acca"],
        capture_output=True, text=True, check=False, timeout=60,
    )  # fmt: skip
    assert out.stdout.splitlines() == [
        f"root 555 {SCRIPT}",
        "root 644 /opt/acca/AccaProbeTest.class",
        "root 555 /opt/acca",
    ]
