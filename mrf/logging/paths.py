"""Canonical log directory layout under logs/."""

from __future__ import annotations

from pathlib import Path

# Run context values — recorded in manifest and every event envelope.
RUN_CONTEXT_EPISODE = "episode"
RUN_CONTEXT_TEST = "test"
RUN_CONTEXT_EXPERIMENT = "experiment"


def repo_logs_root() -> Path:
    return Path(__file__).resolve().parents[2] / "logs"


def episodes_root() -> Path:
    """Strategy and manual runs: logs/episodes/{episode_id}/"""
    return repo_logs_root() / "episodes"


def test_episodes_root() -> Path:
    """Persisted pytest episode runs (opt-in): logs/tests/episodes/{episode_id}/"""
    return repo_logs_root() / "tests" / "episodes"


def experiments_root() -> Path:
    """Batch experiments: logs/experiments/{experiment_id}/"""
    return repo_logs_root() / "experiments"


def experiment_dir(experiment_id: str) -> Path:
    """Root directory for one experiment."""
    return experiments_root() / experiment_id


def experiment_episodes_dir(experiment_id: str) -> Path:
    """Episode logs for one experiment."""
    return experiment_dir(experiment_id) / "episodes"
