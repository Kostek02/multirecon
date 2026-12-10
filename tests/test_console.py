"""Tests for the multirecon research console."""

from __future__ import annotations

import sys
from pathlib import Path
from unittest.mock import MagicMock

import pytest

from mrf.console.cli import main as console_main
from mrf.console.dispatch import (
    action_validate_installation,
    dispatch_choice,
    run_subprocess,
)
from mrf.console.display import render_landing_page, render_verify_report
from mrf.console.env_check import (
    CheckResult,
    _check_python_version,
    _check_repository_layout,
    _docker_install_hint,
    _nmap_install_hint,
    critical_passed,
    detect_os,
    format_check_report,
    parse_validation_report,
    run_all_checks,
)
from mrf.console.status import (
    collect_status,
    humanize_id,
    list_experiment_configs,
    strategy_display_name,
)
from mrf.logging.provenance import mrf_version

REPO_ROOT = Path(__file__).resolve().parents[1]


def test_mrf_version_from_setup():
    assert mrf_version() == "1.0.0"


def test_humanize_id():
    assert humanize_id("tiny_office") == "Tiny Office"
    assert strategy_display_name("q_learning") == "Q-Learning"


def test_parse_validation_report(tmp_path: Path):
    report = tmp_path / "tiny_office_validation.md"
    report.write_text("Passed: True\n", encoding="utf-8")
    assert parse_validation_report(report) is True
    report.write_text("Passed: False\n", encoding="utf-8")
    assert parse_validation_report(report) is False
    assert parse_validation_report(tmp_path / "missing.md") is None


def test_critical_passed_logic():
    checks = [
        CheckResult("Python", True, "3.11", "critical"),
        CheckResult("Docker", False, "missing", "optional", "install docker"),
    ]
    assert critical_passed(checks)
    checks_fail = [
        CheckResult("Python", False, "3.9", "critical", "upgrade"),
        CheckResult("Docker", False, "missing", "optional"),
    ]
    assert not critical_passed(checks_fail)


def test_format_check_report_includes_hints():
    checks = [
        CheckResult("Nmap", False, "not found", "optional", "brew install nmap"),
    ]
    text = format_check_report(checks)
    assert "brew install nmap" in text
    assert render_verify_report(checks) == text


@pytest.mark.parametrize(
    ("major", "minor", "micro", "expected"),
    [
        (3, 10, 0, True),
        (3, 9, 99, False),
    ],
)
def test_python_version_check(monkeypatch, major, minor, micro, expected):
    class VersionInfo:
        pass

    info = VersionInfo()
    info.major = major
    info.minor = minor
    info.micro = micro
    monkeypatch.setattr(sys, "version_info", info)
    result = _check_python_version()
    assert result.passed is expected
    assert result.severity == "critical"


def test_repository_layout_check(tmp_path: Path):
    ok = _check_repository_layout(REPO_ROOT)
    assert ok.passed
    assert ok.severity == "critical"

    empty = tmp_path / "empty"
    empty.mkdir()
    bad = _check_repository_layout(empty)
    assert not bad.passed
    assert "missing" in bad.detail


def test_install_hints_cover_platforms():
    from mrf.console.env_check import OSType

    for os_type in (OSType.MACOS, OSType.LINUX, OSType.WINDOWS):
        assert "docker" in _docker_install_hint(os_type).lower()
        assert "nmap" in _nmap_install_hint(os_type).lower() or "brew" in _nmap_install_hint(os_type).lower()


def test_run_all_checks_in_repo():
    checks = run_all_checks(root=REPO_ROOT)
    names = {c.name for c in checks}
    assert "Python" in names
    assert "Smoke test" in names
    assert "Repository" in names


def test_collect_status_from_repo():
    status = collect_status(root=REPO_ROOT)
    assert status.version == "1.0.0"
    assert len(status.scenarios) >= 6
    assert len(status.strategies) >= 5
    assert "MultiRecon Framework" in render_landing_page(status)


def test_list_experiment_configs_excludes_protocol():
    configs = list_experiment_configs(REPO_ROOT)
    names = {p.name for p in configs}
    assert "confirmatory_v1_0_1.yaml" not in names
    assert "scenario_sha_registry.yaml" not in names
    assert any(p.name.endswith(".yaml") for p in configs)


def test_describe_experiment_config_label():
    from mrf.console.status import describe_experiment_config_label

    path = (
        REPO_ROOT
        / "experiments"
        / "dissertation"
        / "EXP01_Reconnaissance_Foundations"
        / "campaign.yaml"
    )
    label = describe_experiment_config_label(path)
    assert "confirmatory" in label
    assert "validation" in label or "tier=" in label


def test_console_list_commands(capsys):
    code = console_main(["--list-commands"])
    out = capsys.readouterr().out
    assert code == 0
    assert "researcher_guide.md" in out


def test_console_verify_exit_code(capsys):
    code = console_main(["--verify"])
    out = capsys.readouterr().out
    assert "Environment verification" in out
    assert code in (0, 1)


def test_console_status_smoke(capsys):
    code = console_main(["--status"])
    out = capsys.readouterr().out
    assert code == 0
    assert "Quick Actions" in out
    assert "Available Benchmarks" in out


def test_dispatch_unknown_choice(capsys):
    status = collect_status(root=REPO_ROOT)
    result = dispatch_choice("invalid", status)
    assert result is None
    assert "Unknown" in capsys.readouterr().out


def test_dispatch_exit_action():
    status = collect_status(root=REPO_ROOT)
    assert dispatch_choice("0", status) == 0


def test_action_validate_installation(capsys):
    assert action_validate_installation() == 0
    assert "Environment verification" in capsys.readouterr().out


def test_run_subprocess_mock(monkeypatch):
    calls: list[list[str]] = []

    def fake_run(cmd, cwd=None, check=False):  # noqa: ARG001
        calls.append(cmd)
        return MagicMock(returncode=0)

    monkeypatch.setattr("mrf.console.dispatch.subprocess.run", fake_run)
    code = run_subprocess(["echo", "hello"])
    assert code == 0
    assert calls


def test_detect_os():
    assert detect_os().value in {"darwin", "linux", "windows", "other"}


def test_docker_detection_without_binary(monkeypatch):
    monkeypatch.setattr("mrf.console.env_check.shutil.which", lambda name: None if name == "docker" else "/usr/bin/git")
    checks = run_all_checks(root=REPO_ROOT)
    docker = next(c for c in checks if c.name == "Docker")
    assert not docker.passed
    assert docker.hint


def test_menu_dispatch_validate_install(monkeypatch, capsys):
    status = collect_status(root=REPO_ROOT)
    monkeypatch.setattr("builtins.input", lambda _prompt="": "1")
    result = dispatch_choice("1", status)
    assert result == 0
    assert "Environment verification" in capsys.readouterr().out
