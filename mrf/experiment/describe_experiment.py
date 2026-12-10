"""Human-readable experiment campaign summaries."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from mrf.analysis.stats import analyse_all_metrics
from mrf.evaluation.export import load_summary
from mrf.logging.paths import experiment_dir

_REPO_ROOT = Path(__file__).resolve().parents[2]


def describe_experiment(experiment_id: str) -> str:
    """Return a terminal-friendly campaign summary."""
    root = experiment_dir(experiment_id)
    exp_path = root / "experiment.json"
    if not exp_path.is_file():
        raise FileNotFoundError(f"experiment not found: {root}")

    exp_doc = json.loads(exp_path.read_text(encoding="utf-8"))
    summary = load_summary(experiment_id)

    lines = [
        f"Experiment: {experiment_id}",
        f"Scenario: {exp_doc.get('scenario_id')}  backend={exp_doc.get('backend_mode')}",
        f"Episodes: {summary.get('episode_count', 0)}",
        "",
        f"{'Strategy':<12}  {'Runs':>4}  {'Crit':>5}  {'Svc':>5}  "
        f"{'Steps':>5}  {'F/A':>6}  {'Stop+':>5}",
        "-" * 52,
    ]

    for strategy, data in sorted(summary.get("strategies", {}).items()):
        cov = data.get("coverage", {})
        cost = data.get("cost", {})
        eff = data.get("efficiency", {})
        stop = data.get("stopping", {})
        lines.append(
            f"{strategy:<12}  {data.get('run_count', 0):4d}  "
            f"{cov.get('critical_mean', 0):5.2f}  {cov.get('service_mean', 0):5.2f}  "
            f"{cost.get('step_count_mean', 0):5.1f}  "
            f"{eff.get('facts_per_action_mean', 0):6.2f}  "
            f"{stop.get('steps_after_critical_mean', 0):5.1f}"
        )

    lines.append("")
    try:
        analyses = analyse_all_metrics(experiment_id)
        limitations: list[str] = []
        for analysis in analyses.values():
            lim = analysis.get("limitations", {})
            for item in lim.get("flags", []):
                if item not in limitations:
                    limitations.append(item)
        if limitations:
            lines.append("Analysis limitations:")
            for item in limitations:
                lines.append(f"  - {item}")
    except (FileNotFoundError, ImportError):
        lines.append("(Run mrf-analyse all for inferential statistics)")

    results_path = _REPO_ROOT / "results" / experiment_id
    if results_path.is_dir():
        lines.append("")
        lines.append(f"Committed results: {results_path.relative_to(_REPO_ROOT)}")

    return "\n".join(lines)


def print_experiment_summary(experiment_id: str) -> None:
    print(describe_experiment(experiment_id))
