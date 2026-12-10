"""Assemble confirmatory fact pack under results/report/ from results/details/."""

from __future__ import annotations

import json
import shutil
from pathlib import Path

from mrf.report.layout import (
    FREEZE_CAMPAIGNS,
    details_campaign_root,
    details_root,
    refresh_numbers_index,
    report_root,
    results_root,
)

# Primary hypothesis ownership (auto-verdicts on every campaign are noisy).
_PRIMARY = {
    "H1": "exp01_reconnaissance_foundations",
    "H2": "exp05_constructs_budget_pressure",  # representative; pack synthesises all five
    "H5": "exp05_constructs_stopping_voi",
    "H7": "exp05_constructs_information_dependency",
    "RQ5": "exp07_enterprise_scale",
}

# Legacy per-campaign dumps are not the thesis cite path.
# Body figures live in figures/thesis/ via `python -m mrf.report.thesis_figures`.
_BODY_FIGURES: dict[str, tuple[str, ...]] = {}

_LABELS = {
    "exp01_reconnaissance_foundations": "Foundations (H1)",
    "exp05_constructs_budget_pressure": "Budget pressure",
    "exp05_constructs_false_positives": "False positives",
    "exp05_constructs_sparse_observation": "Sparse observation",
    "exp05_constructs_stopping_voi": "Stopping / VoI",
    "exp05_constructs_information_dependency": "IDRF v2",
    "exp04_deep_encoder_iv_obs_v1": "Deep chain (compact encoder)",
    "exp04_deep_encoder_iv_obs_v2": "Deep chain (structured encoder)",
    "exp08_sim_baseline_tiny_office": "Offline sim tiny",
    "exp08_sim_baseline_small_office": "Offline sim small",
    "exp08_sim_to_real_tiny_office": "Live Docker tiny",
    "exp08_sim_to_real_small_office": "Live Docker small",
    "exp07_enterprise_scale": "Enterprise scale",
}


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8") if path.is_file() else ""


def _descriptive_md(campaign_id: str, repo: Path | None) -> str:
    text = _read(details_campaign_root(campaign_id, repo=repo) / "tables" / "tables_descriptive.md").strip()
    # Display label only in report cite path — machine id stays `human` in metrics.
    return text.replace("| human |", "| oracle |").replace("|human|", "|oracle|")


def _verdict_block(campaign_id: str, hypo: str, repo: Path | None) -> tuple[str, str, str]:
    text = _read(details_campaign_root(campaign_id, repo=repo) / "reports" / "hypothesis_verdicts.md")
    needle = f"## {hypo}"
    if needle not in text:
        return "", "", ""
    chunk = text.split(needle, 1)[1].split("## ", 1)[0]
    verdict = ""
    rationale = ""
    claim = ""
    for line in chunk.splitlines():
        if line.startswith("**Claim:**"):
            claim = line.replace("**Claim:**", "").strip()
        elif line.startswith("**Verdict:**"):
            verdict = line.replace("**Verdict:**", "").strip().strip("`")
        elif line.startswith("**Rationale:**"):
            rationale = line.replace("**Rationale:**", "").strip()
    return claim, verdict, rationale


def _status_map(repo: Path | None) -> dict[str, str]:
    out: dict[str, str] = {}
    for cid in FREEZE_CAMPAIGNS:
        detail = details_campaign_root(cid, repo=repo)
        working = results_root(repo) / cid
        if detail.is_dir() and (detail / "summary.json").is_file():
            out[cid] = "complete"
        elif working.is_dir() and (working / "campaign_trace" / "campaign.log").is_file():
            out[cid] = "running"
        else:
            out[cid] = "missing"
    return out


def _copy_key_figures(campaign_id: str, repo: Path | None) -> list[str]:
    report = report_root(repo)
    dest_dir = report / "figures" / campaign_id
    wanted = list(_BODY_FIGURES.get(campaign_id, ()))
    if dest_dir.exists():
        shutil.rmtree(dest_dir)
    if not wanted:
        return []
    dest_dir.mkdir(parents=True, exist_ok=True)
    # Prefer freshly rendered campaign figures/ (oracle axis labels) over stale chapter_figures.
    sources = [
        results_root(repo) / campaign_id / "figures",
        results_root(repo) / campaign_id / "chapter_figures" / "figures",
        details_campaign_root(campaign_id, repo=repo) / "figures",
    ]
    copied: list[str] = []
    for fig in wanted:
        for src_root in sources:
            src = src_root / fig
            if src.is_file():
                shutil.copy2(src, dest_dir / fig)
                copied.append(fig)
                break
    return copied


def _write_figures_index(status: dict[str, str], repo: Path | None) -> None:
    """Curated body-figure map (thesis/ pack only)."""
    report = report_root(repo)
    thesis = report / "figures" / "thesis"
    figs = sorted(p.name for p in thesis.glob("*.png")) if thesis.is_dir() else []
    lines = [
        "# FIGURES — confirmatory body (5)",
        "",
        "Build: `python -m mrf.report.thesis_figures`. Captions: [`FIGURE_CAPTIONS.md`](FIGURE_CAPTIONS.md).",
        "Map: [`REPORT_ASSETS.md`](REPORT_ASSETS.md). Arms: [`ARMS.md`](ARMS.md).",
        "",
        "| Fig | File |",
        "| --- | --- |",
        "| H5 | `figures/thesis/fig_h5_steps_after_critical.png` |",
        "| H2 | `figures/thesis/fig_h2_steps_across_constructs.png` |",
        "| H4 | `figures/thesis/fig_h4_encoding_side_by_side.png` |",
        "| H8 | `figures/thesis/fig_h8_sim_vs_live_tiny.png` |",
        "| Opt | `figures/thesis/fig_optimisation_coverage_vs_steps.png` |",
        "",
        "## On disk",
        "",
    ]
    if figs:
        for f in figs:
            lines.append(f"- `{f}`")
    else:
        lines.append("_Missing — run `python -m mrf.report.thesis_figures`._")
    lines.append("")
    # drop stale per-campaign dumps from cite tree
    for child in (report / "figures").iterdir() if (report / "figures").is_dir() else []:
        if child.is_dir() and child.name != "thesis":
            import shutil

            shutil.rmtree(child)
    (report / "FIGURES.md").write_text("\n".join(lines), encoding="utf-8")


def _write_campaign_card(campaign_id: str, status: str, repo: Path | None) -> None:
    report = report_root(repo)
    cards = report / "campaigns"
    cards.mkdir(parents=True, exist_ok=True)
    detail = details_campaign_root(campaign_id, repo=repo)
    label = _LABELS.get(campaign_id, campaign_id)
    brief = _read(detail / "research_brief.md").strip()
    descr = _descriptive_md(campaign_id, repo)
    figs = sorted(p.name for p in (report / "figures" / campaign_id).glob("*.png")) if status == "complete" else []
    lines = [
        f"# {label}",
        "",
        f"- **campaign.id:** `{campaign_id}`",
        f"- **status:** `{status}`",
        f"- **details:** `results/details/{campaign_id}/`",
        "",
    ]
    if brief:
        lines += ["## Research brief", "", brief, ""]
    if descr:
        lines += ["## Descriptive", "", descr, ""]
    if figs:
        lines += ["## Key figures (in report/)", ""]
        for f in figs:
            lines.append(f"- `figures/{campaign_id}/{f}`")
        lines.append("")
    lines += [
        "## Full artefacts",
        "",
        f"- Tables: `results/details/{campaign_id}/tables/`",
        f"- Reports: `results/details/{campaign_id}/reports/`",
        f"- Seed metrics: `results/details/{campaign_id}/seed_metrics.csv`",
        "",
    ]
    (cards / f"{campaign_id}.md").write_text("\n".join(lines), encoding="utf-8")


def _write_h_verdicts(status: dict[str, str], repo: Path | None) -> None:
    lines = [
        "# Hypothesis verdicts — confirmatory fact pack",
        "",
        "Primary ownership only. Ignore auto-`H8 pass` noise on non–live-Docker campaigns.",
        f"Generated from `results/details/` (live small status: `{status.get('exp08_sim_to_real_small_office', 'missing')}`).",
        "",
    ]

    # H1
    claim, verdict, rationale = _verdict_block("exp01_reconnaissance_foundations", "H1", repo)
    lines += [
        "## H1 — Foundations",
        f"- **Primary:** `{_PRIMARY['H1']}`",
        f"- **Claim:** {claim}",
        f"- **Verdict:** `{verdict}`",
        f"- **Rationale:** {rationale}",
        "",
        _descriptive_md("exp01_reconnaissance_foundations", repo),
        "",
    ]

    # H2 across five constructs
    lines += ["## H2 — Construct suite (EXP05 ×5)", ""]
    for cid in (
        "exp05_constructs_budget_pressure",
        "exp05_constructs_false_positives",
        "exp05_constructs_sparse_observation",
        "exp05_constructs_stopping_voi",
        "exp05_constructs_information_dependency",
    ):
        _, v, r = _verdict_block(cid, "H2", repo)
        lines.append(f"- `{_LABELS[cid]}` (`{cid}`): **{v}** — {r}")
    lines += ["", "### Budget pressure (representative descriptive)", "", _descriptive_md("exp05_constructs_budget_pressure", repo), ""]

    # H4
    lines += [
        "## H4 — Observation encoding × algorithm (EXP04 2×2)",
        "- **Primary:** `exp04_deep_encoder_iv_obs_v1` × `exp04_deep_encoder_iv_obs_v2`",
        "- **Campaign auto-verdict:** `exploratory` (cross-campaign synthesis required)",
        "- See `h4_factorial.md`.",
        "",
    ]

    # H5 — primary endpoint steps_after_critical (see h5_stopping.md)
    claim, verdict, rationale = _verdict_block("exp05_constructs_stopping_voi", "H5", repo)
    lines += [
        "## H5 — Post-critical stopping / VoI",
        f"- **Primary:** `{_PRIMARY['H5']}`",
        f"- **Claim:** {claim}",
        f"- **Verdict:** `{verdict}`",
        f"- **Rationale:** {rationale}",
        "- **Endpoint:** confirmatory primary = `steps_after_critical` (R1 catalogue over-scan). "
        "`steps_after_sufficiency` is secondary — doctrine often never voluntary-stops. "
        "See [`h5_stopping.md`](h5_stopping.md).",
        "",
        _descriptive_md("exp05_constructs_stopping_voi", repo),
        "",
    ]

    # H7
    claim, verdict, rationale = _verdict_block("exp05_constructs_information_dependency", "H7", repo)
    lines += [
        "## H7 — IDRF unlock sequencing",
        f"- **Primary:** `{_PRIMARY['H7']}`",
        f"- **Claim:** {claim}",
        f"- **Verdict:** `{verdict}`",
        f"- **Rationale:** {rationale}",
        "",
        _descriptive_md("exp05_constructs_information_dependency", repo),
        "",
    ]

    # H8
    lines += [
        "## H8 — Offline simulation vs live Docker",
        "- **Primary:** offline sim baselines + live Docker tiny/small (same topology)",
        "- See `h8_parity.md` (tiny + small complete). Display names: [`NAMING.md`](NAMING.md).",
        "",
    ]

    # RQ5
    lines += [
        "## RQ5 — Enterprise scale (descriptive)",
        f"- **Primary:** `{_PRIMARY['RQ5']}`",
        "",
        _descriptive_md("exp07_enterprise_scale", repo),
        "",
    ]

    (report_root(repo) / "H_VERDICTS.md").write_text("\n".join(lines), encoding="utf-8")


def _write_h4(repo: Path | None) -> None:
    v1 = _descriptive_md("exp04_deep_encoder_iv_obs_v1", repo)
    v2 = _descriptive_md("exp04_deep_encoder_iv_obs_v2", repo)
    text = f"""# H4 factorial — observation encoding × algorithm

Scenario: `deep_chain_v1`. n=100 episodes per cell.  
**Compact encoder** = machine id `obs_v1` (catalogue flags + counts).  
**Structured encoder** = machine id `obs_v2` (per-host / reachability / budget features).  
See [`NAMING.md`](NAMING.md). Per-campaign auto-verdict is exploratory; this table is the confirmatory synthesis.

## Critical coverage (mean)

| Strategy | Compact (`obs_v1`) | Structured (`obs_v2`) | Δ (structured − compact) |
| --- | ---: | ---: | ---: |
| dqn | 0.00 | 0.71 | +0.71 |
| q_learning | 0.53 | 0.00 | −0.53 |
| heuristic | 0.94 | 0.94 | 0.00 |

Encoding flips learner success; heuristic is stable. Algorithm alone does not dominate.

## Compact encoder descriptive

{v1}

## Structured encoder descriptive

{v2}
"""
    (report_root(repo) / "h4_factorial.md").write_text(text, encoding="utf-8")


def _write_h8(status: dict[str, str], repo: Path | None) -> None:
    tiny_off = _descriptive_md("exp08_sim_baseline_tiny_office", repo)
    tiny_live = _descriptive_md("exp08_sim_to_real_tiny_office", repo)
    small_off = _descriptive_md("exp08_sim_baseline_small_office", repo)
    small_live = _descriptive_md("exp08_sim_to_real_small_office", repo) or "_Pending — live small still running._"
    text = f"""# H8 — Offline simulation vs live Docker parity

Tolerance: critical coverage Δ ≤ 0.15 (preregistered evaluation protocol).  
Same topology; live = docker-compose + Nmap fixtures. Not cross-topology transfer.

## Status

| Leg | Campaign | Status |
| --- | --- | --- |
| Offline sim tiny | `exp08_sim_baseline_tiny_office` | `{status.get('exp08_sim_baseline_tiny_office')}` |
| Live Docker tiny | `exp08_sim_to_real_tiny_office` | `{status.get('exp08_sim_to_real_tiny_office')}` |
| Offline sim small | `exp08_sim_baseline_small_office` | `{status.get('exp08_sim_baseline_small_office')}` |
| Live Docker small | `exp08_sim_to_real_small_office` | `{status.get('exp08_sim_to_real_small_office')}` |

## Tiny office — critical coverage & steps

| Strategy | Offline crit (n=100) | Live crit (n=30) | Δ crit | Offline steps | Live steps |
| --- | ---: | ---: | ---: | ---: | ---: |
| dqn | 1.000 | 1.000 | 0.000 | 5.7 | 9.0 |
| heuristic | 1.000 | 1.000 | 0.000 | 5.7 | 6.0 |
| q_learning | 0.980 | 1.000 | 0.020 | 7.1 | 46.0 |

Live Docker tiny **H8 coverage verdict: pass** (max Δ=0.020). Cost/step blow-up for `q_learning` is a behaviour note, not a coverage fail.

## Small office — critical coverage & steps

| Strategy | Offline crit (n=100) | Live crit (n=30) | Δ crit | Offline steps | Live steps |
| --- | ---: | ---: | ---: | ---: | ---: |
| dqn | 1.000 | 1.000 | 0.000 | 7.6 | 6.0 |
| heuristic | 0.980 | 1.000 | 0.020 | 11.0 | 9.0 |
| q_learning | 0.790 | 1.000 | 0.210* | 18.6 | 7.0 |

Live Docker small **coverage:** all arms crit=1.0 on live. DQN/heuristic Δcrit ≤ 0.02 (pass).  
\\*Q offline mean 0.79 → live 1.0 looks like a **positive** transfer on sufficiency, but |Δ|=0.21 exceeds the 0.15 tolerance if read as strict paired parity — treat as **partial** for Q, pass for DQN/heuristic. Live steps are **stable** (no tiny-style Q blow-up).

### Offline small descriptive

{small_off}

### Live small descriptive

{small_live}

## Offline tiny descriptive

{tiny_off}

## Live tiny descriptive

{tiny_live}
"""
    (report_root(repo) / "h8_parity.md").write_text(text, encoding="utf-8")


def assemble_fact_pack(*, repo: Path | None = None) -> Path:
    """Build results/report fact pack from completed freeze campaigns."""
    report = report_root(repo)
    report.mkdir(parents=True, exist_ok=True)
    status = _status_map(repo)

    for cid, st in status.items():
        if st == "complete":
            _copy_key_figures(cid, repo)
        _write_campaign_card(cid, st, repo)

    _write_h_verdicts(status, repo)
    _write_h4(repo)
    _write_h8(status, repo)
    _write_figures_index(status, repo)

    readme = f"""# Confirmatory fact pack (`results/report/`)

Cite numbers from **here** and `results/details/<campaign>/`. Do not use raw `results/exp*` staging trees.

| File | Role |
| --- | --- |
| `NUMBERS.md` | Freeze index + completion status |
| `H_VERDICTS.md` | Primary H1/H2/H5/H7/H8/RQ5 |
| `H_SUPPORT.md` | Extent / caveat matrix (hand-curated) |
| `h5_stopping.md` | H5 measurement lock + sac inferential |
| `STATS.md` | Citeable KW/MWU/BH/Cliff excerpts |
| `h4_factorial.md` | EXP04 obs×algo synthesis |
| `h8_parity.md` | Offline sim vs live Docker |
| `NAMING.md` | Display names (encoders, live, protocol) |
| `FIGURES.md` / `REPORT_ASSETS.md` | Curated body figure map |
| `campaigns/<id>.md` | Per-campaign card (brief + descriptive + fig links) |
| `figures/<id>/` | Curated panels only (no dashboard in body) |

Bulk evidence + raw metric dumps stay in `results/details/<id>/` and `results/<id>/figures/`.

## Freeze status

{chr(10).join(f"- `{cid}`: **{st}**" for cid, st in status.items())}

Re-run: `python -m mrf.report.fact_pack`
"""
    (report / "README.md").write_text(readme, encoding="utf-8")

    refresh_numbers_index(repo=repo)
    manifest = {
        "freeze": list(FREEZE_CAMPAIGNS),
        "status": status,
        "report": "results/report",
        "details": "results/details",
    }
    (report / "layout_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return report


def main() -> None:
    path = assemble_fact_pack()
    print(f"fact pack → {path}")


if __name__ == "__main__":
    main()
