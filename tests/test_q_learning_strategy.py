"""Tests for Q-Learning strategy integration."""

from __future__ import annotations

import json
from pathlib import Path

from mrf.logging.schema import EVENT_EPISODE_FINISHED
from mrf.strategy import get_strategy, run_episode, strategy_names
from strategy.q_learning import QLearningStrategy

FIXTURE_CHECKPOINT = (
    Path(__file__).resolve().parent / "fixtures" / "checkpoints" / "tiny_office_qlearning.json"
)
SMALL_OFFICE_CHECKPOINT = (
    Path(__file__).resolve().parent / "fixtures" / "checkpoints" / "small_office_qlearning.json"
)


def test_q_learning_registered():
    assert "q_learning" in strategy_names()


def test_q_learning_completes_offline_episode(logs_tmp: Path):
    strategy = QLearningStrategy.from_checkpoint(FIXTURE_CHECKPOINT)
    result = run_episode(strategy, logs_root=logs_tmp, seed=42)

    assert result.terminated is True
    assert result.step_count >= 1
    episode_dir = Path(result.metadata["episode_dir"])
    assert (episode_dir / "events.jsonl").is_file()
    assert (episode_dir / "replay.json").is_file()


def test_q_learning_deterministic_eval(logs_tmp: Path):
    strategy_a = QLearningStrategy.from_checkpoint(FIXTURE_CHECKPOINT)
    strategy_b = QLearningStrategy.from_checkpoint(FIXTURE_CHECKPOINT)

    result_a = run_episode(strategy_a, logs_root=logs_tmp / "a", seed=99)
    result_b = run_episode(strategy_b, logs_root=logs_tmp / "b", seed=99)

    replay_a = json.loads((Path(result_a.metadata["episode_dir"]) / "replay.json").read_text())
    replay_b = json.loads((Path(result_b.metadata["episode_dir"]) / "replay.json").read_text())
    assert replay_a["steps"] == replay_b["steps"]
    assert result_a.step_count == result_b.step_count


def test_q_learning_manifest_and_annotations(logs_tmp: Path):
    strategy = QLearningStrategy.from_checkpoint(FIXTURE_CHECKPOINT)
    result = run_episode(
        strategy,
        logs_root=logs_tmp,
        seed=7,
        log_annotations={"checkpoint_path": str(FIXTURE_CHECKPOINT)},
    )

    manifest = json.loads((Path(result.metadata["episode_dir"]) / "manifest.json").read_text())
    assert manifest["strategy"] == "q_learning"
    assert manifest["annotations"]["checkpoint_path"] == str(FIXTURE_CHECKPOINT)


def test_q_learning_discovers_critical_asset(logs_tmp: Path):
    strategy = QLearningStrategy.from_checkpoint(FIXTURE_CHECKPOINT)
    result = run_episode(strategy, logs_root=logs_tmp, seed=1)

    finished = _finished_event(Path(result.metadata["episode_dir"]))
    assert "db01" in finished["payload"]["discovered_host_ids"]


def test_small_office_q_learning_confirmatory_trajectory(logs_tmp: Path):
    """Frozen checkpoint reproduces confirmatory offline path on small_office fixtures."""
    strategy = QLearningStrategy.from_checkpoint(SMALL_OFFICE_CHECKPOINT)
    result = run_episode(
        strategy,
        logs_root=logs_tmp,
        seed=1,
        scenario_id="small_office",
    )
    replay = json.loads(
        (Path(result.metadata["episode_dir"]) / "replay.json").read_text(encoding="utf-8")
    )
    action_types = [step["action"]["type"] for step in replay["steps"]]
    assert action_types == [
        "service_scan",
        "pivot",
        "service_scan",
        "pivot",
        "service_scan",
        "stop",
    ]
    finished = _finished_event(Path(result.metadata["episode_dir"]))
    assert finished["payload"]["final_coverage"]["critical"] == 1.0
    assert result.step_count == 6


def test_small_office_q_learning_state_space_summary():
    from mrf.evaluation.diagnostics import analyze_state_collisions

    summary = analyze_state_collisions(SMALL_OFFICE_CHECKPOINT)
    assert summary["state_count"] >= 10
    assert summary["total_state_action_pairs"] > summary["state_count"]


def test_get_strategy_q_learning_without_checkpoint_raises():
    try:
        get_strategy("q_learning")
        raised = False
    except Exception:
        raised = True
    # Factory creates instance without checkpoint path — should fail at load
    assert raised


def _finished_event(episode_dir: Path) -> dict:
    events = [
        json.loads(line)
        for line in (episode_dir / "events.jsonl").read_text().strip().splitlines()
    ]
    return next(e for e in events if e["event_type"] == EVENT_EPISODE_FINISHED)
