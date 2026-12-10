"""Tests for transfer diagnostics and trajectory export."""

from __future__ import annotations

import json
from pathlib import Path

from mrf.evaluation.diagnostics import (
    analyze_state_collisions,
    build_transfer_diagnostics,
    compare_episode_replays,
    export_knowledge_trajectory,
    policy_agreement_matrix,
)
from mrf.logging.schema import SCHEMA_VERSION_RCA
from mrf.strategy import get_strategy, run_episode

CHECKPOINT = Path(__file__).resolve().parent / "fixtures" / "checkpoints" / "small_office_qlearning.json"
FIXTURE_HEURISTIC = Path(__file__).resolve().parent / "fixtures" / "episodes" / "heuristic_s42"


def test_export_knowledge_trajectory_fixture(logs_tmp: Path):
    out = export_knowledge_trajectory(FIXTURE_HEURISTIC, logs_tmp / "traj.csv")
    assert out.is_file()
    text = out.read_text(encoding="utf-8")
    assert "critical_coverage" in text
    assert "frontier_size" in text


def test_compare_identical_replay_prefix(logs_tmp: Path):
    strategy = get_strategy("heuristic")
    a = run_episode(strategy, logs_root=logs_tmp / "a", seed=42, scenario_id="tiny_office")
    b = run_episode(strategy, logs_root=logs_tmp / "b", seed=42, scenario_id="tiny_office")
    cmp = compare_episode_replays(
        Path(a.metadata["episode_dir"]),
        Path(b.metadata["episode_dir"]),
    )
    assert cmp["first_divergence_step"] is None
    assert cmp["action_match_rate"] == 1.0


def test_transfer_diagnostics_with_checkpoint(logs_tmp: Path):
    from strategy.q_learning import QLearningStrategy

    strategy = QLearningStrategy.from_checkpoint(CHECKPOINT)
    result = run_episode(
        strategy,
        logs_root=logs_tmp,
        seed=1,
        scenario_id="small_office",
        log_annotations={"rca_observations": True},
    )
    ep_dir = Path(result.metadata["episode_dir"])
    manifest = json.loads((ep_dir / "manifest.json").read_text(encoding="utf-8"))
    assert manifest["schema_version"] == SCHEMA_VERSION_RCA

    diag = build_transfer_diagnostics(ep_dir, checkpoint_path=CHECKPOINT)
    assert diag["state_key_sequence"]
    assert diag["unique_state_keys"] >= 1
    assert "db01" in diag.get("discovered_host_ids", [])


def test_policy_agreement_matrix(logs_tmp: Path):
    heur = run_episode(
        get_strategy("heuristic"),
        logs_root=logs_tmp / "h",
        seed=1,
        scenario_id="small_office",
    )
    from strategy.q_learning import QLearningStrategy

    ql = run_episode(
        QLearningStrategy.from_checkpoint(CHECKPOINT),
        logs_root=logs_tmp / "q",
        seed=1,
        scenario_id="small_office",
    )
    matrix = policy_agreement_matrix(
        {
            "heuristic": Path(heur.metadata["episode_dir"]),
            "q_learning": Path(ql.metadata["episode_dir"]),
        }
    )
    assert "heuristic" in matrix["strategies"]
    assert matrix["action_match_rate"]["heuristic"]["q_learning"] >= 0.0


def test_state_collision_analysis():
    summary = analyze_state_collisions(CHECKPOINT)
    assert summary["state_count"] > 0
    assert summary["mean_actions_per_state"] > 0


def test_rca_observation_vector_logged(logs_tmp: Path):
    from strategy.q_learning import QLearningStrategy

    result = run_episode(
        QLearningStrategy.from_checkpoint(CHECKPOINT),
        logs_root=logs_tmp,
        seed=1,
        scenario_id="small_office",
        log_annotations={"rca_observations": True},
    )
    ep_dir = Path(result.metadata["episode_dir"])
    events = [
        json.loads(line)
        for line in (ep_dir / "events.jsonl").read_text().strip().splitlines()
    ]
    steps = [e for e in events if e["event_type"] == "StepCompleted"]
    assert any("observation_vector" in s["payload"] for s in steps)
