"""Human-readable Q-Learning checkpoint / training summaries."""

from __future__ import annotations

import json
from pathlib import Path

from mrf.rl.checkpoint import load_checkpoint

_REPO_ROOT = Path(__file__).resolve().parents[2]


def describe_training(checkpoint_path: Path | str) -> str:
    """Return a terminal-friendly training provenance summary."""
    path = Path(checkpoint_path)
    if not path.is_absolute():
        path = _REPO_ROOT / path
    if not path.is_file():
        raise FileNotFoundError(f"checkpoint not found: {path}")

    q_table, metadata = load_checkpoint(path)
    hp = metadata.get("hyperparameters", {})
    prov = metadata.get("provenance", {})

    lines = [
        f"Checkpoint: {path.relative_to(_REPO_ROOT) if path.is_relative_to(_REPO_ROOT) else path}",
        f"Scenario: {metadata.get('scenario_id')}",
        f"Training episodes: {metadata.get('training_episodes', 0)}",
        f"Created: {metadata.get('created_at', '—')}",
        "",
        "Hyperparameters:",
        f"  alpha={hp.get('alpha')}  gamma={hp.get('gamma')}  "
        f"epsilon_start={hp.get('epsilon_start')}  epsilon_end={hp.get('epsilon_end')}  "
        f"epsilon_decay_episodes={hp.get('epsilon_decay_episodes')}",
        "",
        f"Q-table: {q_table.state_count()} states, {q_table.entry_count()} (s,a) entries",
        "",
        "Provenance:",
    ]
    for key in ("mrf_version", "git_commit", "scenario_sha256", "training_config_sha256", "seed"):
        if key in prov:
            val = prov[key]
            if key.endswith("sha256") and isinstance(val, str) and len(val) > 16:
                val = val[:12] + "…"
            lines.append(f"  {key}: {val}")

    # Top states by entry count
    top_states = sorted(q_table.values.items(), key=lambda kv: -len(kv[1]))[:5]
    if top_states:
        lines.append("")
        lines.append("Top states (by action count):")
        for state_key, actions in top_states:
            best = max(actions.items(), key=lambda kv: kv[1])
            lines.append(f"  {state_key[:60]}… → best Q={best[1]:.3f} for {best[0][:40]}")

    return "\n".join(lines)


def print_training_summary(checkpoint_path: Path | str) -> None:
    print(describe_training(checkpoint_path))
