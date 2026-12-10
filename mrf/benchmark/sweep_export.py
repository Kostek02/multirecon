"""Turn sweep comparison.csv into small CSV/Markdown tables."""

from __future__ import annotations

import csv
from pathlib import Path

_REPO_ROOT = Path(__file__).resolve().parents[2]

_DISPLAY_COLUMNS = (
    ("scenario_id", "Scenario"),
    ("strategy", "Strategy"),
    ("step_count", "Steps"),
    ("scan_count", "Scans"),
    ("critical_coverage", "Critical"),
    ("service_coverage", "Service"),
    ("facts_per_action", "Facts/action"),
    ("steps_after_critical", "Steps after critical"),
    ("exploitation_success", "Exploit OK"),
    ("redundancy_rate", "Redundancy"),
)


def _read_comparison(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def write_benchmark_tables(sweep_root: Path | str) -> dict[str, Path]:
    """Write tables under {sweep_root}/tables/."""
    root = Path(sweep_root)
    comparison = root / "comparison.csv"
    if not comparison.is_file():
        raise FileNotFoundError(f"missing {comparison}")
    rows = _read_comparison(comparison)
    tables_dir = root / "tables"
    tables_dir.mkdir(parents=True, exist_ok=True)

    csv_out = tables_dir / "strategy_comparison.csv"
    with csv_out.open("w", encoding="utf-8", newline="") as fh:
        if rows:
            writer = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
            writer.writeheader()
            writer.writerows(rows)

    md_lines = [
        "# Strategy comparison (benchmark sweep)",
        "",
        "Seed=1, offline fixtures. Oracle = validator optimal path.",
        "",
        "| " + " | ".join(label for _, label in _DISPLAY_COLUMNS) + " |",
        "| " + " | ".join("---" for _ in _DISPLAY_COLUMNS) + " |",
    ]
    for row in rows:
        cells = []
        for key, _ in _DISPLAY_COLUMNS:
            val = row.get(key, "")
            if val in ("", "None"):
                val = "—"
            cells.append(str(val))
        md_lines.append("| " + " | ".join(cells) + " |")
    md_lines.append("")
    md_path = tables_dir / "strategy_comparison.md"
    md_path.write_text("\n".join(md_lines), encoding="utf-8")

    tex_lines = [
        "% Auto-generated from comparison.csv",
        "\\begin{table}[ht]",
        "\\centering",
        "\\caption{Reconnaissance strategy comparison across benchmark scenarios (seed=1).}",
        "\\label{tab:benchmark-strategy-comparison}",
        "\\small",
        "\\begin{tabular}{llrrrrrrrl}",
        "\\hline",
        "Scenario & Strategy & Steps & Scans & Crit. & Svc. & F/A & SAC & Exploit & Redund. \\\\",
        "\\hline",
    ]
    for row in rows:
        tex_lines.append(
            " & ".join(
                [
                    row.get("scenario_id", "").replace("_", "\\_"),
                    row.get("strategy", ""),
                    row.get("step_count", "—"),
                    row.get("scan_count", "—"),
                    row.get("critical_coverage", "—"),
                    row.get("service_coverage", "—"),
                    row.get("facts_per_action", "—"),
                    row.get("steps_after_critical", "—") or "—",
                    row.get("exploitation_success", "—"),
                    row.get("redundancy_rate", "—"),
                ]
            )
            + " \\\\"
        )
    tex_lines.extend(["\\hline", "\\end{tabular}", "\\end{table}", ""])
    tex_path = tables_dir / "strategy_comparison.tex"
    tex_path.write_text("\n".join(tex_lines), encoding="utf-8")

    return {"csv": csv_out, "md": md_path, "tex": tex_path}
