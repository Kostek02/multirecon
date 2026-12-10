"""Compare committed results/ snapshot with live logs/experiments/."""

from __future__ import annotations

import json
from pathlib import Path

from mrf.evaluation.diagnostics import compare_episode_replays
from mrf.logging.paths import experiment_dir

_REPO_ROOT = Path(__file__).resolve().parents[2]


def describe_results(experiment_id: str, *, compare_offline: str | None = None) -> str:
    """Return human-readable comparison of results/ vs logs/."""
    results_root = _REPO_ROOT / "results" / experiment_id
    logs_root = experiment_dir(experiment_id)

    lines = [f"Results snapshot: {experiment_id}", ""]

    if results_root.is_dir():
        summary_path = results_root / "summary.json"
        if summary_path.is_file():
            summary = json.loads(summary_path.read_text(encoding="utf-8"))
            lines.append(f"Committed summary: {summary_path.relative_to(_REPO_ROOT)}")
            lines.append(f"  episodes={summary.get('episode_count')}")
            for strategy, data in sorted(summary.get("strategies", {}).items()):
                cov = data.get("coverage", {})
                lines.append(
                    f"  {strategy}: critical={cov.get('critical_mean')} "
                    f"steps={data.get('cost', {}).get('step_count_mean')}"
                )
        artefacts = sorted(p.name for p in results_root.iterdir() if p.is_file())
        lines.append(f"  artefacts: {', '.join(artefacts)}")
    else:
        lines.append("Committed results: (not found)")

    lines.append("")
    if logs_root.is_dir():
        logs_summary = logs_root / "summary.json"
        lines.append(f"Live logs: {logs_root.relative_to(_REPO_ROOT)}")
        if logs_summary.is_file():
            summary = json.loads(logs_summary.read_text(encoding="utf-8"))
            lines.append(f"  episodes={summary.get('episode_count')}")
        repro = _REPO_ROOT / "results" / "repro" / f"{experiment_id}_manifest.json"
        if repro.is_file():
            lines.append(f"  repro manifest: {repro.relative_to(_REPO_ROOT)}")
        _append_step_diffs(lines, logs_root, compare_offline)
    else:
        lines.append("Live logs: (not found — re-run mrf-run experiment)")

    return "\n".join(lines)


def _append_step_diffs(
    lines: list[str],
    logs_root: Path,
    compare_offline: str | None,
) -> None:
    if not compare_offline:
        return
    offline_root = experiment_dir(compare_offline)
    if not offline_root.is_dir():
        return
    episodes_dir = logs_root / "episodes"
    offline_eps = offline_root / "episodes"
    if not episodes_dir.is_dir() or not offline_eps.is_dir():
        return

    lines.append("")
    lines.append(f"Step-level diff vs {compare_offline}:")
    for ep_dir in sorted(episodes_dir.iterdir()):
        if not ep_dir.is_dir():
            continue
        manifest_path = ep_dir / "manifest.json"
        if not manifest_path.is_file():
            continue
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        strategy = manifest.get("strategy")
        if not strategy:
            continue
        offline_match = None
        for off_dir in offline_eps.iterdir():
            if not off_dir.is_dir():
                continue
            off_m = json.loads((off_dir / "manifest.json").read_text(encoding="utf-8"))
            if off_m.get("strategy") == strategy:
                offline_match = off_dir
                break
        if offline_match is None:
            continue
        cmp = compare_episode_replays(offline_match, ep_dir)
        lines.append(
            f"  {strategy}: first_divergence_step={cmp.get('first_divergence_step')} "
            f"match_rate={cmp.get('action_match_rate')}"
        )


def print_results_summary(experiment_id: str, *, compare_offline: str | None = None) -> None:
    print(describe_results(experiment_id, compare_offline=compare_offline))
