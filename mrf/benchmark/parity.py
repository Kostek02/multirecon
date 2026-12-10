"""Fixture vs live scan parity checks for sim-to-real experiments."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

from mrf.config import load_scenario_by_id
from mrf.strategy import get_strategy, run_episode
from mrf.util.retry_io import write_text as retry_write_text


def _scan_hash(path: Path) -> str | None:
    if not path.is_file():
        return None
    return hashlib.sha256(path.read_bytes()).hexdigest()[:16]


def compare_fixture_live_scan(
    scenario_id: str,
    *,
    subnet: str,
) -> dict[str, Any]:
    """Run offline and live service_scan on subnet; compare scan XML hashes."""
    strategy = get_strategy("heuristic")
    results: dict[str, Any] = {
        "scenario_id": scenario_id,
        "subnet": subnet,
        "action_type": "service_scan",
    }
    for backend in ("offline_fixture", "live"):
        try:
            ep = run_episode(
                strategy,
                scenario_id=scenario_id,
                backend_mode=backend,
                seed=99,
                log_runs=True,
                write_narrative=False,
            )
            ep_dir = Path(ep.metadata["episode_dir"])
            scans = sorted((ep_dir / "scans").glob("*.xml"))
            results[f"{backend}_hash"] = _scan_hash(scans[0]) if scans else None
            results[f"{backend}_steps"] = ep.step_count
        except Exception as exc:
            results[f"{backend}_error"] = str(exc)
    results["hashes_match"] = (
        results.get("offline_fixture_hash") is not None
        and results.get("offline_fixture_hash") == results.get("live_hash")
    )
    scenario = load_scenario_by_id(scenario_id)
    results["scan_range"] = scenario.ground_truth.get("scan_ranges", {}).get(subnet)
    return results


def write_triangulation_report(
    scenario_id: str,
    *,
    offline_summary: Path | str,
    live_summary: Path | str | None = None,
    replay_summary: Path | str | None = None,
    output_path: Path | str,
) -> Path:
    """Metric-level Δ table across backends for triangulation chapter."""
    def _load(path: Path | str | None) -> dict[str, Any]:
        if path is None:
            return {}
        p = Path(path)
        return json.loads(p.read_text(encoding="utf-8")) if p.is_file() else {}

    offline = _load(offline_summary)
    live = _load(live_summary)
    replay = _load(replay_summary)
    metrics = ("critical_coverage", "step_count", "facts_per_action", "service_coverage")

    lines = [
        f"# Triangulation report — {scenario_id}",
        "",
        "Metric-level comparison across backends (descriptive Δ).",
        "",
        "| Strategy | Metric | Offline | Live | Replay | Δ live-offline |",
        "| -------- | ------ | ------: | ---: | -----: | -------------: |",
    ]
    strategies = sorted(
        set(offline.get("strategies", {}))
        | set(live.get("strategies", {}))
        | set(replay.get("strategies", {}))
    )
    path_map = {
        "critical_coverage": ("coverage", "critical_mean"),
        "step_count": ("cost", "step_count_mean"),
        "facts_per_action": ("efficiency", "facts_per_action_mean"),
        "service_coverage": ("coverage", "service_mean"),
    }
    for strategy in strategies:
        for metric in metrics:
            keys = path_map[metric]

            def _val(summary: dict[str, Any]) -> float | None:
                block = summary.get("strategies", {}).get(strategy, {})
                v: Any = block
                for k in keys:
                    v = v.get(k) if isinstance(v, dict) else None
                return float(v) if v is not None else None

            off_v = _val(offline)
            live_v = _val(live)
            rep_v = _val(replay)
            delta = (live_v - off_v) if live_v is not None and off_v is not None else None
            lines.append(
                f"| {strategy} | {metric} | "
                f"{off_v if off_v is not None else '—'} | "
                f"{live_v if live_v is not None else '—'} | "
                f"{rep_v if rep_v is not None else '—'} | "
                f"{delta if delta is not None else '—'} |"
            )
    lines.extend(["", "## Scan parity", ""])
    parity_path = Path(output_path).parent / "parity_report.md"
    if parity_path.is_file():
        lines.append(f"See `{parity_path.name}` for fixture vs live XML hashes.")
    else:
        lines.append("Run campaign with live backend and parity.check enabled.")
    lines.append("")
    out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines), encoding="utf-8")
    return out


def write_parity_report(scenario_id: str, output_path: Path | str) -> Path:
    scenario = load_scenario_by_id(scenario_id)
    subnets = list(scenario.ground_truth.get("scan_ranges", {}).keys())
    results = [compare_fixture_live_scan(scenario_id, subnet=s) for s in subnets]
    out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    lines = [f"# Fixture vs live parity — {scenario_id}", ""]
    for row in results:
        lines.append(f"## {row['subnet']}")
        lines.append(f"- offline hash: {row.get('offline_fixture_hash')}")
        lines.append(f"- live hash: {row.get('live_hash')}")
        lines.append(f"- match: {row.get('hashes_match')}")
        if row.get("live_error"):
            lines.append(f"- live error: {row.get('live_error')}")
        lines.append("")
    retry_write_text(out, "\n".join(lines))
    retry_write_text(out.with_suffix(".json"), json.dumps(results, indent=2) + "\n")
    return out
