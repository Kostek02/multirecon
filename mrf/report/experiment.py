"""Experiment markdown report generation."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from mrf.analysis.stats import METRIC_PATHS, analyse_all_metrics
from mrf.evaluation.export import (
    _descriptive_markdown_table,
    _inferential_markdown_section,
    descriptive_rows,
    load_analysis_files,
    load_summary,
)
from mrf.logging.paths import experiment_dir

_REPO_ROOT = Path(__file__).resolve().parents[2]


def _repo_rel(path: Path) -> str:
    try:
        return path.resolve().relative_to(_REPO_ROOT).as_posix()
    except ValueError:
        return path.as_posix()


def _load_experiment_doc(experiment_id: str) -> dict[str, Any]:
    path = experiment_dir(experiment_id) / "experiment.json"
    if not path.is_file():
        raise FileNotFoundError(f"experiment.json not found: {path}")
    return json.loads(path.read_text(encoding="utf-8"))


def generate_experiment_report(experiment_id: str, *, run_analysis: bool = False) -> str:
    """Build a markdown report from frozen experiment artefacts."""
    if run_analysis:
        analyse_all_metrics(experiment_id)

    doc = _load_experiment_doc(experiment_id)
    summary = load_summary(experiment_id)
    analyses = load_analysis_files(experiment_id)
    desc_rows = descriptive_rows(summary)

    provenance = doc.get("provenance", {})
    lines = [
        f"# Experiment report: `{experiment_id}`\n",
        "## Overview\n",
        f"- Scenario: `{doc.get('scenario_id')}`\n",
        f"- Backend: `{doc.get('backend_mode')}`\n",
        f"- Episodes: {summary.get('episode_count', 0)}\n",
        f"- Config SHA256: `{doc.get('config_sha256', 'n/a')}`\n",
        f"- Git commit: `{provenance.get('git_commit', 'n/a')}`\n",
        f"- MRF version: `{provenance.get('mrf_version', 'n/a')}`\n",
        "\n## Strategies\n",
    ]
    for strategy, data in sorted(summary.get("strategies", {}).items()):
        lines.append(f"- **{strategy}**: {data['run_count']} runs\n")

    lines.append("\n## Descriptive statistics\n\n")
    lines.append(_descriptive_markdown_table(desc_rows))

    if analyses:
        lines.append("\n## Inferential statistics\n\n")
        lines.append(_inferential_markdown_section(analyses))

    lines.append("\n## Episode index\n\n")
    lines.append("| Episode | Strategy | Seed |\n| --- | --- | ---: |\n")
    for ep in doc.get("episodes", []):
        lines.append(f"| {ep.get('episode_id')} | {ep.get('strategy')} | {ep.get('seed')} |\n")

    lines.append("\n## Artefact paths\n\n")
    root = experiment_dir(experiment_id)
    lines.append(f"- Experiment log: `{_repo_rel(root)}`\n")
    lines.append(f"- Summary: `{_repo_rel(root / 'summary.json')}`\n")
    for metric in METRIC_PATHS:
        analysis_path = root / f"analysis_{metric}.json"
        if analysis_path.is_file():
            lines.append(f"- Analysis ({metric}): `{_repo_rel(analysis_path)}`\n")

    return "".join(lines)


def write_experiment_report(
    experiment_id: str,
    output_path: Path | str | None = None,
    *,
    run_analysis: bool = False,
) -> Path:
    if output_path is None:
        out = _REPO_ROOT / "results" / experiment_id / "report.md"
    else:
        out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(generate_experiment_report(experiment_id, run_analysis=run_analysis), encoding="utf-8")
    return out
