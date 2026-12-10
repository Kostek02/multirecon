"""Canonical Phase-1 export layout: results/report/ and results/details/<campaign>/."""

from __future__ import annotations

import json
import shutil
from pathlib import Path

_REPO_ROOT = Path(__file__).resolve().parents[2]

# Confirmatory freeze campaign.ids (CONFIRMATORY_FREEZE.md / NAMES.md).
FREEZE_CAMPAIGNS: tuple[str, ...] = (
    "exp01_reconnaissance_foundations",
    "exp05_constructs_budget_pressure",
    "exp05_constructs_false_positives",
    "exp05_constructs_sparse_observation",
    "exp05_constructs_stopping_voi",
    "exp05_constructs_information_dependency",
    "exp04_deep_encoder_iv_obs_v1",
    "exp04_deep_encoder_iv_obs_v2",
    "exp08_sim_baseline_tiny_office",
    "exp08_sim_baseline_small_office",
    "exp08_sim_to_real_tiny_office",
    "exp08_sim_to_real_small_office",
    "exp07_enterprise_scale",
)


def results_root(repo: Path | None = None) -> Path:
    return (repo or _REPO_ROOT) / "results"


def report_root(repo: Path | None = None) -> Path:
    """Figures + key tables the thesis fact pack reads."""
    return results_root(repo) / "report"


def details_root(repo: Path | None = None) -> Path:
    return results_root(repo) / "details"


def details_campaign_root(campaign_id: str, repo: Path | None = None) -> Path:
    """Per-campaign seed rows, inferential tables, events, scans."""
    return details_root(repo) / campaign_id


_DETAIL_FILES = (
    "campaign_summary.json",
    "summary.json",
    "README.md",
    "INDEX.md",
    "research_brief.md",
    "seed_metrics.csv",
)

_DETAIL_DIRS = (
    "tables",
    "reports",
    "repro",
    "episodes",
    "metrics",
    "scans",
    "figures",
)


def promote_campaign_to_layout(campaign_dir: Path, *, repo: Path | None = None) -> Path:
    """Copy a finished campaign into results/details/<id>/ and refresh results/report/NUMBERS.md."""
    campaign_id = campaign_dir.name
    dest = details_campaign_root(campaign_id, repo=repo)
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True)

    for name in _DETAIL_FILES:
        src = campaign_dir / name
        if src.is_file():
            shutil.copy2(src, dest / name)

    for name in _DETAIL_DIRS:
        src = campaign_dir / name
        if src.is_dir():
            shutil.copytree(src, dest / name)

    # Prefer seed_metrics from tables/ if top-level missing; else build from episodes.
    if not (dest / "seed_metrics.csv").is_file():
        alt = campaign_dir / "tables" / "seed_metrics.csv"
        if alt.is_file():
            shutil.copy2(alt, dest / "seed_metrics.csv")
        else:
            from mrf.evaluation.metrics import ensure_seed_metrics_csv

            ensure_seed_metrics_csv(campaign_dir)
            for candidate in (
                campaign_dir / "seed_metrics.csv",
                campaign_dir / "tables" / "seed_metrics.csv",
            ):
                if candidate.is_file():
                    shutil.copy2(candidate, dest / "seed_metrics.csv")
                    break

    refresh_numbers_index(repo=repo)
    # Keep synthesis docs in sync when a freeze campaign lands.
    if campaign_id in FREEZE_CAMPAIGNS:
        try:
            from mrf.report.fact_pack import assemble_fact_pack

            assemble_fact_pack(repo=repo)
        except Exception:
            pass
    return dest


def refresh_numbers_index(*, repo: Path | None = None) -> Path:
    report = report_root(repo)
    report.mkdir(parents=True, exist_ok=True)
    details = details_root(repo)
    present = {p.name for p in details.iterdir() if p.is_dir()} if details.is_dir() else set()
    results = results_root(repo)

    def _status(cid: str) -> str:
        if cid in present and (details / cid / "summary.json").is_file():
            return "complete"
        working = results / cid
        if working.is_dir() and (working / "campaign_trace" / "campaign.log").is_file():
            return "running"
        return "missing"

    lines = [
        "# NUMBERS — confirmatory fact pack index",
        "",
        "Cite numbers from `results/report/` and freeze paths listed here.",
        "Per-campaign bulk: `results/details/<campaign>/`. Synthesis: `H_VERDICTS.md`, `h4_factorial.md`, `h8_parity.md`.",
        "",
        "## Freeze campaigns",
        "",
        "| Label path | Status | Details | Card |",
        "| --- | --- | --- | --- |",
    ]
    for cid in FREEZE_CAMPAIGNS:
        st = _status(cid)
        detail_link = f"`results/details/{cid}/`" if cid in present else "—"
        card = f"`campaigns/{cid}.md`" if (report / "campaigns" / f"{cid}.md").is_file() else "—"
        lines.append(f"| `{cid}` | **{st}** | {detail_link} | {card} |")

    extras = sorted(present - set(FREEZE_CAMPAIGNS))
    if extras:
        lines += ["", "## Other details (not in confirmatory freeze)", ""]
        for cid in extras:
            lines.append(f"- `{cid}` → `results/details/{cid}/`")
    lines.append("")

    path = report / "NUMBERS.md"
    path.write_text("\n".join(lines), encoding="utf-8")

    # Preserve richer manifest if fact_pack already wrote one; else minimal.
    manifest_path = report / "layout_manifest.json"
    payload = {
        "freeze": list(FREEZE_CAMPAIGNS),
        "status": {cid: _status(cid) for cid in FREEZE_CAMPAIGNS},
        "other_details": extras,
        "report": "results/report",
        "details": "results/details",
    }
    if manifest_path.is_file():
        try:
            existing = json.loads(manifest_path.read_text(encoding="utf-8"))
            if isinstance(existing, dict) and "status" in existing:
                payload = {**existing, **payload}
        except json.JSONDecodeError:
            pass
    manifest_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    return path
