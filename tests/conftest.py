"""Pytest configuration for MultiRecon.

Layout:
  tests/              — unit and integration tests (flat)
  tests/integration/  — Docker and live-range probes

Markers:
  docker       — requires Docker daemon
  live         — requires nmap (optional deployed range)
  slow         — long-running training; skipped in CI
  persist_logs — keeps episode logs under logs/tests/episodes/

CI:
  pytest -m "not docker and not slow and not live"

Key modules:
  test_experiment_runner — offline experiment pipeline (gates G5/G6)
  test_benchmark_validation — static scenario QA
  test_episode_replay — replay.json round-trip
  test_artefacts      — export, report, entry points
"""

from __future__ import annotations

from pathlib import Path

import pytest

from mrf.logging.paths import RUN_CONTEXT_TEST, test_episodes_root

REPO_ROOT = Path(__file__).resolve().parents[1]


def pytest_configure(config: pytest.Config) -> None:
    config.addinivalue_line("markers", "docker: requires Docker daemon and network access")
    config.addinivalue_line("markers", "slow: long-running training or integration tests")
    config.addinivalue_line("markers", "live: requires nmap and optionally deployed cyber range")
    config.addinivalue_line(
        "markers",
        "persist_logs: save episode logs under logs/tests/episodes/ with test annotations",
    )
    config.addinivalue_line(
        "markers",
        "research_confidence: scientific regression and IV defensibility checks",
    )


@pytest.fixture
def logs_tmp(tmp_path: Path, request: pytest.FixtureRequest) -> Path:
    """Episode log root — ephemeral by default; persistent when @pytest.mark.persist_logs."""
    if request.node.get_closest_marker("persist_logs"):
        root = test_episodes_root()
        root.mkdir(parents=True, exist_ok=True)
        return root
    return tmp_path / "episodes"


@pytest.fixture
def log_context(request: pytest.FixtureRequest) -> dict:
    """Run context and annotations passed to MultiReconEnv / EpisodeLogger."""
    if request.node.get_closest_marker("persist_logs"):
        return {
            "run_context": RUN_CONTEXT_TEST,
            "log_annotations": {
                "source": "pytest",
                "test_node_id": request.node.nodeid,
                "test_name": request.node.name,
            },
        }
    return {"run_context": "episode", "log_annotations": {}}
