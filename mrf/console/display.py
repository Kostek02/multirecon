"""Format research console output."""

from __future__ import annotations

import sys

from mrf.console.env_check import CheckResult, critical_passed, format_check_report
from mrf.console.status import FrameworkStatus


def _supports_unicode_marks() -> bool:
    encoding = getattr(sys.stdout, "encoding", None) or "utf-8"
    try:
        "\u2713".encode(encoding)
        return True
    except (LookupError, UnicodeEncodeError):
        return False


def _mark(passed: bool | None) -> str:
    if passed is None:
        return "--" if not _supports_unicode_marks() else "\u2014"
    if passed:
        return "OK" if not _supports_unicode_marks() else "\u2713"
    return "FAIL" if not _supports_unicode_marks() else "\u2717"


def _row(label: str, value: str, width: int = 22) -> str:
    return f"{label:<{width}} {value}"


def _env_row_from_check(checks: list[CheckResult], name: str) -> str:
    for check in checks:
        if check.name == name:
            return _mark(check.passed)
    return _mark(None)


def render_landing_page(status: FrameworkStatus) -> str:
    checks = status.env_checks
    lines: list[str] = []
    banner = "=" * 56
    lines.append(banner)
    lines.append("")
    lines.append(f"MultiRecon Framework v{status.version}")
    lines.append("Cyber Reconnaissance Research Platform")
    lines.append("")
    lines.append(banner)
    lines.append("")
    lines.append("Environment")
    lines.append(_row("Python", _env_row_from_check(checks, "Python")))
    lines.append(_row("Docker", _env_row_from_check(checks, "Docker daemon")))
    lines.append(_row("Nmap", _env_row_from_check(checks, "Nmap")))
    lines.append(_row("Virtual environment", _env_row_from_check(checks, "Virtual environment")))
    lines.append(_row("Repository", _env_row_from_check(checks, "Repository")))
    lines.append(_row("Scenarios", f"{len(status.scenarios)} loaded"))
    lines.append(_row("Strategies", f"{len(status.strategies)} loaded"))
    lines.append("")
    lines.append(banner)
    lines.append("")
    lines.append("Framework")
    if status.git_commit:
        branch = status.git_branch or "unknown"
        lines.append(_row("Git", f"{branch} @ {status.git_commit}"))
    lines.append(_row("Python", status.python_version))
    lines.append(_row("Docker", status.docker_version))
    lines.append(_row("Nmap", status.nmap_version))
    lines.append(_row("OS", status.platform_name))
    lines.append(_row("Experiments", str(status.experiment_count)))
    lines.append(_row("Checkpoints", str(status.checkpoint_count)))
    if status.latest_experiment:
        lines.append(_row("Latest experiment", status.latest_experiment))
    if status.latest_checkpoint:
        lines.append(_row("Latest checkpoint", status.latest_checkpoint))
    lines.append(_row("Live backend", _mark(status.live_backend_ready)))
    lines.append("")
    lines.append(banner)
    lines.append("")
    lines.append("Available Benchmarks")
    lines.append("")
    for index, scenario in enumerate(status.scenarios, start=1):
        val = ""
        if scenario.validation_passed is True:
            val = " (validated)"
        elif scenario.validation_passed is False:
            val = " (validation failed)"
        lines.append(f"[{index}] {scenario.title}{val}")
    lines.append("")
    lines.append(banner)
    lines.append("")
    lines.append("Available Strategies")
    lines.append("")
    for name in status.strategies:
        lines.append(f"  \u2022 {name}" if _supports_unicode_marks() else f"  - {name}")
    lines.append("")
    lines.append(banner)
    lines.append("")
    lines.append("Getting started")
    lines.append("")
    lines.append("  Day 0  Validate install        -> action 1, then python -m mrf.console.cli --verify-full")
    lines.append("  Day 1  Smoke campaign          -> action 4 (campaigns/smoke/tiny_office_smoke.yaml)")
    lines.append("  Docs   architecture/strategies -> action 9")
    lines.append("")
    lines.append(banner)
    lines.append("")
    lines.append("Quick Actions")
    lines.append("")
    lines.append("  1  Validate installation")
    lines.append("  2  Validate benchmarks")
    lines.append("  3  Deploy scenario")
    lines.append("  4  Run campaign (recommended)")
    lines.append("  5  Train RL")
    lines.append("  6  View experiment")
    lines.append("  7  View benchmark / scenario browser")
    lines.append("  8  View logs")
    lines.append("  9  Open architecture / strategies docs")
    lines.append(" 10  Fixture/live parity check")
    lines.append(" 11  Verify repro manifest")
    lines.append(" 12  Run campaign (advanced options)")
    lines.append(" 13  Play scenario (human)")
    lines.append(" 14  Analyse experiment (inferential stats)")
    lines.append(" 15  Export results tables")
    lines.append(" 16  Generate figures")
    lines.append(" 17  Benchmark sweep (all scenarios)")
    lines.append(" 18  Episode diagnostics")
    lines.append(" 19  Browse campaigns")
    lines.append(" 20  Browse episodes (episode story)")
    lines.append(" 21  Strategy comparison browser")
    lines.append(" 22  Open last research brief")
    lines.append(" 23  Export dissertation bundle")
    lines.append("  0  Exit")
    lines.append("")
    lines.append(banner)
    return "\n".join(lines)


def render_status_summary(status: FrameworkStatus) -> str:
    return render_landing_page(status)


def render_verify_report(checks: list[CheckResult]) -> str:
    return format_check_report(checks)
