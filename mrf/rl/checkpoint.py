"""Save/load Q-Learning checkpoints (table + a bit of training metadata)."""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from envs.encoders import DEFAULT_OBSERVATION_ENCODER
from mrf.logging.provenance import collect_provenance, file_sha256, mrf_version, repo_relative_path
from mrf.rl.q_table import QTable

CHECKPOINT_SCHEMA_VERSION = "1.0"
_REPO_ROOT = Path(__file__).resolve().parents[2]


def _utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def save_checkpoint(
    path: Path | str,
    *,
    q_table: QTable,
    scenario_id: str,
    hyperparameters: dict[str, Any],
    training_episodes: int,
    seed: int | None = None,
    training_config_path: Path | str | None = None,
    scenario_path: Path | str | None = None,
    observation_encoder: str = "obs_v1",
) -> Path:
    """Write a checkpoint JSON file with embedded training provenance."""
    out = Path(path)
    out.parent.mkdir(parents=True, exist_ok=True)

    provenance: dict[str, Any] = {
        "mrf_version": mrf_version(),
        **collect_provenance(),
    }
    if seed is not None:
        provenance["seed"] = seed
    if training_config_path is not None:
        cfg = Path(training_config_path)
        if cfg.is_file():
            provenance["training_config_path"] = repo_relative_path(cfg)
            provenance["training_config_sha256"] = file_sha256(cfg)
    if scenario_path is not None:
        sc = Path(scenario_path)
        if sc.is_file():
            provenance["scenario_path"] = repo_relative_path(sc)
            provenance["scenario_sha256"] = file_sha256(sc)
    elif scenario_id:
        default_scenario = _REPO_ROOT / "scenarios" / scenario_id / "scenario.yaml"
        if default_scenario.is_file():
            provenance["scenario_path"] = repo_relative_path(default_scenario)
            provenance["scenario_sha256"] = file_sha256(default_scenario)

    payload = {
        "schema_version": CHECKPOINT_SCHEMA_VERSION,
        "scenario_id": scenario_id,
        "observation_encoder": observation_encoder,
        "hyperparameters": hyperparameters,
        "training_episodes": training_episodes,
        "q_table": q_table.to_dict(),
        "created_at": _utc_now_iso(),
        "provenance": provenance,
    }
    out.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return out


def load_checkpoint(path: Path | str) -> tuple[QTable, dict[str, Any]]:
    """Load Q-table and metadata from a checkpoint file."""
    src = Path(path)
    if not src.is_file():
        raise FileNotFoundError(f"checkpoint not found: {src}")

    payload = json.loads(src.read_text(encoding="utf-8"))
    schema = payload.get("schema_version")
    if schema not in (CHECKPOINT_SCHEMA_VERSION, "1.0"):
        raise ValueError(f"unsupported checkpoint schema: {schema!r}")

    hyperparameters = dict(payload.get("hyperparameters", {}))
    alpha = float(hyperparameters.get("alpha", 0.1))
    gamma = float(hyperparameters.get("gamma", 0.95))
    q_table = QTable.from_dict(payload.get("q_table", {}), alpha=alpha, gamma=gamma)

    metadata = {
        "schema_version": schema,
        "scenario_id": payload.get("scenario_id"),
        "hyperparameters": hyperparameters,
        "training_episodes": payload.get("training_episodes", 0),
        "created_at": payload.get("created_at"),
        "checkpoint_path": repo_relative_path(src),
        "provenance": dict(payload.get("provenance", {})),
    }
    return q_table, metadata


def checkpoint_observation_encoder(checkpoint: Path) -> str | None:
    """Read observation encoder from a Q-Learning or DQN checkpoint, if present."""
    if not checkpoint.is_file():
        return None
    payload = json.loads(checkpoint.read_text(encoding="utf-8"))
    enc = payload.get("observation_encoder") or payload.get("network", {}).get("observation_encoder")
    if enc:
        return str(enc)
    if payload.get("strategy") == "dqn":
        return None
    return DEFAULT_OBSERVATION_ENCODER
