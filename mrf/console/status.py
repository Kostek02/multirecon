"""Aggregate framework status for the research console landing page."""

from __future__ import annotations

import platform
import shutil
import sys
from dataclasses import dataclass, field
from pathlib import Path

import yaml

from mrf.console.env_check import parse_validation_report, repo_root, run_all_checks
from mrf.logging.provenance import (
    _git_commit,
    docker_daemon_running,
    docker_version,
    git_branch,
    mrf_version,
    nmap_version,
)

_EXCLUDED_PROTOCOL_FILES = frozenset(
    {"confirmatory_v1_0_1.yaml", "scenario_sha_registry.yaml"},
)


@dataclass
class ScenarioInfo:
    scenario_id: str
    title: str
    validation_passed: bool | None = None


@dataclass
class FrameworkStatus:
    version: str
    git_commit: str | None
    git_branch: str | None
    python_version: str
    platform_name: str
    docker_version: str
    nmap_version: str
    live_backend_ready: bool
    scenarios: list[ScenarioInfo] = field(default_factory=list)
    strategies: list[str] = field(default_factory=list)
    experiment_count: int = 0
    logs_experiment_count: int = 0
    checkpoint_count: int = 0
    latest_experiment: str | None = None
    latest_checkpoint: str | None = None
    env_checks: list = field(default_factory=list)


def humanize_id(identifier: str) -> str:
    return " ".join(part.capitalize() for part in identifier.split("_"))


def strategy_display_name(name: str) -> str:
    mapping = {
        "no_recon": "NoRecon",
        "heuristic": "Heuristic",
        "human": "Human",
        "q_learning": "Q-Learning",
        "dqn": "DQN",
    }
    return mapping.get(name, humanize_id(name))


def list_scenario_ids(root: Path) -> list[str]:
    return sorted(p.parent.name for p in root.glob("scenarios/*/scenario.yaml"))


def list_experiment_configs(root: Path) -> list[Path]:
    configs: list[Path] = []
    for pattern in ("experiments/campaigns/**/*.yaml",):
        for path in sorted(root.glob(pattern)):
            if path.name.startswith("_"):
                continue
            configs.append(path)
    return configs


def list_training_configs(root: Path) -> list[Path]:
    return sorted(root.glob("experiments/training/*_qlearning.yaml"))


def describe_experiment_config_label(path: Path) -> str:
    """Short tier/phase tag for experiment picker display."""
    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    except (OSError, yaml.YAMLError):
        return ""
    block = data.get("campaign") or data.get("experiment") or {}
    parts: list[str] = []
    phase = block.get("phase")
    if phase:
        parts.append(str(phase))
    benchmark = block.get("benchmark") or {}
    tier = benchmark.get("tier")
    if tier:
        parts.append(f"tier={tier}")
    if path.name == "benchmark_v1.yaml":
        parts.append("sweep")
    if "confirmatory" in path.parts:
        parts.append("confirmatory")
    elif "construct" in path.parts:
        parts.append("construct")
    return f" [{', '.join(parts)}]" if parts else ""


def _newest_name(paths: list[Path]) -> str | None:
    if not paths:
        return None
    newest = max(paths, key=lambda p: p.stat().st_mtime)
    if newest.name == "summary.json":
        return newest.parent.name
    if newest.name == "experiment.json":
        return newest.parent.name
    return newest.stem


def collect_status(*, root: Path | None = None) -> FrameworkStatus:
    repo = root or repo_root()
    checks = run_all_checks(root=repo)

    import mrf.strategy  # noqa: F401 — register strategies
    from mrf.strategy.registry import strategy_names

    scenarios: list[ScenarioInfo] = []
    for scenario_id in list_scenario_ids(repo):
        report = repo / "docs" / "generated" / "scenarios" / f"{scenario_id}_validation.md"
        passed = parse_validation_report(report)
        scenarios.append(
            ScenarioInfo(
                scenario_id=scenario_id,
                title=humanize_id(scenario_id),
                validation_passed=passed,
            )
        )

    result_dirs = [p.parent for p in repo.glob("results/*/summary.json")]
    logs_dirs = list(repo.glob("logs/experiments/*/experiment.json"))

    checkpoint_paths = list((repo / "tests/fixtures/checkpoints").glob("*.json"))
    checkpoint_paths.extend(repo.glob("logs/**/checkpoints/*.json"))

    latest_experiment = _newest_name(list(repo.glob("results/*/summary.json")))
    if latest_experiment is None and logs_dirs:
        latest_experiment = _newest_name(logs_dirs)

    latest_checkpoint = None
    if checkpoint_paths:
        latest_checkpoint = max(checkpoint_paths, key=lambda p: p.stat().st_mtime).name

    docker_ok = shutil.which("docker") is not None and docker_daemon_running()
    nmap_ok = shutil.which("nmap") is not None

    return FrameworkStatus(
        version=mrf_version(),
        git_commit=_git_commit(repo),
        git_branch=git_branch(repo),
        python_version=sys.version.split()[0],
        platform_name=platform.platform(),
        docker_version=docker_version(),
        nmap_version=nmap_version(),
        live_backend_ready=docker_ok and nmap_ok,
        scenarios=scenarios,
        strategies=[strategy_display_name(n) for n in strategy_names()],
        experiment_count=len(result_dirs),
        logs_experiment_count=len(logs_dirs),
        checkpoint_count=len(checkpoint_paths),
        latest_experiment=latest_experiment,
        latest_checkpoint=latest_checkpoint,
        env_checks=checks,
    )
