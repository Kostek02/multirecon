"""Copy a campaign's key artefacts into one export folder."""

from __future__ import annotations

import json
import shutil
from pathlib import Path

_REPO_ROOT = Path(__file__).resolve().parents[2]


def export_dissertation_bundle(
    campaign_id: str,
    *,
    output_dir: Path | str | None = None,
    publication_figures: bool = True,
) -> Path:
    """Copy research brief, tables, key figures, and repro manifest into one folder."""
    src = _REPO_ROOT / "results" / campaign_id
    if not src.is_dir():
        raise FileNotFoundError(f"Campaign not found: {src}")

    from mrf.report.layout import details_campaign_root, promote_campaign_to_layout

    dest = Path(output_dir) if output_dir else details_campaign_root(campaign_id)
    using_layout_dest = output_dir is None
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True)

    for name in ("research_brief.md", "README.md", "INDEX.md", "campaign_summary.json"):
        path = src / name
        if path.is_file():
            shutil.copy2(path, dest / name)

    for sub in ("reports", "tables"):
        s = src / sub
        if s.is_dir():
            shutil.copytree(s, dest / sub)

    repro_src = src / "repro"
    if repro_src.is_dir():
        shutil.copytree(repro_src, dest / "repro")

    # Regenerate figures if experiment id known
    summary_path = src / "campaign_summary.json"
    if publication_figures and summary_path.is_file():
        try:
            from mrf.evaluation.plots import generate_figures

            summary = json.loads(summary_path.read_text(encoding="utf-8"))
            exp_id = summary.get("experiment_id") or campaign_id
            fig_dest = dest / "figures"
            fig_dest.mkdir(exist_ok=True)
            generate_figures(exp_id, output_dir=fig_dest, publication=True)
        except ImportError:
            fig_src = src / "figures"
            if fig_src.is_dir():
                shutil.copytree(fig_src, dest / "figures")
    else:
        fig_src = src / "figures"
        if fig_src.is_dir():
            shutil.copytree(fig_src, dest / "figures")

    manifest = {
        "campaign_id": campaign_id,
        "source": str(src),
        "export_root": str(dest),
        "contents": sorted(p.name for p in dest.iterdir()),
    }
    (dest / "export_manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n", encoding="utf-8"
    )
    readme = dest / "EXPORT_README.md"
    readme.write_text(
        f"# Dissertation export — {campaign_id}\n\n"
        "Lives under `results/details/<campaign>/`. Fact pack index: `results/report/NUMBERS.md`.\n"
        "Edit figures only for layout — do not change metrics.\n\n"
        "- `research_brief.md` — start here\n"
        "- `tables/` — descriptive and inferential tables\n"
        "- `figures/` — publication DPI when regenerated\n"
        "- `reports/` — oracle path, stopping analysis\n"
        "- `repro/` — reproducibility manifests\n",
        encoding="utf-8",
    )
    # Default dest is already results/details/<id>. Refresh NUMBERS.md; if the
    # caller chose a custom path, still promote a layout copy from the campaign.
    if using_layout_dest:
        from mrf.report.layout import refresh_numbers_index

        refresh_numbers_index()
    else:
        promote_campaign_to_layout(src)
    return dest
