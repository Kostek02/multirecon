"""Benchmark discrimination smoke — competent strategies differ on training tier."""

from __future__ import annotations

from mrf.evaluation.metrics import compute_episode_metrics
from mrf.strategy import get_strategy, run_episode
from strategy.q_learning import QLearningStrategy


def test_heuristic_and_q_learning_differ_on_small_office(logs_tmp):
    heuristic = run_episode(
        get_strategy("heuristic"),
        scenario_id="small_office",
        logs_root=logs_tmp / "heuristic",
        seed=1,
    )
    q_learning = run_episode(
        QLearningStrategy.from_checkpoint("tests/fixtures/checkpoints/small_office_qlearning.json"),
        scenario_id="small_office",
        logs_root=logs_tmp / "q_learning",
        seed=1,
    )

    h_metrics = compute_episode_metrics(heuristic.metadata["episode_dir"], write=False)
    q_metrics = compute_episode_metrics(q_learning.metadata["episode_dir"], write=False)

    assert h_metrics["cost"]["step_count"] != q_metrics["cost"]["step_count"]
    assert h_metrics["efficiency"]["facts_per_action"] != q_metrics["efficiency"]["facts_per_action"]
