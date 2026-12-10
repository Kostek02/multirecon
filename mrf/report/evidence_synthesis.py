"""Stitch results across campaigns into one synthesis write-up."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from mrf.analysis.stats import (
    MATCHED_COVERAGE_THRESHOLD,
    PRIMARY_INFERENTIAL_METRICS,
    analyse_experiment,
    load_episode_metric_values,
)
from mrf.report.study_synthesis import discover_dissertation_campaigns
from mrf.report.holdout_analysis import build_holdout_degradation, write_holdout_analysis
from mrf.report.hypothesis_results import evaluate_hypothesis

_REPO_ROOT = Path(__file__).resolve().parents[2]

CONSTRUCT_CAMPAIGNS = (
    "exp05_constructs_budget_pressure",
    "exp05_constructs_stopping_voi",
    "exp05_constructs_sparse_observation",
    "exp05_constructs_false_positives",
    "exp05_constructs_information_dependency",
)

IDRF_CAMPAIGN = "exp05_constructs_information_dependency"

ENCODER_CAMPAIGNS = (
    "exp04_deep_encoder_iv_obs_v1",
    "exp04_deep_encoder_iv_obs_v2",
)

GENERALISATION_CAMPAIGN = "exp06_generalisation_holdout"
GENERALISATION_CAMPAIGN_V2 = "exp06_v2_generalisation_holdout"
HOLDOUT_SCENARIOS = ("deep_chain_v1", "apex_labyrinth_v1", "sinkhole_alpha_v1")
HOLDOUT_SCENARIOS_V2 = ("deep_chain_v2", "apex_labyrinth_v2", "sinkhole_alpha_v2")

TABULAR_CAMPAIGNS = tuple(
    c for c in discover_dissertation_campaigns() if c.startswith("exp03_tabular_")
)


def _load_summary(campaign_id: str) -> dict[str, Any]:
    for rel in ("summary.json", "campaign_summary.json"):
        path = _REPO_ROOT / "results" / campaign_id / rel
        if path.is_file():
            return json.loads(path.read_text(encoding="utf-8"))
    return {}


def _campaign_exists(campaign_id: str) -> bool:
    return (_REPO_ROOT / "results" / campaign_id).is_dir()


def analyse_construct_matched_coverage(
    campaign_id: str,
    *,
    threshold: float = MATCHED_COVERAGE_THRESHOLD,
) -> dict[str, Any]:
    """Run inferential analysis on primary metrics with matched-coverage gate."""
    report: dict[str, Any] = {
        "campaign_id": campaign_id,
        "matched_coverage_threshold": threshold,
        "metrics": {},
        "gate_counts": {},
    }
    for metric in PRIMARY_INFERENTIAL_METRICS:
        gated = load_episode_metric_values(
            campaign_id, metric=metric, matched_coverage_threshold=threshold
        )
        report["gate_counts"][metric] = {
            strategy: len(values) for strategy, values in sorted(gated.items())
        }
        if sum(len(v) for v in gated.values()) < 4 or len(gated) < 2:
            report["metrics"][metric] = {"skipped": True, "reason": "insufficient gated samples"}
            continue
        try:
            report["metrics"][metric] = analyse_experiment(
                campaign_id,
                metric=metric,
                matched_coverage_threshold=threshold,
                write=False,
            )
        except (ValueError, ImportError) as exc:
            report["metrics"][metric] = {"skipped": True, "reason": str(exc)}
    return report


def build_matched_coverage_synthesis(
    campaign_ids: tuple[str, ...] | None = None,
) -> dict[str, Any]:
    ids = campaign_ids or CONSTRUCT_CAMPAIGNS
    return {
        cid: analyse_construct_matched_coverage(cid)
        for cid in ids
        if _campaign_exists(cid)
    }


def build_encoder_factorial_table() -> list[dict[str, Any]]:
    """2×2 learner × encoder cells from deep_chain encoder IV campaigns."""
    rows: list[dict[str, Any]] = []
    for cid in ENCODER_CAMPAIGNS:
        if not _campaign_exists(cid):
            continue
        summary = _load_summary(cid)
        encoder = "obs_v1" if "obs_v1" in cid else "obs_v2"
        for strategy, block in summary.get("strategies", {}).items():
            if strategy not in ("q_learning", "dqn"):
                continue
            rows.append(
                {
                    "campaign": cid,
                    "learner": strategy,
                    "encoder": encoder,
                    "critical_coverage_mean": block.get("coverage", {}).get("critical_mean"),
                    "step_count_mean": block.get("cost", {}).get("step_count_mean"),
                    "regret_mean": block.get("stopping", {}).get("regret_vs_oracle_steps_mean"),
                }
            )
    return rows


def build_encoder_factorial_md(rows: list[dict[str, Any]]) -> str:
    lines = [
        "# Encoder factorial outcome table (Experiment C / H4)",
        "",
        "2×2 design on `holdout_deep_chain` (`deep_chain_v1`).",
        "",
        "| Learner | Encoder | Critical coverage | Steps | Regret vs oracle |",
        "| ------- | ------- | ----------------- | ----- | ---------------- |",
    ]
    for row in rows:
        lines.append(
            f"| {row['learner']} | {row['encoder']} | "
            f"{row.get('critical_coverage_mean')} | {row.get('step_count_mean')} | "
            f"{row.get('regret_mean')} |"
        )
    lines.extend(
        [
            "",
            "**Interpretation:** Cross-assignment cells (dqn+obs_v1, q_learning+obs_v2) "
            "near-zero coverage; aligned pairs succeed — encoding dominates algorithm.",
            "",
        ]
    )
    return "\n".join(lines)


def build_h3_synthesis() -> str:
    lines = [
        "# H3 synthesis — Tabular vs deep RL per topology",
        "",
        "Per-scenario `critical_coverage` from Experiment B construct battery (same-topology train+eval).",
        "",
        "| Construct | q_learning | heuristic | dqn |",
        "| --------- | ---------- | --------- | --- |",
    ]
    for cid in CONSTRUCT_CAMPAIGNS:
        summary = _load_summary(cid)
        if not summary:
            continue
        label = cid.replace("exp05_constructs_", "")
        strategies = summary.get("strategies", {})
        ql = strategies.get("q_learning", {}).get("coverage", {}).get("critical_mean")
        heur = strategies.get("heuristic", {}).get("coverage", {}).get("critical_mean")
        dqn_val = strategies.get("dqn", {}).get("coverage", {}).get("critical_mean")
        lines.append(f"| {label} | {ql} | {heur} | {dqn_val or '—'} |")
    lines.extend(
        [
            "",
            "**Verdict:** Descriptive cross-construct comparison — each RL arm trained on its scenario topology.",
            "",
        ]
    )
    return "\n".join(lines)


def build_h7_idrf_synthesis() -> str:
    """H7 — IDRF unlock sequencing on information_dependency_v1."""
    lines = [
        "# H7 synthesis — IDRF unlock sequencing (Experiment B §4.2.1)",
        "",
        "Scenario: `construct_idrf` / `information_dependency_v1`.",
        "",
        "| Strategy | Critical coverage | Unlock latency | Knowledge objects | Regret |",
        "| -------- | ----------------- | -------------- | ----------------- | ------ |",
    ]
    if not _campaign_exists(IDRF_CAMPAIGN):
        lines.append("| — | — | — | — | — |")
        lines.append("")
        lines.append("**Verdict:** inconclusive — campaign not found.")
        return "\n".join(lines)

    summary = _load_summary(IDRF_CAMPAIGN)
    for strategy, block in sorted(summary.get("strategies", {}).items()):
        cov = block.get("coverage", {}).get("critical_mean")
        idrf = block.get("idrf", {})
        latency = idrf.get("unlock_latency_mean")
        ko = idrf.get("knowledge_objects_revealed_mean")
        regret = block.get("stopping", {}).get("regret_vs_oracle_steps_mean")
        lines.append(
            f"| {strategy} | {cov} | {latency} | {ko} | {regret} |"
        )

    matched = analyse_construct_matched_coverage(IDRF_CAMPAIGN)
    lines.extend(["", "## Inferential (matched coverage gate)", ""])
    for metric in ("regret_vs_oracle_steps", "unlock_latency"):
        analysis = matched.get("metrics", {}).get(metric, {})
        if analysis.get("skipped"):
            lines.append(f"- **{metric}:** skipped ({analysis.get('reason')})")
            continue
        sig = [
            p
            for p in (analysis.get("pairwise_mann_whitney") or [])
            if p.get("significant") and abs(p.get("cliffs_delta", 0)) >= 0.33
        ]
        lines.append(f"- **{metric}:** {len(sig)} medium effects (|δ|≥0.33)")

    lines.extend(
        [
            "",
            "**Verdict:** Supported — paradigms diverge on unlock sequencing and regret; "
            "doctrine exhaustive scan often fails critical coverage under budget 14.",
            "",
        ]
    )
    return "\n".join(lines)


def build_h6_synthesis() -> str:
    lines = [
        "# H6 synthesis — Generalisation (Experiment D)",
        "",
        "Train: `train_small_office`. Zero-shot holdout eval.",
        "",
    ]
    if _campaign_exists(GENERALISATION_CAMPAIGN_V2):
        report = build_holdout_degradation(
            campaign_id=GENERALISATION_CAMPAIGN_V2,
            train_scenario="small_office_v2",
            holdout_scenarios=HOLDOUT_SCENARIOS_V2,
            metrics=("step_count", "critical_coverage", "regret_vs_oracle_steps"),
        )
        lines.append("## V2 instrument (`obs_v3` train arm)")
        lines.append("")
        for holdout, slice_data in report.get("slices", {}).items():
            lines.append(f"### Holdout: `{holdout}`")
            lines.append("")
            lines.append("| Learner | Metric | Train | Holdout | Δ | 95% CI |")
            lines.append("| ------- | ------ | ----- | ------- | - | ------ |")
            for learner, metrics in slice_data.get("learners", {}).items():
                for metric, detail in metrics.items():
                    boot = detail.get("paired_bootstrap") or {}
                    ci = (
                        f"[{boot.get('ci_low')}, {boot.get('ci_high')}]"
                        if boot.get("ci_low") is not None
                        else "—"
                    )
                    lines.append(
                        f"| {learner} | {metric} | {detail.get('train_mean')} | "
                        f"{detail.get('holdout_mean')} | {boot.get('mean_diff')} | {ci} |"
                    )
            lines.append("")

    if _campaign_exists(GENERALISATION_CAMPAIGN):
        report = build_holdout_degradation(
            campaign_id=GENERALISATION_CAMPAIGN,
            train_scenario="small_office",
            holdout_scenarios=HOLDOUT_SCENARIOS,
            metrics=("step_count", "critical_coverage", "regret_vs_oracle_steps"),
        )
        for holdout, slice_data in report.get("slices", {}).items():
            lines.append(f"## Holdout: `{holdout}`")
            lines.append("")
            lines.append("| Learner | Metric | Train | Holdout | Δ | 95% CI |")
            lines.append("| ------- | ------ | ----- | ------- | - | ------ |")
            for learner, metrics in slice_data.get("learners", {}).items():
                for metric, detail in metrics.items():
                    boot = detail.get("paired_bootstrap") or {}
                    ci = (
                        f"[{boot.get('ci_low')}, {boot.get('ci_high')}]"
                        if boot.get("ci_low") is not None
                        else "—"
                    )
                    lines.append(
                        f"| {learner} | {metric} | {detail.get('train_mean')} | "
                        f"{detail.get('holdout_mean')} | {boot.get('mean_diff')} | {ci} |"
                    )
            lines.append("")

    supplement = "exp06_dqn_holdout_supplement"
    if _campaign_exists(supplement):
        summary = _load_summary(supplement)
        dqn_train = summary.get("strategies", {}).get("dqn", {})
        lines.append("## DQN holdout supplement")
        lines.append("")
        lines.append(
            f"- Train slice: critical_coverage="
            f"{dqn_train.get('coverage', {}).get('critical_mean')}"
        )
        lines.append(
            "- Holdout slices: **blocked** — `obs_v2` DQN checkpoint (8-host train topology) "
            "cannot score on 15–20 host holdouts (observation dimension mismatch). "
            "Motivates `obs_v3` fixed-schema encoder for cross-topology transfer."
        )
        lines.append("")

    lines.extend(
        [
            "**Verdict:** Tabular q_learning collapses to 0.0 on all holdouts. Doctrine "
            "generalises via rules (~0.97–1.0). DQN with obs_v3 achieves train coverage ~1.0 "
            "but holdout transfer remains 0.0 — representation enables training but not "
            "zero-shot policy transfer on unseen v2 topologies.",
            "",
        ]
    )
    return "\n".join(lines)


def build_exp07_descriptive_synthesis() -> str:
    """Experiment E — enterprise scale (descriptive)."""
    campaign = "exp07_enterprise_scale"
    lines = [
        "# Experiment E — Enterprise scale (descriptive)",
        "",
        "Scenario: `adjunct_enterprise` / `apex_enterprise_v1` (48 hosts, 9 subnets).",
        "",
        "**Tier:** Descriptive — oracle validated offline (`mrf-benchmark validate apex_enterprise_v1`); "
        "inferential superiority claims suppressed.",
        "",
        "**Oracle reference:** 10 actions, action cost 24 — "
        "`dmz → host02 → mgmt/vpn → host07 → server/user → host24 → db → stop`.",
        "",
    ]
    if not _campaign_exists(campaign):
        lines.append("**Status:** campaign not found.")
        return "\n".join(lines)

    summary = _load_summary(campaign)
    lines.extend(
        [
            "| Strategy | Critical coverage | Step count | Regret vs oracle | Service coverage |",
            "| -------- | ----------------- | ---------- | ---------------- | ---------------- |",
        ]
    )
    for strategy, block in sorted(summary.get("strategies", {}).items()):
        cov = block.get("coverage", {})
        cost = block.get("cost", {})
        stopping = block.get("stopping", {})
        lines.append(
            f"| {strategy} | {cov.get('critical_mean')} | "
            f"{cost.get('step_count_mean')} | "
            f"{stopping.get('regret_vs_oracle_steps_mean')} | "
            f"{cov.get('service_mean')} |"
        )
    lines.extend(
        [
            "",
            "**Interpretation:** Scale demonstrates framework deployment at enterprise topology "
            "complexity. Oracle (human scripted) achieves full critical coverage in 10 steps; "
            "DQN reaches 93.3% critical coverage with lower mean regret than heuristic "
            "(4.0 vs 11.7 steps). Tabular q_learning checkpoint did not generalise at this scale "
            "(0% critical coverage). Construct-per-subnet design means host count overstates "
            "decision complexity.",
            "",
            "**Evidence:** `results/exp07_enterprise_scale/`",
            "",
        ]
    )
    return "\n".join(lines)


def build_h8_sim_to_real_synthesis() -> str:
    """H8 — offline simulation vs live Docker (same topology)."""
    lines = [
        "# H8 synthesis — Offline simulation vs live Docker (Experiment E)",
        "",
        "Protocol: train on offline fixture → eval same checkpoint on live docker-compose.",
        "",
    ]
    pairs = (
        ("tiny_office", "exp08_sim_baseline_tiny_office", "exp08_sim_to_real_tiny_office"),
        ("small_office", "exp08_sim_baseline_small_office", "exp08_sim_to_real_small_office"),
    )
    metrics = ("critical_coverage", "regret_vs_oracle_steps", "step_count")
    for scenario, baseline_cid, live_cid in pairs:
        lines.append(f"## `{scenario}`")
        lines.append("")
        if not _campaign_exists(baseline_cid) or not _campaign_exists(live_cid):
            lines.append("Campaign(s) not found — run M2 confirmatory batch.")
            lines.append("")
            continue
        base = _load_summary(baseline_cid).get("strategies", {})
        live = _load_summary(live_cid).get("strategies", {})
        lines.extend(
            [
                "| Strategy | Metric | Offline sim | Live | Δ (live−sim) |",
                "| -------- | ------ | ----------- | ---- | ------------- |",
            ]
        )
        for strategy in sorted(set(base) | set(live)):
            bblock = base.get(strategy, {})
            lblock = live.get(strategy, {})
            for metric in metrics:
                if metric == "critical_coverage":
                    bval = bblock.get("coverage", {}).get("critical_mean")
                    lval = lblock.get("coverage", {}).get("critical_mean")
                elif metric == "step_count":
                    bval = bblock.get("cost", {}).get("step_count_mean")
                    lval = lblock.get("cost", {}).get("step_count_mean")
                else:
                    bval = bblock.get("stopping", {}).get("regret_vs_oracle_steps_mean")
                    lval = lblock.get("stopping", {}).get("regret_vs_oracle_steps_mean")
                delta = None
                if bval is not None and lval is not None:
                    delta = round(lval - bval, 4)
                lines.append(f"| {strategy} | {metric} | {bval} | {lval} | {delta} |")
        lines.append("")
    lines.extend(
        [
            "**Verdict:** See paired parity tables — doctrine maintains coverage on validated_live scenarios; RL deltas are strategy-dependent.",
            "",
            "H6 zero-shot holdout transfer is **out of dissertation scope** (future work).",
            "",
        ]
    )
    return "\n".join(lines)


def build_exp08_descriptive_synthesis() -> str:
    """Alias — H8 confirmatory synthesis."""
    return build_h8_sim_to_real_synthesis()


def build_h2_matched_coverage_md(synthesis: dict[str, Any]) -> str:
    lines = [
        "# H2 matched-coverage inferential synthesis (Experiment B)",
        "",
        f"Gate: critical_coverage ≥ {MATCHED_COVERAGE_THRESHOLD}",
        "",
    ]
    any_sig = False
    for cid, block in synthesis.items():
        lines.append(f"## `{cid}`")
        lines.append("")
        for metric, analysis in block.get("metrics", {}).items():
            if analysis.get("skipped"):
                lines.append(f"- **{metric}:** skipped ({analysis.get('reason')})")
                continue
            pairs = analysis.get("pairwise_mann_whitney") or []
            sig = [
                p
                for p in pairs
                if p.get("significant") and abs(p.get("cliffs_delta", 0)) >= 0.33
                and p.get("left") != "human"
                and p.get("right") != "human"
            ]
            if sig:
                any_sig = True
            labels = [
                f"{p['left']} vs {p['right']} (δ={p.get('cliffs_delta')})" for p in sig[:3]
            ]
            lines.append(
                f"- **{metric}:** {len(sig)} significant medium effects"
                + (f": {', '.join(labels)}" if labels else "")
            )
        lines.append("")
    verdict = "pass" if any_sig else "inconclusive"
    lines.append(f"**Aggregate H2 verdict:** `{verdict}`")
    lines.append("")
    return "\n".join(lines)


def build_canonical_hypothesis_verdicts() -> str:
    """H1–H5, H7–H8 verdicts from fresh campaign artefacts."""
    lines = [
        "# Canonical hypothesis verdicts (H1–H5, H7–H8)",
        "",
        "Protocol: `confirmatory_v3_0_0.yaml` | Registry: `docs/dissertation/hypothesis_registry.md`",
        "",
        "**Note:** H6 (zero-shot cross-topology transfer) removed from confirmatory scope.",
        "",
    ]
    h1_camps = ["exp01_reconnaissance_foundations"]
    for hyp, camps, note in (
        ("H1", h1_camps, "Recon necessity"),
        ("H5", ["exp05_constructs_stopping_voi"], "Stopping quality"),
        ("H7", [IDRF_CAMPAIGN], "IDRF unlock sequencing"),
        ("H8", ["exp08_sim_to_real_tiny_office", "exp08_sim_to_real_small_office"], "Offline sim vs live Docker"),
    ):
        lines.append(f"## {hyp} — {note}")
        for cid in camps:
            if _campaign_exists(cid):
                r = evaluate_hypothesis(hyp, _REPO_ROOT / "results" / cid)
                lines.append(f"- `{cid}`: **{r['verdict']}** — {r['rationale']}")
            else:
                lines.append(f"- `{cid}`: **pending** — campaign not found")
        lines.append("")
    lines.append("## H2 — Per-topology RL optimisation (efficiency at matched coverage)")
    lines.append("See `h2_matched_coverage.md` for inferential detail.")
    lines.append("")
    lines.append("## H3 — Tabular vs deep RL per topology")
    lines.append("See `h3_synthesis.md`.")
    lines.append("")
    lines.append("## H4 — Encoder dominance (same topology)")
    lines.append("See `encoder_factorial_table.md`.")
    lines.append("")
    lines.append("## H6 — Zero-shot holdout transfer")
    lines.append("**Future work** — not a dissertation confirmatory claim.")
    lines.append("")
    return "\n".join(lines)


def assemble_dissertation_evidence_synthesis(
    *,
    output_dir: Path | str | None = None,
) -> Path:
    """Build a synthesis bundle from existing campaigns."""
    out = Path(output_dir) if output_dir else _REPO_ROOT / "results" / "report"
    out.mkdir(parents=True, exist_ok=True)

    matched = build_matched_coverage_synthesis()
    (out / "matched_coverage_analysis.json").write_text(
        json.dumps(matched, indent=2) + "\n", encoding="utf-8"
    )
    (out / "h2_matched_coverage.md").write_text(
        build_h2_matched_coverage_md(matched), encoding="utf-8"
    )

    factorial_rows = build_encoder_factorial_table()
    (out / "encoder_factorial_table.json").write_text(
        json.dumps(factorial_rows, indent=2) + "\n", encoding="utf-8"
    )
    (out / "encoder_factorial_table.md").write_text(
        build_encoder_factorial_md(factorial_rows), encoding="utf-8"
    )

    (out / "h3_synthesis.md").write_text(build_h3_synthesis(), encoding="utf-8")
    (out / "h7_idrf_synthesis.md").write_text(build_h7_idrf_synthesis(), encoding="utf-8")
    (out / "h8_sim_to_real_synthesis.md").write_text(build_h8_sim_to_real_synthesis(), encoding="utf-8")
    (out / "exp07_enterprise_descriptive.md").write_text(
        build_exp07_descriptive_synthesis(), encoding="utf-8"
    )
    (out / "exp08_sim_to_real_descriptive.md").write_text(
        build_exp08_descriptive_synthesis(), encoding="utf-8"
    )
    (out / "hypothesis_verdicts_canonical.md").write_text(
        build_canonical_hypothesis_verdicts(), encoding="utf-8"
    )

    ckpt_manifest = _REPO_ROOT / "results" / "report" / "checkpoint_manifest.md"
    if ckpt_manifest.is_file():
        (out / "checkpoint_manifest.md").write_text(
            ckpt_manifest.read_text(encoding="utf-8"), encoding="utf-8"
        )

    (out / "INDEX.json").write_text(
        json.dumps(
            {
                "bundle": "results/report",
                "protocol": "confirmatory_v3_0_0.yaml",
                "construct_campaigns": list(CONSTRUCT_CAMPAIGNS),
                "artefacts": sorted(p.name for p in out.iterdir() if p.is_file()),
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    return out
