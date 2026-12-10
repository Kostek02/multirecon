"""Campaign-level behavioural comparison report (E14)."""

from __future__ import annotations

import json
from pathlib import Path

from mrf.analysis.behaviour import FAILURE_MODES, analyse_experiment_behaviour


def write_behaviour_comparison(experiment_id: str, output_path: Path) -> Path:
    """Write behaviour_comparison.md and behaviour_analysis.json."""
    analysis = analyse_experiment_behaviour(experiment_id)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    json_path = output_path.with_suffix(".json")
    json_path.write_text(json.dumps(analysis, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    lines = [
        f"# Behaviour comparison — `{experiment_id}`",
        "",
        "## Mean trajectory distance (within strategy)",
        "",
        "| Strategy | Mean distance | Fingerprints |",
        "| --- | ---: | ---: |",
    ]
    for strategy, dist in sorted(analysis.get("mean_trajectory_distance", {}).items()):
        fps = len(analysis.get("strategies", {}).get(strategy, []))
        lines.append(f"| {strategy} | {dist:.4f} | {fps} |")
    lines.extend(["", "## Failure mode taxonomy", ""])
    for mode, desc in FAILURE_MODES.items():
        lines.append(f"- **{mode}:** {desc}")
    lines.append("")
    output_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return output_path
