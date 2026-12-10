"""DQN checkpoint persistence — schema v2.0 with PyTorch weights sidecar."""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from mrf.logging.provenance import collect_provenance, file_sha256, mrf_version, repo_relative_path
from mrf.rl.dqn_agent import DQNAgent

CHECKPOINT_SCHEMA_VERSION = "2.0"
_REPO_ROOT = Path(__file__).resolve().parents[2]


def _utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def weights_path_for(checkpoint_path: Path | str) -> Path:
    """Return the PyTorch weights sidecar path for a DQN checkpoint JSON."""
    path = Path(checkpoint_path)
    return path.with_suffix(".pt")


def save_dqn_checkpoint(
    path: Path | str,
    *,
    agent: DQNAgent,
    scenario_id: str,
    hyperparameters: dict[str, Any],
    training_episodes: int,
    seed: int | None = None,
    training_config_path: Path | str | None = None,
    observation_encoder: str | None = None,
) -> Path:
    """Write DQN checkpoint JSON + PyTorch weights sidecar."""
    out = Path(path)
    out.parent.mkdir(parents=True, exist_ok=True)
    weights_path = weights_path_for(out)

    require_torch = __import__("mrf.rl.dqn_network", fromlist=["require_torch"]).require_torch
    torch_mod = require_torch()
    torch_mod.save(agent.q_net.state_dict(), weights_path)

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

    encoder = observation_encoder or agent.observation_encoder
    payload = {
        "schema_version": CHECKPOINT_SCHEMA_VERSION,
        "strategy": "dqn",
        "scenario_id": scenario_id,
        "observation_encoder": encoder,
        "hyperparameters": hyperparameters,
        "training_episodes": training_episodes,
        "weights_file": weights_path.name,
        "weights_sha256": file_sha256(weights_path),
        "network": {
            "obs_dim": agent.obs_dim,
            "action_feat_dim": agent.action_feat_dim,
            "hidden_dim": hyperparameters.get("hidden_dim", 128),
        },
        "created_at": _utc_now_iso(),
        "provenance": provenance,
    }
    out.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return out


def load_dqn_checkpoint(
    path: Path | str,
    *,
    scenario=None,
) -> tuple[DQNAgent, dict[str, Any]]:
    """Load DQN agent and metadata from checkpoint JSON + weights sidecar."""
    src = Path(path)
    if not src.is_file():
        raise FileNotFoundError(f"checkpoint not found: {src}")

    payload = json.loads(src.read_text(encoding="utf-8"))
    schema = payload.get("schema_version")
    if schema not in (CHECKPOINT_SCHEMA_VERSION, "2.0"):
        raise ValueError(f"unsupported DQN checkpoint schema: {schema!r}")

    if scenario is None:
        from mrf.config import load_scenario_by_id

        scenario = load_scenario_by_id(payload["scenario_id"])

    hp = dict(payload.get("hyperparameters", {}))
    network = payload.get("network", {})
    hp.setdefault("hidden_dim", network.get("hidden_dim", 128))

    agent = DQNAgent.from_metadata(scenario, payload)
    weights_path = src.parent / payload.get("weights_file", src.with_suffix(".pt").name)
    if not weights_path.is_file():
        weights_path = weights_path_for(src)
    if not weights_path.is_file():
        raise FileNotFoundError(f"DQN weights not found: {weights_path}")

    require_torch = __import__("mrf.rl.dqn_network", fromlist=["require_torch"]).require_torch
    torch_mod = require_torch()
    state_dict = torch_mod.load(weights_path, map_location="cpu", weights_only=True)
    agent.q_net.load_state_dict(state_dict)
    agent._sync_target()
    agent.q_net.eval()
    agent.target_net.eval()

    metadata = {
        **payload,
        "checkpoint_path": str(src),
        "weights_path": str(weights_path),
    }
    return agent, metadata
