"""WP4: IV defensibility — literature refs, oracle, checkpoint provenance."""

import json

from mrf.benchmark.oracle import oracle_actions_for_scenario
from mrf.benchmark.validate import validate_benchmark
from mrf.config import load_scenario_by_id
from mrf.logging.provenance import file_sha256
from strategy.heuristic_rules import HEURISTIC_RULES


def test_heuristic_literature_refs_complete():
    for rule_id in ("R1", "R2", "R3", "R4", "R5", "R6", "R7"):
        assert rule_id in HEURISTIC_RULES
        assert HEURISTIC_RULES[rule_id]["literature_ref"]


def test_human_oracle_matches_validator():
    scenario = load_scenario_by_id("small_office")
    result = validate_benchmark(scenario)
    oracle_actions = oracle_actions_for_scenario(scenario)
    assert oracle_actions[-1] == {"type": "stop"}
    assert len(oracle_actions) == len(result.oracle_path)


def test_human_oracle_matches_confirmatory_yaml():
    import yaml

    raw = yaml.safe_load(
        open(
            "experiments/dissertation/EXP05_Reconnaissance_Constructs/budget_pressure_v1.yaml",
            encoding="utf-8",
        ).read()
    )
    scripted = None
    for run in raw["campaign"]["strategies"]:
        if run.get("strategy") == "human":
            scripted = run["scripted"][0]["actions"]
            break
    assert scripted is not None
    oracle = oracle_actions_for_scenario(load_scenario_by_id("budget_pressure_v1"))
    assert scripted == oracle


def test_small_office_checkpoint_exists():
    path = "tests/fixtures/checkpoints/small_office_qlearning.json"
    ckpt = json.loads(open(path, encoding="utf-8").read())
    assert ckpt.get("scenario_id") == "small_office"
    assert ckpt.get("provenance", {}).get("scenario_sha256")


def test_training_summary_after_train(tmp_path):
    from mrf.rl.config import TrainingConfig
    from mrf.rl.trainer import train

    cfg = TrainingConfig(
        id="test_train",
        scenario_id="tiny_office",
        backend_mode="offline_fixture",
        episodes=2,
        seed=1,
        checkpoint_out=tmp_path / "test_ckpt.json",
        hyperparameters={"alpha": 0.1, "gamma": 0.9, "epsilon_decay_episodes": 2},
        source_path=tmp_path / "train.yaml",
    )
    cfg.source_path.write_text("training:\n  id: test\n", encoding="utf-8")
    result = train(cfg)
    summary_path = result.checkpoint_path.parent / f"{result.checkpoint_path.stem}_training_summary.json"
    assert summary_path.is_file()
    summary = json.loads(summary_path.read_text())
    assert summary["checkpoint_sha256"] == file_sha256(result.checkpoint_path)
