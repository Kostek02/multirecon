"""Batch experiment runner: strategies × seeds → logs → summary.json.

Writes ``experiment.json`` with config SHA256 and provenance. Resolves Q-Learning
checkpoints and scripted Human actions from experiment YAML.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable

from envs.action import Action
from mrf.evaluation.metrics import (
    aggregate_summary,
    compute_episode_metrics,
    write_summary_csv,
)
from mrf.experiment.config import ExperimentConfig, load_experiment_config
from mrf.logging.paths import RUN_CONTEXT_EXPERIMENT, experiment_dir, experiment_episodes_dir
from mrf.config import load_scenario_by_id
from mrf.logging.provenance import collect_deployment_provenance, collect_provenance, file_sha256, nmap_version, repo_relative_path
from mrf.rl.checkpoint import checkpoint_observation_encoder
from mrf.logging.schema import SCHEMA_VERSION
from mrf.strategy.registry import get_strategy
from mrf.strategy.runner import run_episode
from strategy.human import HumanStrategy
from strategy.q_learning import QLearningStrategy
from strategy.dqn import DQNStrategy

_REPO_ROOT = Path(__file__).resolve().parents[2]


@dataclass
class ExperimentResult:
    """Summary of a completed experiment run."""

    experiment_id: str
    experiment_dir: Path
    episode_count: int
    summary: dict[str, Any] = field(default_factory=dict)


def _utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def _config_sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _resolve_strategy(
    strategy_name: str,
    scripted_actions: tuple[Action, ...] | None,
    checkpoint: Path | None,
):
    if strategy_name == "human" and scripted_actions is not None:
        return HumanStrategy(action_provider=iter(scripted_actions))
    if strategy_name == "q_learning":
        if checkpoint is None:
            raise ValueError("q_learning requires checkpoint")
        return QLearningStrategy.from_checkpoint(checkpoint)
    if strategy_name == "dqn":
        if checkpoint is None:
            raise ValueError("dqn requires checkpoint")
        return DQNStrategy.from_checkpoint(checkpoint)
    return get_strategy(strategy_name)


def _job_key(strategy: str, seed: int | None) -> str:
    return f"{strategy}:{seed}"


def _completed_jobs(experiment_id: str) -> set[str]:
    completed: set[str] = set()
    eps_root = experiment_episodes_dir(experiment_id)
    if not eps_root.is_dir():
        return completed
    for ep_dir in eps_root.iterdir():
        if not ep_dir.is_dir():
            continue
        manifest_path = ep_dir / "manifest.json"
        events_path = ep_dir / "events.jsonl"
        if not manifest_path.is_file() or not events_path.is_file():
            continue
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        if manifest.get("status") != "finished":
            continue
        strategy = manifest.get("strategy")
        seed = manifest.get("seed")
        if strategy:
            completed.add(_job_key(strategy, seed))
    return completed


def run_experiment(
    config: ExperimentConfig,
    *,
    skip_completed: bool = False,
    only_strategy: str | None = None,
    episode_retry: int = 0,
    on_job_complete: Callable[[str, int | None, str], None] | None = None,
) -> ExperimentResult:
    """Run all episodes for an experiment and write summaries."""
    root = experiment_dir(config.id)
    episodes_root = experiment_episodes_dir(config.id)
    episodes_root.mkdir(parents=True, exist_ok=True)
    done = _completed_jobs(config.id) if skip_completed else set()

    try:
        config_source = str(config.source_path.relative_to(_REPO_ROOT))
    except ValueError:
        config_source = str(config.source_path)

    experiment_doc: dict[str, Any] = {
        "schema_version": SCHEMA_VERSION,
        "experiment_id": config.id,
        "scenario_id": config.scenario_id,
        "backend_mode": config.backend_mode,
        "campaign_phase": config.campaign_phase,
        "config_source": config_source,
        "config_sha256": _config_sha256(config.source_path),
        "observation_encoder": config.observation_encoder,
        "provenance": collect_provenance(include_packages=True),
        "started_at": _utc_now_iso(),
        "finished_at": None,
        "runs": [],
        "episodes": [],
    }
    if config.protocol_path is not None and config.protocol_path.is_file():
        experiment_doc["protocol_path"] = repo_relative_path(config.protocol_path)
        experiment_doc["protocol_sha256"] = file_sha256(config.protocol_path)
    if config.backend_mode == "live":
        experiment_doc["provenance"]["nmap_version"] = nmap_version()
        scenario = load_scenario_by_id(config.scenario_id)
        experiment_doc["provenance"].update(
            collect_deployment_provenance(compose_path=scenario.compose_file)
        )
    (root / "experiment.json").write_text(
        json.dumps(experiment_doc, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )

    episode_metrics: list[dict[str, Any]] = []
    if skip_completed:
        for ep_dir in episodes_root.iterdir():
            if ep_dir.is_dir() and (ep_dir / "metrics.json").is_file():
                episode_metrics.append(json.loads((ep_dir / "metrics.json").read_text(encoding="utf-8")))

    for strategy_name, seed, scripted_actions, checkpoint in config.iter_episode_jobs():
        if only_strategy is not None and strategy_name != only_strategy:
            continue
        if skip_completed and _job_key(strategy_name, seed) in done:
            if on_job_complete is not None:
                on_job_complete(strategy_name, seed, "skipped")
            continue
        strategy = _resolve_strategy(strategy_name, scripted_actions, checkpoint)
        log_annotations: dict[str, Any] = dict(config.log_annotations)
        if checkpoint is not None:
            log_annotations["checkpoint_path"] = repo_relative_path(checkpoint)
            log_annotations["checkpoint_sha256"] = file_sha256(checkpoint)
        episode_encoder = config.observation_encoder
        if checkpoint is not None:
            ckpt_enc = checkpoint_observation_encoder(checkpoint)
            if ckpt_enc:
                episode_encoder = ckpt_enc
        log_annotations["observation_encoder"] = episode_encoder

        attempts = 0
        run_status = "failed"
        while True:
            try:
                result = run_episode(
                    strategy,
                    scenario_id=config.scenario_id,
                    logs_root=episodes_root,
                    experiment_id=config.id,
                    backend_mode=config.backend_mode,
                    run_context=RUN_CONTEXT_EXPERIMENT,
                    seed=seed,
                    log_annotations=log_annotations,
                    observation_encoder=episode_encoder,
                )
                episode_path = Path(result.metadata["episode_dir"])
                metrics = compute_episode_metrics(episode_path, write=True)
                from mrf.evaluation.diagnostics import write_transfer_diagnostics

                if strategy_name in ("q_learning", "dqn") and checkpoint is not None:
                    write_transfer_diagnostics(
                        episode_path,
                        checkpoint_path=checkpoint,
                        output_path=episode_path / "transfer_diagnostics.json",
                    )
                elif config.backend_mode == "live":
                    write_transfer_diagnostics(
                        episode_path,
                        checkpoint_path=checkpoint,
                        output_path=episode_path / "transfer_diagnostics.json",
                    )
                run_status = "finished"
                break
            except Exception:
                attempts += 1
                ep_dirs = sorted(episodes_root.glob("ep_*"), key=lambda p: p.stat().st_mtime, reverse=True)
                for ep_dir in ep_dirs:
                    manifest_path = ep_dir / "manifest.json"
                    if manifest_path.is_file():
                        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
                        if manifest.get("strategy") == strategy_name and manifest.get("seed") == seed:
                            if manifest.get("status") != "finished":
                                manifest["status"] = "failed"
                                manifest["failure_reason"] = "episode execution failed"
                                manifest_path.write_text(
                                    json.dumps(manifest, indent=2, sort_keys=True) + "\n",
                                    encoding="utf-8",
                                )
                            break
                if attempts > episode_retry:
                    raise

        manifest_data: dict[str, Any] = {}
        manifest_path = episode_path / "manifest.json"
        if manifest_path.is_file():
            manifest_data = json.loads(manifest_path.read_text(encoding="utf-8"))

        experiment_doc["runs"].append(
            {
                "run_id": f"{strategy_name}_s{seed}",
                "strategy": strategy_name,
                "seed": seed,
                "backend": config.backend_mode,
                "episode_id": result.run_id,
                "status": run_status,
                "duration_ms": manifest_data.get("duration_ms"),
            }
        )

        episode_metrics.append(metrics)
        experiment_doc["episodes"].append(
            {
                "episode_id": result.run_id,
                "strategy": strategy_name,
                "seed": seed,
                "scripted": scripted_actions is not None,
                "checkpoint": repo_relative_path(checkpoint) if checkpoint else None,
                "episode_dir": str(episode_path.relative_to(root)),
                "metrics_path": str((episode_path / "metrics.json").relative_to(root)),
            }
        )
        if on_job_complete is not None:
            on_job_complete(strategy_name, seed, "complete")

    summary = aggregate_summary(episode_metrics)
    (root / "summary.json").write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    write_summary_csv(summary, root / "summary.csv")

    experiment_doc["finished_at"] = _utc_now_iso()
    experiment_doc["summary_path"] = "summary.json"
    (root / "experiment.json").write_text(
        json.dumps(experiment_doc, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )

    return ExperimentResult(
        experiment_id=config.id,
        experiment_dir=root,
        episode_count=len(episode_metrics),
        summary=summary,
    )


def run_experiment_file(path: str | Path) -> ExperimentResult:
    """Load config from YAML and run experiment."""
    return run_experiment(load_experiment_config(path))
