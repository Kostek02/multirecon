"""Export CSV/Markdown tables from experiment artefacts."""

from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Any

from mrf.analysis.stats import METRIC_PATHS
from mrf.logging.paths import experiment_dir
from mrf.util.retry_io import write_text as retry_write_text

_REPO_ROOT = Path(__file__).resolve().parents[2]


def _results_root(experiment_id: str, output_dir: Path | None = None) -> Path:
    if output_dir is not None:
        return output_dir
    return _REPO_ROOT / "results" / experiment_id


def load_summary(experiment_id: str) -> dict[str, Any]:
    path = experiment_dir(experiment_id) / "summary.json"
    if not path.is_file():
        raise FileNotFoundError(f"summary not found: {path}")
    return json.loads(path.read_text(encoding="utf-8"))


def load_analysis_files(experiment_id: str) -> dict[str, dict[str, Any]]:
    root = experiment_dir(experiment_id)
    analyses: dict[str, dict[str, Any]] = {}
    for metric in METRIC_PATHS:
        path = root / f"analysis_{metric}.json"
        if path.is_file():
            analyses[metric] = json.loads(path.read_text(encoding="utf-8"))
    return analyses


def descriptive_rows(summary: dict[str, Any], analyses: dict[str, dict[str, Any]] | None = None) -> list[dict[str, Any]]:
    bootstrap = (analyses or {}).get("critical_coverage", {}).get("bootstrap_ci", {})
    rows: list[dict[str, Any]] = []
    for strategy, data in sorted(summary.get("strategies", {}).items()):
        ci = bootstrap.get(strategy, {})
        rows.append(
            {
                "strategy": strategy,
                "run_count": data["run_count"],
                "critical_coverage_mean": data["coverage"]["critical_mean"],
                "critical_coverage_ci_low": ci.get("ci_low"),
                "critical_coverage_ci_high": ci.get("ci_high"),
                "host_coverage_mean": data["coverage"]["host_mean"],
                "service_coverage_mean": data["coverage"]["service_mean"],
                "facts_per_action_mean": data["efficiency"]["facts_per_action_mean"],
                "step_count_mean": data["cost"]["step_count_mean"],
                "steps_after_critical_mean": data.get("stopping", {}).get(
                    "steps_after_critical_mean", 0.0
                ),
                "exploitation_success_rate": data["downstream_utility"]["success_rate"],
            }
        )
    return rows


def inferential_rows(analyses: dict[str, dict[str, Any]]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for metric, analysis in sorted(analyses.items()):
        kw = analysis["kruskal_wallis"]
        rows.append(
            {
                "metric": metric,
                "kruskal_h": kw["statistic"],
                "kruskal_p": kw["p_value"],
                "significant": kw["significant"],
            }
        )
        for pair in analysis.get("pairwise_mann_whitney", []):
            if pair.get("insufficient_samples"):
                continue
            rows.append(
                {
                    "metric": metric,
                    "comparison": f"{pair['left']} vs {pair['right']}",
                    "mann_whitney_p": pair["p_value"],
                    "adjusted_p": pair.get("p_value_adjusted"),
                    "cliffs_delta": pair.get("cliffs_delta"),
                    "significant": pair.get("significant"),
                }
            )
    return rows


def write_descriptive_csv(rows: list[dict[str, Any]], path: Path) -> None:
    if not rows:
        return
    path.parent.mkdir(parents=True, exist_ok=True)

    def _write() -> None:
        with path.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
            writer.writeheader()
            writer.writerows(rows)

    from mrf.util.retry_io import retry_os

    retry_os(_write)


def write_descriptive_latex(rows: list[dict[str, Any]], path: Path) -> str:
    lines = [
        "\\begin{table}[ht]",
        "\\centering",
        "\\caption{Descriptive statistics by strategy}",
        "\\begin{tabular}{lrrrrrrr}",
        "\\toprule",
        "Strategy & Runs & Critical & Host & Service & Facts/Action & Steps & Stop+Crit \\\\",
        "\\midrule",
    ]
    for row in rows:
        lines.append(
            f"{row['strategy']} & {row['run_count']} & "
            f"{row['critical_coverage_mean']:.4f} & {row['host_coverage_mean']:.4f} & "
            f"{row['service_coverage_mean']:.4f} & {row['facts_per_action_mean']:.4f} & "
            f"{row['step_count_mean']:.1f} & {row['steps_after_critical_mean']:.1f} \\\\"
        )
    lines.extend(["\\bottomrule", "\\end{tabular}", "\\end{table}"])
    text = "\n".join(lines) + "\n"
    path.parent.mkdir(parents=True, exist_ok=True)
    retry_write_text(path, text)
    return text


def _descriptive_markdown_table(rows: list[dict[str, Any]]) -> str:
    header = (
        "| Strategy | Runs | Critical [95% CI] | Host | Service | Facts/Action | Steps | "
        "Steps+Crit | Success |\n"
    )
    sep = "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |\n"
    body = ""
    for row in rows:
        ci_lo = row.get("critical_coverage_ci_low")
        ci_hi = row.get("critical_coverage_ci_high")
        if ci_lo is not None and ci_hi is not None:
            crit = f"{row['critical_coverage_mean']:.4f} [{ci_lo:.4f}, {ci_hi:.4f}]"
        else:
            crit = f"{row['critical_coverage_mean']:.4f}"
        body += (
            f"| {row['strategy']} | {row['run_count']} | "
            f"{crit} | {row['host_coverage_mean']:.4f} | "
            f"{row['service_coverage_mean']:.4f} | {row['facts_per_action_mean']:.4f} | "
            f"{row['step_count_mean']:.1f} | {row['steps_after_critical_mean']:.1f} | "
            f"{row['exploitation_success_rate']:.4f} |\n"
        )
    return header + sep + body


def _inferential_markdown_section(analyses: dict[str, dict[str, Any]]) -> str:
    lines: list[str] = []
    for metric, analysis in sorted(analyses.items()):
        if analysis.get("skipped"):
            lines.append(f"### {metric}\n\n")
            lines.append(f"_Skipped: {analysis.get('reason', 'insufficient groups')}_\n\n")
            continue
        kw = analysis["kruskal_wallis"]
        lines.append(f"### {metric}\n\n")
        lines.append(
            f"Kruskal-Wallis: H={kw['statistic']:.4f}, p={kw['p_value']:.6f}, "
            f"significant={kw['significant']}\n\n"
        )
        lines.append("| Comparison | p | adj p | Cliff's delta | significant |\n")
        lines.append("| --- | ---: | ---: | ---: | --- |\n")
        for pair in analysis.get("pairwise_mann_whitney", []):
            if pair.get("insufficient_samples"):
                lines.append(f"| {pair['left']} vs {pair['right']} | — | — | — | insufficient |\n")
                continue
            lines.append(
                f"| {pair['left']} vs {pair['right']} | {pair['p_value']:.6f} | "
                f"{pair.get('p_value_adjusted', 0):.6f} | {pair.get('cliffs_delta', 0):.4f} | "
                f"{pair.get('significant')} |\n"
            )
        lines.append("\n")
    return "".join(lines)


def _inferential_latex_section(analyses: dict[str, dict[str, Any]]) -> str:
    lines = [
        "\\begin{table}[ht]",
        "\\centering",
        "\\caption{Inferential statistics}",
        "\\begin{tabular}{lrrl}",
        "\\toprule",
        "Metric & H & p & Significant \\\\",
        "\\midrule",
    ]
    for metric, analysis in sorted(analyses.items()):
        if analysis.get("skipped"):
            reason = analysis.get("reason", "skipped")
            lines.append(f"{metric} & — & — & {reason} \\\\")
            continue
        kw = analysis["kruskal_wallis"]
        sig = "Yes" if kw["significant"] else "No"
        lines.append(f"{metric} & {kw['statistic']:.3f} & {kw['p_value']:.4f} & {sig} \\\\")
    lines.extend(["\\bottomrule", "\\end{tabular}", "\\end{table}", ""])
    return "\n".join(lines)


def _is_descriptive_only(summary: dict[str, Any], min_n: int = 5) -> bool:
    strategies = summary.get("strategies", {})
    if not strategies:
        return True
    return all(int(data.get("run_count", 0)) < min_n for data in strategies.values())


def export_experiment(
    experiment_id: str,
    *,
    output_dir: Path | str | None = None,
    export_formats: tuple[str, ...] | None = None,
    min_n_for_inferential: int = 5,
) -> dict[str, Path]:
    """Write CSV, LaTeX, and Markdown tables under results/{experiment_id}/."""
    formats = export_formats or ("csv", "md", "tex")
    out = _results_root(experiment_id, Path(output_dir) if output_dir else None)
    summary = load_summary(experiment_id)
    analyses = load_analysis_files(experiment_id)
    desc_rows = descriptive_rows(summary, analyses)
    descriptive_only = _is_descriptive_only(summary, min_n_for_inferential)

    paths: dict[str, Path] = {
        "summary_json": out / "summary.json",
    }
    out.mkdir(parents=True, exist_ok=True)
    if "csv" in formats:
        paths["descriptive_csv"] = out / "tables_descriptive.csv"
        write_descriptive_csv(desc_rows, paths["descriptive_csv"])
    if "tex" in formats:
        paths["descriptive_tex"] = out / "tables_descriptive.tex"
        write_descriptive_latex(desc_rows, paths["descriptive_tex"])
    if "md" in formats:
        paths["descriptive_md"] = out / "tables_descriptive.md"
        retry_write_text(paths["descriptive_md"], _descriptive_markdown_table(desc_rows))
    if analyses and not descriptive_only:
        # Do not banner the whole file when summary already has n ≥ min_n;
        # per-metric empty/identical groups are handled inside each block.
        inferential = "# Inferential statistics\n\n" + _inferential_markdown_section(analyses)
        if "md" in formats:
            paths["inferential_md"] = out / "tables_inferential.md"
            retry_write_text(paths["inferential_md"], inferential)
        if "tex" in formats:
            paths["inferential_tex"] = out / "tables_inferential.tex"
            retry_write_text(paths["inferential_tex"], _inferential_latex_section(analyses))
    elif analyses and descriptive_only and "md" in formats:
        banner = (
            f"> **Inferential omitted:** every learner strategy has n < {min_n_for_inferential} "
            "(freeze stochastic tier uses n≥30 offline / n≥30 live H8; `human`/`oracle` stays n=1 "
            "and is excluded from KW/MWU). See `experiments/protocols/confirmatory_v3_0_0.yaml`.\n\n"
            "# Descriptive only\n\n"
            "Inferential statistics omitted because every learner strategy has fewer than "
            f"{min_n_for_inferential} runs.\n"
        )
        paths["inferential_md"] = out / "tables_inferential.md"
        retry_write_text(paths["inferential_md"], banner)
    retry_write_text(
        paths["summary_json"],
        json.dumps(summary, indent=2, sort_keys=True) + "\n",
    )
    return paths
