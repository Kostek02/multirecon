"""Dedicated sim-to-real transfer report generator."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

_REPO_ROOT = Path(__file__).resolve().parents[2]


def build_sim_to_real_report(campaign_dir: Path | str) -> str:
    """Summarise offline vs live transfer evidence for a campaign."""
    root = Path(campaign_dir)
    lines = [
        f"# Sim-to-real report — {root.name}",
        "",
        "## Transfer matrix",
        "",
        "| Component | Transfers | Notes |",
        "| --------- | --------- | ----- |",
        "| Scan-parse-knowledge boundary | Partial | Fixture vs live XML may differ |",
        "| Heuristic rules | Partial | Depends on banner/service fidelity |",
        "| Tabular Q-learning | Limited | State aliasing + fixture-trained Q |",
        "| DQN | Limited | Requires obs_v2 + live calibration |",
        "| Pivot abstraction | No | Not executed in live Docker range |",
        "",
    ]

    parity_path = root / "reports" / "parity_report.md"
    if parity_path.is_file():
        lines.extend(["## Parity report", "", parity_path.read_text(encoding="utf-8")[:3000], ""])

    rca_path = root / "reports" / "transfer_rca.md"
    if rca_path.is_file():
        lines.extend(["## Transfer RCA", "", rca_path.read_text(encoding="utf-8")[:3000], ""])

    for exp_dir in sorted(root.glob("*")):
        if not exp_dir.is_dir():
            continue
        summary = exp_dir / "summary.json"
        if summary.is_file():
            data = json.loads(summary.read_text(encoding="utf-8"))
            backend = data.get("backend_mode", "?")
            if backend == "live":
                lines.append(f"### Live arm: `{exp_dir.name}`")
                for strat, stats in sorted(data.get("strategies", {}).items()):
                    crit = stats.get("coverage", {}).get("critical_mean")
                    lines.append(f"- `{strat}` critical_coverage mean: {crit}")
                lines.append("")

    lines.extend([
        "## What does not transfer (and why)",
        "",
        "- Learned policies trained on offline fixtures encounter banner/version drift live",
        "- Stochastic observation parameters are not calibrated to live miss rates",
        "- Enterprise-scale scenarios lack validated_live status",
        "",
        "## Recommended follow-up",
        "",
        "- Expand validated_live beyond tiny_office/small_office",
        "- Run DQN transfer arm with obs_v2 + parity-gated deployment",
        "",
    ])
    return "\n".join(lines)


def write_sim_to_real_report(campaign_dir: Path | str) -> Path:
    root = Path(campaign_dir)
    out = root / "reports" / "sim_to_real_report.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(build_sim_to_real_report(root), encoding="utf-8")
    return out
