"""Quick test for benchmark sweep on single scenario."""

from __future__ import annotations

from pathlib import Path

from mrf.benchmark.sweep import SweepConfig, run_sweep

_REPO = Path(__file__).resolve().parents[1]


def test_benchmark_sweep_tiny_office(tmp_path):
    out = tmp_path / "benchmark_test"
    cfg = SweepConfig(
        id="benchmark_test",
        output_root=out,
        scenarios=["tiny_office"],
        seed=1,
        backend_mode="offline_fixture",
        training_episodes=5,
        training_hyperparameters={
            "alpha": 0.1,
            "gamma": 0.95,
            "epsilon_start": 1.0,
            "epsilon_end": 0.05,
            "epsilon_decay_episodes": 4,
            "eval_every": 2,
        },
    )
    result = run_sweep(cfg)
    assert not result.errors, result.errors
    assert (out / "comparison.csv").is_file()
    assert (out / "steps_long.csv").is_file()
    assert (out / "tiny_office" / "no_recon" / "episode" / "steps.csv").is_file()
    assert (out / "tiny_office" / "oracle" / "episode" / "events.jsonl").is_file()
    assert (out / "tiny_office" / "q_learning" / "training" / "tiny_office_qlearning.json").is_file()
    rows = (out / "comparison.csv").read_text(encoding="utf-8").strip().splitlines()
    assert len(rows) == 5  # header + 4 strategies
