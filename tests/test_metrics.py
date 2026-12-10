"""Tests for log-derived episode metrics."""

from __future__ import annotations

import json
from pathlib import Path

from mrf.evaluation.metrics import (
    aggregate_summary,
    compute_episode_metrics,
    load_episode_events,
)

FIXTURES = Path(__file__).resolve().parent / "fixtures" / "episodes"
HEURISTIC = FIXTURES / "heuristic_s42"
NORECON = FIXTURES / "no_recon_s1"


def test_compute_metrics_from_heuristic_fixture():
    metrics = compute_episode_metrics(HEURISTIC, write=False)
    assert metrics["schema_version"] == "1.3"
    assert metrics["coverage"]["critical"] == 1.0
    assert metrics["coverage"]["host"] == 1.0
    assert metrics["efficiency"]["new_facts_total"] > 0
    assert "information" in metrics
    assert "behaviour" in metrics
    assert metrics["cost"]["scan_count"] >= 2
    assert metrics["cost"]["total_action_cost"] > 0
    assert metrics["stopping"]["critical_discovery_step"] == 4
    assert metrics["stopping"]["voluntary_stop"] is True
    assert metrics["stopping"]["regret_vs_oracle_steps"] is not None
    assert metrics["downstream_utility"]["success"] is True


def test_metrics_deterministic():
    first = compute_episode_metrics(HEURISTIC, write=False)
    second = compute_episode_metrics(HEURISTIC, write=False)
    assert first == second


def test_write_metrics_json(tmp_path):
    import shutil

    episode_copy = tmp_path / "episode"
    shutil.copytree(HEURISTIC, episode_copy)
    compute_episode_metrics(episode_copy, write=True)
    written = json.loads((episode_copy / "metrics.json").read_text())
    assert written["coverage"]["critical"] == 1.0


def test_aggregate_summary():
    heuristic = compute_episode_metrics(HEURISTIC, write=False)
    norecon = compute_episode_metrics(NORECON, write=False)
    summary = aggregate_summary([heuristic, norecon])
    assert summary["episode_count"] == 2
    assert summary["strategies"]["heuristic"]["coverage"]["critical_mean"] == 1.0
    assert summary["strategies"]["no_recon"]["coverage"]["critical_mean"] == 0.0
    assert "stopping" in summary["strategies"]["heuristic"]
    assert "steps_after_critical_mean" in summary["strategies"]["heuristic"]["stopping"]


def test_idrf_metrics_from_dependency_episode():
    from envs.action import Action, ActionType
    from envs.episode import step
    from envs.state import EnvState
    from mrf.config import load_scenario_by_id
    from mrf.evaluation.metrics import compute_idrf_metrics
    from mrf.logging.schema import EVENT_EPISODE_FINISHED, EVENT_STEP_COMPLETED

    scenario = load_scenario_by_id("information_dependency_v1")
    state = EnvState.initial(scenario)
    base = Path(__file__).resolve().parents[1] / "scenarios/information_dependency_v1/fixtures"
    result = step(
        Action(type=ActionType.SERVICE_SCAN, target_subnet="dmz"),
        state=state,
        scenario=scenario,
        xml_path=base / "information_dependency_v1_dmz_service_scan.xml",
    )
    events = [
        {
            "event_type": EVENT_STEP_COMPLETED,
            "step": 1,
            "payload": {
                "knowledge_objects_revealed": result.metadata.get("knowledge_objects_revealed", []),
                "information_unlocks_fired": result.metadata.get("information_unlocks_fired", []),
            },
        },
        {
            "event_type": EVENT_EPISODE_FINISHED,
            "payload": {"step_count": 1, "knowledge_objects_revealed": ["env_file"], "information_unlocks_fired": ["unlock_corp_subnet"]},
        },
    ]
    idrf = compute_idrf_metrics(events)
    assert idrf is not None
    assert idrf["knowledge_objects_revealed"] == 1
    assert idrf["information_unlocks_fired"] == 1
    assert idrf["unlock_latency"] == 1


def test_load_episode_events():
    manifest, events = load_episode_events(HEURISTIC)
    assert manifest["strategy"] == "heuristic"
    assert any(e["event_type"] == "EpisodeFinished" for e in events)
