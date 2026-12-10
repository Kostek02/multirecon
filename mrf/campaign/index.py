"""Campaign-level INDEX.md for researcher navigation."""

from __future__ import annotations

from pathlib import Path

from mrf.campaign.context import CampaignContext


def write_campaign_index(ctx: CampaignContext) -> Path:
    """Write campaign-level artefact index linking all experiment outputs."""
    root = ctx.output_root
    lines = [
        f"# Campaign index: {ctx.campaign_id}",
        "",
        f"- Scenario: `{ctx.config.scenario_id}`",
        f"- Phase: `{ctx.config.phase}`",
        f"- Backends: {', '.join(ctx.config.backends)}",
        "",
        "## Campaign artefacts",
        "",
        "- [README.md](README.md)",
        "- [manifest.json](manifest.json)",
        "- [campaign.yaml](campaign.yaml)",
    ]
    if (root / "campaign_summary.json").is_file():
        lines.append("- [campaign_summary.json](campaign_summary.json)")
    reports = root / "reports"
    if reports.is_dir():
        for name, label in (
            ("oracle_brief.md", "Oracle brief"),
            ("strategy_diff.md", "Strategy diff"),
            ("parity_report.md", "Fixture vs live parity"),
            ("visual_summary.md", "Visual summary"),
        ):
            if (reports / name).is_file():
                lines.append(f"- [{label}](reports/{name})")

    for exp_id in ctx.experiment_ids:
        base = ctx.experiment_output_dir(exp_id)
        rel_prefix = ""
        if ctx.config.multi_backend:
            rel_prefix = f"experiments/{exp_id}/"
            lines.extend(["", f"## Experiment: {exp_id}", ""])
        else:
            lines.extend(["", "## Tables, metrics, and reports", ""])

        index_path = base / "INDEX.md"
        if index_path.is_file():
            lines.append(f"- [{rel_prefix}INDEX.md]({rel_prefix}INDEX.md)")

        for subdir, label in (
            ("tables", "Tables"),
            ("metrics", "Metrics"),
            ("reports", "Reports"),
            ("figures", "Figures"),
            ("episodes", "Episodes"),
        ):
            sub_path = base / subdir if ctx.layout == "structured" else base / subdir
            if subdir == "tables" and ctx.layout == "legacy":
                if (base / "tables_descriptive.csv").is_file():
                    lines.append(f"- [tables_descriptive.csv](tables_descriptive.csv)")
                continue
            if subdir == "reports" and ctx.layout == "legacy":
                for name in ("report.md", "stopping_report.md"):
                    if (base / name).is_file():
                        lines.append(f"- [{name}]({name})")
                continue
            if sub_path.is_dir() and any(sub_path.iterdir()):
                lines.append(f"- [{rel_prefix}{subdir}/]({rel_prefix}{subdir}/) — {label}")

    lines.extend(
        [
            "",
            "## Logs",
            "",
            "Source of truth: `logs/experiments/{experiment_id}/`",
            "",
        ]
    )
    for exp_id in ctx.experiment_ids:
        lines.append(f"- `{exp_id}` → `logs/experiments/{exp_id}/`")

    path = root / "INDEX.md"
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path
