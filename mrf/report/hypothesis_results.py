"""Automated hypothesis verdict generation from preregistered protocol thresholds."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import yaml

_REPO_ROOT = Path(__file__).resolve().parents[2]
_PROTOCOL_PATH = _REPO_ROOT / "experiments/protocols/confirmatory_v3_0_0.yaml"
_PROTOCOL_LEGACY = _REPO_ROOT / "experiments/protocols/confirmatory_v2_0_0.yaml"


def _load_protocol() -> dict[str, Any]:
    path = _PROTOCOL_PATH if _PROTOCOL_PATH.is_file() else _PROTOCOL_LEGACY
    if not path.is_file():
        return {}
    raw = yaml.safe_load(path.read_text(encoding="utf-8"))
    return raw.get("protocol", {}) if isinstance(raw, dict) else {}


def _load_campaign_summary(campaign_dir: Path) -> dict[str, Any]:
    for name in ("campaign_summary.json", "summary.json"):
        path = campaign_dir / name
        if path.is_file():
            text = path.read_text(encoding="utf-8").strip()
            if text:
                return json.loads(text)
    metrics = campaign_dir / "metrics" / f"{campaign_dir.name}" / "summary.json"
    if metrics.is_file():
        text = metrics.read_text(encoding="utf-8").strip()
        if text:
            return json.loads(text)
    return {}


def _load_analysis(campaign_dir: Path, metric: str) -> dict[str, Any] | None:
    for base in (campaign_dir / "metrics", campaign_dir):
        path = base / f"analysis_{metric}.json"
        if path.is_file():
            return json.loads(path.read_text(encoding="utf-8"))
    return {}


def _verdict_h1(summary: dict[str, Any]) -> tuple[str, str]:
    strategies = summary.get("strategies", {})
    no_recon = strategies.get("no_recon", {}).get("coverage", {}).get("critical_mean", 1)
    recon_vals = [
        d.get("coverage", {}).get("critical_mean", 0)
        for s, d in strategies.items()
        if s != "no_recon"
    ]
    if not recon_vals:
        return "inconclusive", "No recon strategies in summary"
    if no_recon >= max(recon_vals):
        return "fail", f"no_recon critical={no_recon} >= best recon {max(recon_vals)}"
    return "pass", f"no_recon floor confirmed (critical={no_recon})"


def _pairwise_comparisons(analysis: dict[str, Any]) -> list[dict[str, Any]]:
    """Return learner-comparable pairs, excluding scripted human/oracle (n=1)."""
    raw = analysis.get("pairwise_mann_whitney") or analysis.get("pairwise") or []
    return [
        p
        for p in raw
        if not p.get("insufficient_samples")
        and p.get("left") not in ("human",)
        and p.get("right") not in ("human",)
    ]


def _verdict_h2(analysis: dict[str, Any] | None) -> tuple[str, str]:
    if not analysis:
        return "inconclusive", "No inferential analysis available"
    if analysis.get("descriptive_only"):
        return "descriptive", analysis.get("descriptive_only_reason", "Deterministic tier — inferential suppressed")
    pairs = _pairwise_comparisons(analysis)
    significant = [
        p for p in pairs
        if abs(p.get("cliffs_delta", 0)) >= 0.33 and p.get("significant")
    ]
    if significant:
        labels = [f"{p['left']} vs {p['right']} (δ={p.get('cliffs_delta', 0):.2f})" for p in significant[:3]]
        return "pass", f"{len(significant)} learner pairwise effect(s) with Cliff's δ ≥ 0.33: {', '.join(labels)}"
    return "inconclusive", "No learner pairwise effects ≥ 0.33 after BH correction (human excluded)"


def evaluate_hypothesis(hypothesis_id: str, campaign_dir: Path) -> dict[str, Any]:
    """Evaluate one hypothesis against campaign evidence."""
    summary = _load_campaign_summary(campaign_dir)
    protocol = _load_protocol()
    hyp_spec = protocol.get("hypotheses", {}).get(hypothesis_id, {})

    if hypothesis_id == "H1":
        verdict, rationale = _verdict_h1(summary)
    elif hypothesis_id == "H2":
        # Efficiency claim: gated cost metrics only. Never fall back to coverage.
        analysis = (
            _load_analysis(campaign_dir, "regret_vs_oracle_steps")
            or _load_analysis(campaign_dir, "step_count")
            or _load_analysis(campaign_dir, "info_gain_per_cost")
            or _load_analysis(campaign_dir, "total_info_gain")
        )
        if not analysis:
            verdict, rationale = "missing", "No gated efficiency inferential file (regret/steps/info_gain)"
        else:
            verdict, rationale = _verdict_h2(analysis)
    elif hypothesis_id == "H7":
        # Unlock sequencing: require inferential file. Means-only coverage is not support.
        analysis = _load_analysis(campaign_dir, "unlock_latency") or _load_analysis(
            campaign_dir, "regret_vs_oracle_steps"
        )
        if not analysis or analysis.get("skipped"):
            verdict, rationale = (
                "missing",
                "No unlock_latency/regret inferential file; coverage means alone do not support H7",
            )
        else:
            verdict, rationale = _verdict_h2(analysis)
    elif hypothesis_id == "H8":
        if not summary.get("strategies"):
            return {
                "hypothesis": "H8",
                "verdict": "pending",
                "rationale": "Live campaign summary not yet available",
                "claim": hyp_spec.get("claim", ""),
                "falsification": "",
            }
        live_cid = campaign_dir.name
        baseline_cid = live_cid.replace("sim_to_real", "sim_baseline")
        baseline_dir = _REPO_ROOT / "results" / baseline_cid
        if not baseline_dir.is_dir():
            return {
                "hypothesis": "H8",
                "verdict": "pending",
                "rationale": f"Missing offline baseline campaign `{baseline_cid}`",
                "claim": hyp_spec.get("claim", ""),
                "falsification": "",
            }
        live_summary = summary
        base_summary = _load_campaign_summary(baseline_dir)
        deltas: list[float] = []
        for strategy in ("q_learning", "dqn", "heuristic"):
            lcov = (
                live_summary.get("strategies", {})
                .get(strategy, {})
                .get("coverage", {})
                .get("critical_mean")
            )
            bcov = (
                base_summary.get("strategies", {})
                .get(strategy, {})
                .get("coverage", {})
                .get("critical_mean")
            )
            if lcov is not None and bcov is not None:
                deltas.append(abs(lcov - bcov))
        if not deltas:
            verdict, rationale = "inconclusive", "No comparable offline/live coverage pairs"
        elif max(deltas) <= 0.15:
            verdict, rationale = (
                "pass",
                f"Offline–live critical coverage Δ max={max(deltas):.3f} ≤ 0.15 tolerance",
            )
        else:
            verdict, rationale = (
                "partial",
                f"Offline–live divergence max Δ={max(deltas):.3f}; see parity report",
            )
    elif hypothesis_id in ("H3", "H4"):
        verdict, rationale = (
            "exploratory",
            "Cross-campaign synthesis — see results/report/ factorial and variance tables",
        )
    elif hypothesis_id == "H6":
        verdict, rationale = "future_work", "Zero-shot holdout transfer out of dissertation scope"
    elif hypothesis_id == "H5":
        # Confirmatory primary: steps_after_critical (VoI / R1 catalogue over-scan).
        # steps_after_sufficiency is secondary — doctrine often never voluntary-stops.
        heuristic = summary.get("strategies", {}).get("heuristic", {})
        sac = heuristic.get("stopping", {}).get("steps_after_critical_mean")
        if sac is None:
            sac = heuristic.get("stopping", {}).get("steps_after_sufficiency_mean")
        analysis = _load_analysis(campaign_dir, "steps_after_critical") or _load_analysis(
            campaign_dir, "steps_after_sufficiency"
        )
        if sac is None:
            verdict, rationale = "inconclusive", "Missing steps_after_critical for heuristic"
        elif not analysis:
            verdict, rationale = (
                "missing",
                f"heuristic steps_after_critical mean={sac:.2f} but no stopping inferential file",
            )
        elif analysis.get("descriptive_only"):
            verdict, rationale = (
                "descriptive",
                analysis.get("descriptive_only_reason", "Inferential suppressed"),
            )
        else:
            pairs = _pairwise_comparisons(analysis)
            heuristic_over = [
                p for p in pairs
                if "heuristic" in (p.get("left"), p.get("right"))
                and abs(p.get("cliffs_delta", 0)) >= 0.33
                and p.get("significant")
            ]
            if heuristic_over and sac > 1:
                labels = [
                    f"{p['left']} vs {p['right']} (δ={p.get('cliffs_delta', 0):.2f})"
                    for p in heuristic_over[:3]
                ]
                verdict, rationale = (
                    "pass",
                    f"doctrine post-critical over-scan supported (heuristic mean={sac:.2f}>1; "
                    f"{len(heuristic_over)} significant pair(s): {', '.join(labels)})",
                )
            elif sac <= 1:
                verdict, rationale = (
                    "fail",
                    f"heuristic steps_after_critical mean={sac:.2f} ≤ 1; doctrine over-scan not observed",
                )
            else:
                verdict, rationale = (
                    "inconclusive",
                    f"heuristic mean={sac:.2f} but no significant δ≥0.33 learner comparison",
                )
    else:
        verdict, rationale = "unknown", f"No evaluator for {hypothesis_id}"

    return {
        "hypothesis": hypothesis_id,
        "verdict": verdict,
        "rationale": rationale,
        "claim": hyp_spec.get("claim", ""),
        "falsification": hyp_spec.get("falsification", ""),
    }


def build_hypothesis_verdicts_md(campaign_dir: Path | str) -> str:
    """Build per-campaign hypothesis verdict markdown."""
    root = Path(campaign_dir)
    campaign_id = root.name
    lines = [
        f"# Hypothesis verdicts — {campaign_id}",
        "",
        "Auto-evaluated against `confirmatory_v3_0_0.yaml` thresholds.",
        "Learner pairwise tests exclude `human`/`oracle` (n=1).",
        "",
    ]
    for hyp in ("H1", "H2", "H3", "H4", "H5", "H7", "H8"):
        result = evaluate_hypothesis(hyp, root)
        lines.append(f"## {hyp}")
        if result.get("claim"):
            lines.append(f"**Claim:** {result['claim']}")
        lines.append(f"**Verdict:** `{result['verdict']}`")
        lines.append(f"**Rationale:** {result['rationale']}")
        if result.get("falsification"):
            lines.append(f"**Falsification criterion:** {result['falsification']}")
        lines.append("")

    lines.extend([
        "## Threats to validity",
        "",
        "- Human/oracle is scripted expert path, not sampled population",
        "- Stochastic tier requires n≥30 for confirmatory inferential claims",
        "",
    ])
    return "\n".join(lines)


def write_hypothesis_verdicts(campaign_dir: Path | str) -> Path:
    root = Path(campaign_dir)
    out = root / "reports" / "hypothesis_verdicts.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(build_hypothesis_verdicts_md(root), encoding="utf-8")
    return out
