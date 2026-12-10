"""Environment verification for setup and the research console."""

from __future__ import annotations

import importlib.metadata
import os
import platform
import re
import shutil
import subprocess
import sys
from dataclasses import dataclass
from enum import Enum
from pathlib import Path
from typing import Literal

_REPO_ROOT = Path(__file__).resolve().parents[2]

Severity = Literal["critical", "optional"]


class OSType(str, Enum):
    MACOS = "darwin"
    LINUX = "linux"
    WINDOWS = "windows"
    OTHER = "other"


@dataclass(frozen=True)
class CheckResult:
    name: str
    passed: bool
    detail: str
    severity: Severity
    hint: str | None = None


def repo_root() -> Path:
    return _REPO_ROOT


def detect_os() -> OSType:
    system = platform.system().lower()
    if system == "darwin":
        return OSType.MACOS
    if system == "linux":
        return OSType.LINUX
    if system == "windows":
        return OSType.WINDOWS
    return OSType.OTHER


def _docker_install_hint(os_type: OSType) -> str:
    if os_type == OSType.MACOS:
        return "Install Docker Desktop: https://docs.docker.com/desktop/install/mac-install/"
    if os_type == OSType.LINUX:
        return "Install Docker Engine: https://docs.docker.com/engine/install/"
    if os_type == OSType.WINDOWS:
        return "Install Docker Desktop: https://docs.docker.com/desktop/install/windows-install/"
    return "Install Docker: https://docs.docker.com/get-docker/"


def _nmap_install_hint(os_type: OSType) -> str:
    if os_type == OSType.MACOS:
        return "Install Nmap: brew install nmap"
    if os_type == OSType.LINUX:
        return "Install Nmap: sudo apt install nmap  (or your distro package manager)"
    if os_type == OSType.WINDOWS:
        return "Install Nmap: winget install Insecure.Nmap  or https://nmap.org/download.html"
    return "Install Nmap: https://nmap.org/download.html"


def _docker_daemon_hint(os_type: OSType) -> str:
    if os_type == OSType.MACOS or os_type == OSType.WINDOWS:
        return "Start Docker Desktop and wait until it reports running."
    if os_type == OSType.LINUX:
        return "Start the daemon: sudo systemctl start docker"
    return "Ensure the Docker daemon is running (docker info should succeed)."


def _check_python_version() -> CheckResult:
    version = sys.version_info
    detail = f"{version.major}.{version.minor}.{version.micro}"
    if (version.major, version.minor) >= (3, 10):
        return CheckResult("Python", True, detail, "critical")
    return CheckResult(
        "Python",
        False,
        detail,
        "critical",
        "Python 3.10+ required. Install from https://www.python.org/downloads/",
    )


def _check_pip() -> CheckResult:
    try:
        result = subprocess.run(
            [sys.executable, "-m", "pip", "--version"],
            capture_output=True,
            text=True,
            check=False,
            timeout=15,
        )
        if result.returncode == 0:
            detail = result.stdout.strip().splitlines()[0] if result.stdout else "available"
            return CheckResult("pip", True, detail, "critical")
    except (OSError, subprocess.TimeoutExpired):
        pass
    return CheckResult(
        "pip",
        False,
        "not found",
        "critical",
        f"Bootstrap pip: {sys.executable} -m ensurepip --upgrade",
    )


def _check_virtual_env(root: Path) -> CheckResult:
    venv_dir = (root / ".venv").resolve()
    prefix = Path(sys.prefix).resolve()
    in_venv = sys.prefix != getattr(sys, "base_prefix", sys.prefix)
    active = bool(os.environ.get("VIRTUAL_ENV"))

    if not venv_dir.exists():
        if in_venv or active:
            detail = os.environ.get("VIRTUAL_ENV", sys.prefix)
            return CheckResult("Virtual environment", True, detail, "critical")
        return CheckResult(
            "Virtual environment",
            True,
            "system Python (optional: python3 -m venv .venv && pip install -e \".[dev,plots,rl]\")",
            "critical",
        )

    in_repo_venv = prefix == venv_dir
    if in_repo_venv or (in_venv and active):
        return CheckResult("Virtual environment", True, str(venv_dir), "critical")
    if venv_dir.exists() and not in_repo_venv:
        return CheckResult(
            "Virtual environment",
            False,
            "not activated",
            "critical",
            "Activate the project venv: source .venv/bin/activate  (Windows: .venv\\Scripts\\Activate.ps1)",
        )
    return CheckResult(
        "Virtual environment",
        False,
        "missing",
        "critical",
        'Create .venv: python3 -m venv .venv && pip install -e ".[dev,plots,rl]"',
    )


def _check_editable_install() -> CheckResult:
    try:
        version = importlib.metadata.version("multirecon")
        return CheckResult("Editable install", True, f"multirecon {version}", "critical")
    except importlib.metadata.PackageNotFoundError:
        return CheckResult(
            "Editable install",
            False,
            "package not installed",
            "critical",
            'Install in editable mode: pip install -e ".[dev,plots,rl]"',
        )


def _check_repository_layout(root: Path) -> CheckResult:
    required = ["scenarios", "mrf", "setup.py", "experiments"]
    missing = [name for name in required if not (root / name).exists()]
    if not missing:
        return CheckResult("Repository", True, str(root), "critical")
    return CheckResult(
        "Repository",
        False,
        f"missing: {', '.join(missing)}",
        "critical",
        f"Run commands from the repository root (expected {root})",
    )


def _check_git(os_type: OSType) -> CheckResult:
    if shutil.which("git"):
        return CheckResult("Git", True, "available", "optional")
    return CheckResult("Git", False, "not found", "optional", "Optional for provenance; install git for your OS")


def _check_docker_cli(os_type: OSType) -> CheckResult:
    if shutil.which("docker"):
        return CheckResult("Docker", True, "CLI found", "optional")
    return CheckResult(
        "Docker",
        False,
        "not found",
        "optional",
        _docker_install_hint(os_type),
    )


def _check_docker_daemon(os_type: OSType) -> CheckResult:
    if not shutil.which("docker"):
        return CheckResult("Docker daemon", False, "docker CLI missing", "optional", _docker_install_hint(os_type))
    try:
        result = subprocess.run(
            ["docker", "info"],
            capture_output=True,
            text=True,
            check=False,
            timeout=15,
        )
        if result.returncode == 0:
            return CheckResult("Docker daemon", True, "running", "optional")
        return CheckResult(
            "Docker daemon",
            False,
            "not responding",
            "optional",
            _docker_daemon_hint(os_type),
        )
    except (OSError, subprocess.TimeoutExpired):
        return CheckResult(
            "Docker daemon",
            False,
            "check failed",
            "optional",
            _docker_daemon_hint(os_type),
        )


def _check_nmap(os_type: OSType) -> CheckResult:
    if shutil.which("nmap"):
        return CheckResult("Nmap", True, "available", "optional")
    return CheckResult(
        "Nmap",
        False,
        "not found",
        "optional",
        _nmap_install_hint(os_type),
    )


def _check_shell_tools() -> CheckResult:
  missing: list[str] = []
  if not shutil.which("git"):
      missing.append("git")
  compose = shutil.which("docker") and (
      subprocess.run(
          ["docker", "compose", "version"],
          capture_output=True,
          check=False,
          timeout=10,
      ).returncode
      == 0
      or shutil.which("docker-compose") is not None
  )
  if shutil.which("docker") and not compose:
      missing.append("docker compose")
  if not missing:
      return CheckResult("Shell tools", True, "git, docker compose", "optional")
  return CheckResult(
      "Shell tools",
      False,
      f"missing: {', '.join(missing)}",
      "optional",
      "Docker Compose v2 is bundled with Docker Desktop; on Linux install the compose plugin.",
  )


def _run_smoke_test() -> CheckResult:
    try:
        import mrf  # noqa: F401
        from mrf.benchmark.validate import validate_benchmark
        from mrf.config import load_scenario_by_id
        import mrf.strategy  # noqa: F401 — register strategies
        from mrf.strategy.registry import strategy_names

        names = strategy_names()
        if not names:
            return CheckResult(
                "Smoke test",
                False,
                "no strategies registered",
                "critical",
                "Reinstall package: pip install -e .",
            )
        scenario = load_scenario_by_id("tiny_office")
        result = validate_benchmark(scenario)
        if not result.passed:
            codes = ", ".join(result.errors[:3]) or "validation failed"
            return CheckResult(
                "Smoke test",
                False,
                codes,
                "critical",
                "Run mrf-benchmark validate tiny_office for details",
            )
        return CheckResult(
            "Smoke test",
            True,
            f"{len(names)} strategies, tiny_office valid",
            "critical",
        )
    except Exception as exc:  # noqa: BLE001
        return CheckResult(
            "Smoke test",
            False,
            str(exc),
            "critical",
            "Ensure pip install -e . completed successfully",
        )


def run_all_checks(*, root: Path | None = None) -> list[CheckResult]:
    """Run all environment checks and return structured results."""
    repo = root or repo_root()
    os_type = detect_os()
    checks = [
        _check_python_version(),
        _check_pip(),
        _check_virtual_env(repo),
        _check_editable_install(),
        _check_repository_layout(repo),
        _check_git(os_type),
        _check_docker_cli(os_type),
        _check_docker_daemon(os_type),
        _check_nmap(os_type),
        _check_shell_tools(),
        _run_smoke_test(),
    ]
    return checks


def critical_passed(checks: list[CheckResult]) -> bool:
    return all(c.passed for c in checks if c.severity == "critical")


def format_check_report(checks: list[CheckResult]) -> str:
    lines: list[str] = []
    lines.append("Environment verification")
    lines.append("=" * 56)
    for check in checks:
        mark = "OK" if check.passed else "FAIL"
        lines.append(f"[{mark}] {check.name}: {check.detail}")
        if not check.passed and check.hint:
            lines.append(f"      -> {check.hint}")
    lines.append("=" * 56)
    if critical_passed(checks):
        lines.append("Critical checks passed.")
        optional_fail = [c for c in checks if c.severity == "optional" and not c.passed]
        if optional_fail:
            lines.append(
                f"Optional checks failed ({len(optional_fail)}): "
                "offline research still works; live deploy needs Docker + Nmap."
            )
    else:
        lines.append("Critical checks failed — fix the items above before continuing.")
    return "\n".join(lines)


def parse_validation_report(path: Path) -> bool | None:
    """Read Passed: True/False from a validation markdown report."""
    if not path.is_file():
        return None
    match = re.search(r"Passed:\s*(True|False)", path.read_text(encoding="utf-8"))
    if not match:
        return None
    return match.group(1) == "True"
