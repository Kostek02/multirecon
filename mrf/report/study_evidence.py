"""Assemble an evidence bundle from campaign results."""

from __future__ import annotations

import json
import shutil
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

_REPO_ROOT = Path(__file__).resolve().parents[2]

_HYPOTHESIS_CAMPAIGNS = {
    "H1": ["exp01_reconnaissance_foundations"],
    "H2": [
        c
        for c in (
            "exp02_heuristic_scan_tradeoff",
            "exp02_heuristic_budget_pressure",
            "exp02_heuristic_stopping_voi",
            "exp02_heuristic_false_positives",
            "exp02_heuristic_sparse_observation",
            "exp05_constructs_stopping_voi",
            "exp05_constructs_false_positives",
            "exp05_constructs_budget_pressure",
            "exp05_constructs_sparse_observation",
            "exp05_constructs_multi_objective",
            "exp05_constructs_information_dependency",
        )
    ],
    "H3": [
        c
        for c in (
            "exp03_tabular_small_office",
            "exp03_tabular_budget_pressure",
            "exp03_tabular_stopping_voi",
            "exp03_tabular_false_positives",
            "exp03_tabular_sparse_observation",
            "exp04_deep_tiny_office",
            "exp04_deep_small_office",
        )
    ],
    "H4": [
        "exp04_deep_encoder_iv_obs_v1",
        "exp04_deep_encoder_iv_obs_v2",
    ],
    "H5": ["exp05_constructs_stopping_voi", "exp02_heuristic_stopping_voi"],
    "H6": [
        "exp06_generalisation_holdout",
        "exp06_v2_generalisation_holdout",
    ],
    "H7": ["exp05_constructs_information_dependency"],
    "RQ5": [
        "exp07_enterprise_scale",
        "exp08_sim_to_real_small_office",
        "exp08_sim_to_real_tiny_office",
    ],
}


def build_chapter_evidence_map(campaign_ids: list[str]) -> str:
    """Map bundled campaigns to thesis chapter artefacts."""
    lines = [
        "# Chapter evidence map",
        "",
        "| Section | Content | Campaign artefacts |",
        "| ------- | ------- | ------------------ |",
        "| Methodology | Protocol, stats plan, instrument spec | methods_snippets.md, confirmatory_v2_0_0.yaml |",
        "| Framework design | Ladder, observation encoders, strategies | benchmark_ladder.md, encoder_iv campaigns |",
        "| Implementation | DQN, pipeline, logging | learner_iv campaigns, instrument_spec_v2.md |",
        "| Evaluation | Matrices, figures, verdicts | chapter_figures/, hypothesis_verdicts.md |",
        "| Discussion | Limitations, future work, sim-to-real | limitations.md, sim_to_real_report.md |",
        "",
        "## Bundled campaigns",
        "",
    ]
    for cid in campaign_ids:
        src = _REPO_ROOT / "results" / cid
        artefacts = []
        if (src / "research_brief.md").is_file():
            artefacts.append("research_brief")
        if (src / "reports" / "hypothesis_verdicts.md").is_file():
            artefacts.append("hypothesis_verdicts")
        if (src / "chapter_figures").is_dir():
            artefacts.append("chapter_figures")
        lines.append(f"- `{cid}`: {', '.join(artefacts) or 'summary only'}")
    lines.append("")
    return "\n".join(lines)


def build_hypothesis_verdicts(campaign_ids: list[str]) -> str:
    """Summarise preregistered H1-H5 against available campaign summaries."""
    lines = ["# Hypothesis verdicts (confirmatory v2)", ""]
    protocol = _read_text(_REPO_ROOT / "experiments/protocols/confirmatory_v2_0_0.yaml")
    lines.append("Protocol: `confirmatory_v2_0_0.yaml`")
    lines.append("")
    for hyp, camps in _HYPOTHESIS_CAMPAIGNS.items():
        lines.append(f"## {hyp}")
        matched = [c for c in camps if c in campaign_ids]
        if not matched:
            lines.append("- Status: **no evidence bundled**")
            lines.append("")
            continue
        for cid in matched:
            summary_path = _REPO_ROOT / "results" / cid / "campaign_summary.json"
            if not summary_path.is_file():
                summary_path = _REPO_ROOT / "results" / cid / "summary.json"
            if not summary_path.is_file():
                lines.append(f"- `{cid}`: no summary")
                continue
            summary = json.loads(summary_path.read_text(encoding="utf-8"))
            strategies = summary.get("strategies", {})
            crit = {s: d.get("coverage", {}).get("critical_mean") for s, d in strategies.items()}
            lines.append(f"- `{cid}` critical_coverage: {crit}")
        lines.append("")
    lines.append(
        "Human oracle is a **deterministic expert upper bound** (n=1 scripted path), "
        "not a sampled population."
    )
    lines.append("")
    return "\n".join(lines)


def _read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8") if path.is_file() else ""


def build_methods_snippets(campaign_ids: list[str]) -> str:
    instrument = _read_text(_REPO_ROOT / "docs/research/instrument_spec.md")
    protocol = _read_text(_REPO_ROOT / "experiments/protocols/confirmatory_v2_0_0.yaml")
    lines = [
        "# Methods snippets (structured bullets)",
        "",
        "## Instrument",
        "",
        instrument[:2000] + ("…" if len(instrument) > 2000 else ""),
        "",
        "## Protocol binding",
        "",
        "Confirmatory protocol: `experiments/protocols/confirmatory_v2_0_0.yaml`",
        "",
        protocol[:1500] + ("…" if len(protocol) > 1500 else ""),
        "",
        "## Campaign SHA citations",
        "",
    ]
    registry = _REPO_ROOT / "experiments/protocols/scenario_sha_registry.yaml"
    if registry.is_file():
        lines.append(f"- Scenario registry: `{registry.relative_to(_REPO_ROOT)}`")
    for cid in campaign_ids:
        repro = _REPO_ROOT / "results" / cid / "repro"
        if repro.is_dir():
            manifests = sorted(repro.glob("*_manifest.json"))
            if manifests:
                lines.append(f"- `{cid}`: `{manifests[0].relative_to(_REPO_ROOT)}`")
    lines.append("")
    return "\n".join(lines)


def build_limitations(campaign_ids: list[str]) -> str:
    lines = ["# Limitations (merged from campaign notes)", ""]
    for cid in campaign_ids:
        lab = _REPO_ROOT / "results" / cid / "lab_notes.md"
        if not lab.is_file():
            continue
        text = lab.read_text(encoding="utf-8")
        if "## Threats to validity" in text:
            section = text.split("## Threats to validity", 1)[1].split("##", 1)[0]
            lines.append(f"## {cid}")
            lines.append(section.strip())
            lines.append("")
    lines.extend([
        "## Global",
        "- Single-path scenarios dominate early campaigns; branching families required for H3.",
        "- Q-learning coarse observation aliasing limits sim-to-real transfer claims.",
        "- Holdout topology (Family E) not yet evaluated.",
        "",
    ])
    return "\n".join(lines)


def build_chapter_figure_register(campaign_ids: list[str]) -> str:
    """Map bundled campaign figures into chapter folders."""
    register_src = _read_text(_REPO_ROOT / "docs/research/figure_register.md")
    lines = [
        "# Chapter-mapped figure register (Cycle 1 bundle)",
        "",
        "Canonical register: `docs/research/figure_register.md`",
        "",
        register_src[:2500] + ("…" if len(register_src) > 2500 else ""),
        "",
        "## Campaign artefact index",
        "",
        "| Campaign | Section | Key figures |",
        "| -------- | ------- | ----------- |",
    ]
    chapter_map = {
        "e1_framework_validation_v2": ("Framework", "dashboard, coverage"),
        "e7_stopping_stochastic_v2": ("Evaluation", "steps_after_critical, belief_entropy"),
        "stopping_voi_stochastic_v2": ("Evaluation", "H5 centrepiece"),
        "e11_generalisation_v2": ("Evaluation", "train-vs-holdout"),
        "generalisation_holdout_v2": ("Evaluation", "H4 degradation"),
        "e13_sim_to_real_v2": ("Evaluation", "transfer_degradation, parity"),
        "sim_to_real_v2": ("Evaluation", "transfer_degradation, parity"),
        "e14_behavioural_comparison_v2": ("Evaluation", "behaviour_space_scatter"),
        "e10_deception_v2": ("Evaluation", "FP divergence"),
    }
    for cid in campaign_ids:
        ch, figs = chapter_map.get(cid, ("Evaluation", "campaign dashboard"))
        if cid.endswith("_matrix_v1"):
            ch, figs = "Framework", "construct ladder + effect forest"
        lines.append(f"| {cid} | {ch} | {figs} |")
    lines.append("")
    return "\n".join(lines)


def verify_repro_manifests(campaign_ids: list[str]) -> tuple[list[dict[str, Any]], list[str]]:
    """Return repro index entries and verification warnings."""
    index: list[dict[str, Any]] = []
    warnings: list[str] = []
    for cid in campaign_ids:
        repro = _REPO_ROOT / "results" / cid / "repro"
        if not repro.is_dir():
            warnings.append(f"{cid}: no repro/ directory")
            continue
        for m in sorted(repro.glob("*_manifest.json")):
            try:
                payload = json.loads(m.read_text(encoding="utf-8"))
                ok = bool(payload.get("experiment_id") or payload.get("campaign_id"))
                msg = "ok" if ok else "missing experiment_id/campaign_id"
            except json.JSONDecodeError as exc:
                ok, msg = False, str(exc)
            index.append({
                "campaign_id": cid,
                "manifest": str(m.relative_to(_REPO_ROOT)),
                "verified": ok,
                "message": msg,
            })
            if not ok:
                warnings.append(f"{cid}: {msg}")
    return index, warnings


def build_future_work() -> str:
    return "\n".join([
        "# Future work",
        "",
        "- Extend live sim-to-real to medium office and staged apex Docker profiles.",
        "- Independent human interactive sessions (3–5) on 2–3 scenarios for spread figure.",
        "- Function approximation RL beyond tabular Q-learning for L10–L11 scale.",
        "- Family D observation-noise ablations beyond current stochastic tier defaults.",
        "",
    ])


def build_discussion_prompts(campaign_ids: list[str]) -> str:
    lines = ["# Discussion prompts", ""]
    for cid in campaign_ids:
        guide = _REPO_ROOT / "docs/research/campaigns" / f"{cid.replace('_v1', '')}.md"
        alt = _REPO_ROOT / "docs/research/campaigns" / f"{cid}.md"
        path = guide if guide.is_file() else alt
        if path.is_file():
            lines.append(f"## {cid}")
            lines.append(_read_text(path)[:1500])
            lines.append("")
        brief = _REPO_ROOT / "results" / cid / "research_brief.md"
        if brief.is_file():
            lines.append(f"### Research brief excerpt — {cid}")
            lines.append(_read_text(brief)[:800])
            lines.append("")
    return "\n".join(lines)


def update_evidence_map_header(campaign_ids: list[str]) -> Path:
    path = _REPO_ROOT / "docs/research_log/evidence_map.md"
    header = [
        "<!-- AUTO-GENERATED HEADER — do not edit below this line manually -->",
        f"<!-- Updated: {datetime.now(timezone.utc).isoformat()} -->",
        "",
        "## Campaign index",
        "",
        "| Campaign | Hypothesis | Artefact |",
        "| -------- | ---------- | -------- |",
    ]
    for hyp, camps in _HYPOTHESIS_CAMPAIGNS.items():
        for cid in camps:
            if cid in campaign_ids:
                artefact = f"`results/{cid}/lab_notes.md`"
                header.append(f"| {cid} | {hyp} | {artefact} |")
    header.append("")
    header.append("<!-- END AUTO-GENERATED HEADER -->")
    header_text = "\n".join(header)

    if path.is_file():
        body = path.read_text(encoding="utf-8")
        if "<!-- AUTO-GENERATED HEADER" in body:
            rest = body.split("<!-- END AUTO-GENERATED HEADER -->", 1)[-1]
            path.write_text(header_text + rest, encoding="utf-8")
        else:
            path.write_text(header_text + "\n" + body, encoding="utf-8")
    else:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(header_text + "\n", encoding="utf-8")
    return path


def _resolve_figure_pack(campaign_id: str, dest: Path) -> bool:
    """Copy or build chapter figures for a campaign."""
    src = _REPO_ROOT / "results" / campaign_id
    if not src.is_dir():
        return False
    pack = src / "chapter_figures"
    if pack.is_dir():
        shutil.copytree(pack, dest / campaign_id)
        return True
    figs = src / "figures"
    if figs.is_dir() and any(figs.glob("*.png")):
        shutil.copytree(figs, dest / campaign_id / "figures")
        return True
    summary_path = src / "campaign_summary.json"
    if not summary_path.is_file():
        return False
    try:
        from mrf.evaluation.figures import build_figure_pack

        summary = json.loads(summary_path.read_text(encoding="utf-8"))
        exp_id = summary.get("experiment_id") or campaign_id
        scenario_id = None
        campaign_yaml = src / "campaign.yaml"
        if campaign_yaml.is_file():
            import yaml

            raw = yaml.safe_load(campaign_yaml.read_text(encoding="utf-8")) or {}
            scenario_id = (raw.get("campaign") or {}).get("scenario_id")
        build_figure_pack(
            exp_id,
            campaign_id=campaign_id,
            scenario_id=scenario_id,
            output_dir=dest / campaign_id,
        )
        return True
    except ImportError:
        return False


def assemble_dissertation_evidence(
    campaign_ids: list[str],
    *,
    output_dir: Path | str | None = None,
) -> Path:
    dest = Path(output_dir) if output_dir else _REPO_ROOT / "results" / "dissertation_bundle"
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True)

    (dest / "methods_snippets.md").write_text(build_methods_snippets(campaign_ids), encoding="utf-8")
    (dest / "limitations.md").write_text(build_limitations(campaign_ids), encoding="utf-8")
    (dest / "future_work.md").write_text(build_future_work(), encoding="utf-8")
    (dest / "discussion_prompts.md").write_text(build_discussion_prompts(campaign_ids), encoding="utf-8")
    (dest / "hypothesis_verdicts.md").write_text(build_hypothesis_verdicts(campaign_ids), encoding="utf-8")
    (dest / "chapter_evidence_map.md").write_text(
        build_chapter_evidence_map(campaign_ids), encoding="utf-8"
    )
    (dest / "chapter_figure_register.md").write_text(
        build_chapter_figure_register(campaign_ids), encoding="utf-8"
    )

    tables_dest = dest / "results_tables"
    figures_dest = dest / "results_figures"
    tables_dest.mkdir(exist_ok=True)
    figures_dest.mkdir(exist_ok=True)

    figures_copied = 0
    for cid in campaign_ids:
        src = _REPO_ROOT / "results" / cid
        if not src.is_dir():
            continue
        for name in ("research_brief.md", "lab_notes.md", "campaign_summary.json", "summary.json"):
            p = src / name
            if p.is_file():
                shutil.copy2(p, dest / f"{cid}_{name}")
        for name in ("summary.json", "campaign_summary.json"):
            p = src / name
            if p.is_file():
                shutil.copy2(p, tables_dest / f"{cid}_{name}")
        tables = src / "tables"
        if tables.is_dir():
            for f in tables.glob("*.csv"):
                shutil.copy2(f, tables_dest / f"{cid}_{f.name}")
        if _resolve_figure_pack(cid, figures_dest):
            figures_copied += 1
        reports = src / "reports"
        if reports.is_dir():
            topo = reports / "topology_diagram.md"
            if topo.is_file():
                dest_topo = figures_dest / cid / "topology"
                dest_topo.mkdir(parents=True, exist_ok=True)
                shutil.copy2(topo, dest_topo / "topology_diagram.md")

    if figures_copied == 0:
        (figures_dest / "README.md").write_text(
            "# No figures bundled\n\n"
            "Re-run campaigns with `outputs.figures: true` or include campaigns with "
            "`chapter_figures/` (e.g. stopping_voi_matrix_v1).\n",
            encoding="utf-8",
        )

    # Ladder-wide synthesis figure when multiple construct matrices present
    construct_summaries = {
        cid.replace("_matrix_v1", ""): _REPO_ROOT / "results" / cid / "summary.json"
        for cid in campaign_ids
        if cid.endswith("_matrix_v1") and (_REPO_ROOT / "results" / cid / "summary.json").is_file()
    }
    if len(construct_summaries) >= 2:
        try:
            from mrf.evaluation.plots import plot_ladder_synthesis

            plot_ladder_synthesis(
                construct_summaries,
                output_path=figures_dest / "ladder_synthesis.png",
            )
        except ImportError:
            pass

    repro_index, repro_warnings = verify_repro_manifests(campaign_ids)
    (dest / "repro_manifest_index.json").write_text(
        json.dumps(repro_index, indent=2) + "\n", encoding="utf-8"
    )
    if repro_warnings:
        (dest / "repro_verification_warnings.txt").write_text(
            "\n".join(repro_warnings) + "\n", encoding="utf-8"
        )
    update_evidence_map_header(campaign_ids)
    return dest
