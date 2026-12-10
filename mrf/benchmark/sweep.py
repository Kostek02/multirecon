"""Cross-scenario strategy benchmark sweep — comparable runs for analysis.

Output layout (v1.0 showcase)::

    results/benchmark_v1/
      comparison.csv              # one row per scenario × strategy
      steps_long.csv              # all eval steps (long format)
      README.md
      manifest.json
      {scenario_id}/
        no_recon/episode/...
        heuristic/episode/...
        oracle/episode/...        # scripted validator optimal path
        q_learning/
          training/               # curve csv/jsonl, checkpoint, summary
          eval/episode/...
"""

from __future__ import annotations

import csv
import json
import shutil
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import yaml

from mrf.benchmark.oracle import oracle_action_objects
from mrf.config import load_scenario_by_id
from mrf.evaluation.episode_csv import append_episode_steps_csv, write_episode_steps_csv
from mrf.evaluation.metrics import compute_episode_metrics
from mrf.logging.provenance import collect_provenance, file_sha256, mrf_version
from mrf.rl.config import TrainingConfig, load_training_config
from mrf.rl.trainer import train
from mrf.strategy import get_strategy, run_episode
from strategy.human import HumanStrategy
from strategy.q_learning import QLearningStrategy

_REPO_ROOT = Path(__file__).resolve().parents[2]

DEFAULT_SCENARIOS = (
    "tiny_office",
    "small_office",
    "stopping_voi",
    "scan_tradeoff",
    "pivot_ambiguity",
)

EVAL_STRATEGIES = ("no_recon", "heuristic", "oracle")


@dataclass
class SweepConfig:
    id: str
    output_root: Path
    scenarios: list[str]
    seed: int
    backend_mode: str
    training_episodes: int
    training_hyperparameters: dict[str, Any]
    skip_train: bool = False
    force: bool = False
    source_path: Path | None = None

    @classmethod
    def from_yaml(cls, path: Path | str) -> SweepConfig:
        config_path = Path(path).resolve()
        raw = yaml.safe_load(config_path.read_text(encoding="utf-8")) or {}
        block = raw.get("sweep") or raw.get("benchmark_sweep") or raw
        if not isinstance(block, dict):
            raise ValueError("sweep config must be a mapping")
        sweep_id = block.get("id", "benchmark_v1")
        out = block.get("output", f"results/{sweep_id}")
        output_root = Path(out)
        if not output_root.is_absolute():
            output_root = (_REPO_ROOT / output_root).resolve()
        training = dict(block.get("training", {}))
        hyper = dict(training.get("hyperparameters", {}))
        return cls(
            id=sweep_id,
            output_root=output_root,
            scenarios=list(block.get("scenarios", DEFAULT_SCENARIOS)),
            seed=int(block.get("seed", 1)),
            backend_mode=str(block.get("backend_mode", "offline_fixture")),
            training_episodes=int(training.get("episodes", 100)),
            training_hyperparameters={
                "alpha": float(hyper.get("alpha", 0.1)),
                "gamma": float(hyper.get("gamma", 0.95)),
                "epsilon_start": float(hyper.get("epsilon_start", 1.0)),
                "epsilon_end": float(hyper.get("epsilon_end", 0.05)),
                "epsilon_decay_episodes": int(hyper.get("epsilon_decay_episodes", 80)),
                "eval_every": int(hyper.get("eval_every", 10)),
            },
            skip_train=bool(block.get("skip_train", False)),
            force=bool(block.get("force", False)),
            source_path=config_path,
        )


@dataclass
class SweepResult:
    config: SweepConfig
    comparison_rows: list[dict[str, Any]] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)


def _utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _scenario_dir(config: SweepConfig, scenario_id: str) -> Path:
    return config.output_root / scenario_id


def _strategy_eval_dir(config: SweepConfig, scenario_id: str, strategy: str) -> Path:
    return _scenario_dir(config, scenario_id) / strategy / "episode"


def _training_dir(config: SweepConfig, scenario_id: str) -> Path:
    return _scenario_dir(config, scenario_id) / "q_learning" / "training"


def _ql_eval_dir(config: SweepConfig, scenario_id: str) -> Path:
    return _scenario_dir(config, scenario_id) / "q_learning" / "eval" / "episode"


def _checkpoint_path(config: SweepConfig, scenario_id: str) -> Path:
    return _training_dir(config, scenario_id) / f"{scenario_id}_qlearning.json"


def _frozen_checkpoint_path(scenario_id: str) -> Path | None:
    """Committed reference checkpoint for reproducible sweeps."""
    path = _REPO_ROOT / "tests" / "fixtures" / "checkpoints" / f"{scenario_id}_qlearning.json"
    return path if path.is_file() else None


def _seed_checkpoint_from_frozen(config: SweepConfig, scenario_id: str) -> Path | None:
    """Copy frozen checkpoint into sweep training dir when present."""
    frozen = _frozen_checkpoint_path(scenario_id)
    if frozen is None:
        return None
    train_dir = _training_dir(config, scenario_id)
    train_dir.mkdir(parents=True, exist_ok=True)
    ckpt = _checkpoint_path(config, scenario_id)
    if not ckpt.is_file() or config.force:
        shutil.copy2(frozen, ckpt)
    fixtures_dir = frozen.parent
    stem = frozen.stem
    for suffix in ("_training_curve.jsonl", "_training_curve.csv", "_training_summary.json"):
        src = fixtures_dir / f"{stem}{suffix}"
        if src.is_file():
            dest = train_dir / src.name
            if src.resolve() != dest.resolve():
                shutil.copy2(src, dest)
    return ckpt


def _training_config_for_scenario(config: SweepConfig, scenario_id: str) -> TrainingConfig:
    ckpt = _checkpoint_path(config, scenario_id)
    inline = _REPO_ROOT / "experiments" / "training" / f"{scenario_id}_qlearning.yaml"
    if inline.is_file():
        loaded = load_training_config(inline)
        return TrainingConfig(
            id=loaded.id,
            scenario_id=loaded.scenario_id,
            backend_mode=config.backend_mode,
            episodes=config.training_episodes or loaded.episodes,
            seed=config.seed,
            checkpoint_out=ckpt,
            hyperparameters={**loaded.hyperparameters, **config.training_hyperparameters},
            source_path=loaded.source_path,
        )
    return TrainingConfig(
        id=f"{scenario_id}_qlearning_{config.id}",
        scenario_id=scenario_id,
        backend_mode=config.backend_mode,
        episodes=config.training_episodes,
        seed=config.seed,
        checkpoint_out=ckpt,
        hyperparameters=dict(config.training_hyperparameters),
        source_path=config.source_path or _REPO_ROOT / "experiments" / "sweeps" / "benchmark_v1.yaml",
    )


def _copy_episode_artefacts(episode_dir: Path, dest: Path) -> None:
    dest.mkdir(parents=True, exist_ok=True)
    for name in (
        "events.jsonl",
        "manifest.json",
        "replay.json",
        "metrics.json",
        "narrative.md",
        "episode_explanation.md",
        "q_learning_postmortem.md",
    ):
        src = episode_dir / name
        if src.is_file():
            shutil.copy2(src, dest / name)
    write_episode_steps_csv(dest, dest / "steps.csv")


def _run_eval(
    config: SweepConfig,
    scenario_id: str,
    strategy_name: str,
    strategy,
    *,
    dest: Path,
    long_csv: Path,
) -> dict[str, Any]:
    dest.parent.mkdir(parents=True, exist_ok=True)
    if config.force and dest.is_dir():
        shutil.rmtree(dest)
    result = run_episode(
        strategy,
        scenario_id=scenario_id,
        seed=config.seed,
        backend_mode=config.backend_mode,
        logs_root=dest.parent,
        log_annotations={"benchmark_sweep": config.id, "strategy_role": strategy_name},
        write_narrative=True,
    )
    episode_dir = Path(result.metadata["episode_dir"])
    _copy_episode_artefacts(episode_dir, dest)
    metrics = compute_episode_metrics(dest)
    (dest / "metrics.json").write_text(json.dumps(metrics, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    append_episode_steps_csv(dest, long_csv)
    return metrics


def _oracle_strategy(scenario_id: str) -> HumanStrategy:
    actions = oracle_action_objects(scenario_id)
    return HumanStrategy(action_provider=iter(actions))


def _train_scenario(config: SweepConfig, scenario_id: str) -> Path:
    train_dir = _training_dir(config, scenario_id)
    train_dir.mkdir(parents=True, exist_ok=True)
    ckpt = _checkpoint_path(config, scenario_id)
    if ckpt.is_file() and not config.force:
        return ckpt
    seeded = _seed_checkpoint_from_frozen(config, scenario_id)
    if seeded is not None and not config.force:
        return seeded
    if config.force and train_dir.is_dir():
        for child in train_dir.iterdir():
            if child.is_file():
                child.unlink()
    tcfg = _training_config_for_scenario(config, scenario_id)
    train(tcfg)
    stem = ckpt.stem
    for suffix in ("_training_curve.jsonl", "_training_curve.csv", "_training_summary.json"):
        src = ckpt.parent / f"{stem}{suffix}"
        if src.is_file():
            dest = train_dir / src.name
            if src.resolve() != dest.resolve():
                shutil.copy2(src, dest)
    if ckpt.is_file():
        dest_ckpt = train_dir / ckpt.name
        if ckpt.resolve() != dest_ckpt.resolve():
            shutil.copy2(ckpt, dest_ckpt)
    return ckpt


def _comparison_row(scenario_id: str, strategy: str, metrics: dict[str, Any], **extra: Any) -> dict[str, Any]:
    row = {
        "scenario_id": scenario_id,
        "strategy": strategy,
        "step_count": metrics.get("cost", {}).get("step_count"),
        "scan_count": metrics.get("cost", {}).get("scan_count"),
        "critical_coverage": metrics.get("coverage", {}).get("critical"),
        "service_coverage": metrics.get("coverage", {}).get("service"),
        "host_coverage": metrics.get("coverage", {}).get("host"),
        "facts_per_action": metrics.get("efficiency", {}).get("facts_per_action"),
        "steps_after_critical": metrics.get("stopping", {}).get("steps_after_critical"),
        "exploitation_success": metrics.get("downstream_utility", {}).get("success"),
        "redundancy_rate": metrics.get("redundancy", {}).get("redundancy_rate"),
    }
    row.update(extra)
    return row


def _write_readme(config: SweepConfig, rows: list[dict[str, Any]]) -> None:
    lines = [
        f"# Benchmark sweep: {config.id}",
        "",
        f"Generated: {_utc_now()}",
        "",
        "Comparable **one seed** eval runs per scenario × strategy for thesis analysis.",
        "",
        "## Layout",
        "",
        "```",
        f"{config.output_root.name}/",
        "  comparison.csv       # wide summary (import into R/pandas)",
        "  steps_long.csv       # every eval step (long format)",
        "  {{scenario_id}}/",
        "    no_recon/episode/",
        "    heuristic/episode/",
        "    oracle/episode/          # validator optimal path (scripted)",
        "    q_learning/",
        "      training/              # tabular Q-learning curve + checkpoint",
        "      eval/episode/",
        "```",
        "",
        "## RL note",
        "",
        "MultiRecon v1.0 uses **tabular Q-learning** (Q-table + state hashing), not PyTorch/TensorFlow DQN.",
        "Training is episode-based with linear epsilon decay; see `training/training_curve.csv`.",
        "",
        "## Quick comparison",
        "",
        "| scenario | strategy | steps | critical | facts/action | steps_after_critical |",
        "| -------- | -------- | ----: | -------: | -----------: | -------------------: |",
    ]
    for row in rows:
        lines.append(
            f"| {row['scenario_id']} | {row['strategy']} | {row.get('step_count')} | "
            f"{row.get('critical_coverage')} | {row.get('facts_per_action')} | {row.get('steps_after_critical')} |"
        )
    lines.append("")
    (config.output_root / "README.md").write_text("\n".join(lines), encoding="utf-8")


def run_sweep(config: SweepConfig) -> SweepResult:
    result = SweepResult(config=config)
    if config.force and config.output_root.is_dir():
        shutil.rmtree(config.output_root)
    config.output_root.mkdir(parents=True, exist_ok=True)
    long_csv = config.output_root / "steps_long.csv"
    if long_csv.is_file():
        long_csv.unlink()

    for scenario_id in config.scenarios:
        try:
            load_scenario_by_id(scenario_id)
        except Exception as exc:
            result.errors.append(f"{scenario_id}: load failed: {exc}")
            continue

        for strategy_name in EVAL_STRATEGIES:
            try:
                if strategy_name == "oracle":
                    strategy = _oracle_strategy(scenario_id)
                else:
                    strategy = get_strategy(strategy_name)
                dest = _strategy_eval_dir(config, scenario_id, strategy_name)
                metrics = _run_eval(
                    config,
                    scenario_id,
                    strategy_name,
                    strategy,
                    dest=dest,
                    long_csv=long_csv,
                )
                if strategy_name == "oracle":
                    manifest_path = dest / "manifest.json"
                    if manifest_path.is_file():
                        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
                        manifest["strategy"] = "oracle"
                        manifest.setdefault("annotations", {})["oracle_path"] = True
                        manifest_path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
                result.comparison_rows.append(_comparison_row(scenario_id, strategy_name, metrics))
            except Exception as exc:
                result.errors.append(f"{scenario_id}/{strategy_name}: {exc}")

        ckpt: Path | None = None
        train_metrics_extra: dict[str, Any] = {}
        if not config.skip_train:
            try:
                ckpt = _train_scenario(config, scenario_id)
                summary_path = _training_dir(config, scenario_id) / f"{scenario_id}_qlearning_training_summary.json"
                train_metrics_extra = {
                    "training_episodes": config.training_episodes,
                    "checkpoint": str(ckpt.relative_to(_REPO_ROOT)) if ckpt.is_relative_to(_REPO_ROOT) else str(ckpt),
                }
                if summary_path.is_file():
                    train_metrics_extra["q_table_states"] = json.loads(summary_path.read_text()).get("state_count")
            except Exception as exc:
                result.errors.append(f"{scenario_id}/train: {exc}")
        else:
            ckpt = _checkpoint_path(config, scenario_id)
            if ckpt.is_file():
                train_metrics_extra = {"checkpoint": str(ckpt.relative_to(_REPO_ROOT))}

        if ckpt is not None and ckpt.is_file():
            try:
                ql = QLearningStrategy.from_checkpoint(ckpt)
                dest = _ql_eval_dir(config, scenario_id)
                metrics = _run_eval(
                    config,
                    scenario_id,
                    "q_learning",
                    ql,
                    dest=dest,
                    long_csv=long_csv,
                )
                result.comparison_rows.append(
                    _comparison_row(scenario_id, "q_learning", metrics, **train_metrics_extra)
                )
            except Exception as exc:
                result.errors.append(f"{scenario_id}/q_learning: {exc}")

    comparison_path = config.output_root / "comparison.csv"
    if result.comparison_rows:
        fieldnames: list[str] = []
        for row in result.comparison_rows:
            for key in row:
                if key not in fieldnames:
                    fieldnames.append(key)
        with comparison_path.open("w", encoding="utf-8", newline="") as fh:
            writer = csv.DictWriter(fh, fieldnames=fieldnames, extrasaction="ignore")
            writer.writeheader()
            writer.writerows(result.comparison_rows)

    comparison_rel = None
    if comparison_path.is_file():
        try:
            comparison_rel = str(comparison_path.relative_to(_REPO_ROOT))
        except ValueError:
            comparison_rel = str(comparison_path)
    manifest = {
        "schema_version": "1.0",
        "sweep_id": config.id,
        "generated_at": _utc_now(),
        "mrf_version": mrf_version(),
        "seed": config.seed,
        "backend_mode": config.backend_mode,
        "scenarios": config.scenarios,
        "strategies": list(EVAL_STRATEGIES) + ["q_learning"],
        "training_episodes": config.training_episodes,
        "training_hyperparameters": config.training_hyperparameters,
        "provenance": collect_provenance(include_packages=True),
        "comparison_csv": comparison_rel,
        "errors": result.errors,
    }
    if config.source_path:
        manifest["config_sha256"] = file_sha256(config.source_path)
    (config.output_root / "manifest.json").write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    _write_readme(config, result.comparison_rows)
    try:
        from mrf.benchmark.sweep_export import write_benchmark_tables

        write_benchmark_tables(config.output_root)
    except FileNotFoundError:
        pass
    try:
        from mrf.evaluation.plots import plot_benchmark_training_overlay

        plot_benchmark_training_overlay(config.output_root)
    except ImportError:
        pass
    return result
