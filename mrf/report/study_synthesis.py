"""Roll up metrics across the main experiment set."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from mrf.report.hypothesis_results import evaluate_hypothesis, write_hypothesis_verdicts

_REPO_ROOT = Path(__file__).resolve().parents[2]
_MANIFEST = _REPO_ROOT / "experiments" / "dissertation" / "manifest.json"


def load_dissertation_manifest() -> dict[str, Any]:
    if not _MANIFEST.is_file():
        return {}
    return json.loads(_MANIFEST.read_text(encoding="utf-8"))


def discover_dissertation_campaigns() -> list[str]:
    """Campaign IDs from the study manifest that already have results."""
    manifest = load_dissertation_manifest()
    ids: list[str] = []
    for block in manifest.get("experiments", []):
        ids.extend(block.get("campaigns", []))
    # Encoder IV split (not always in manifest)
    for extra in (
        "exp04_deep_encoder_iv_obs_v1",
        "exp04_deep_encoder_iv_obs_v2",
    ):
        if extra not in ids:
            ids.append(extra)
    return [cid for cid in ids if (_REPO_ROOT / "results" / cid).is_dir()]


def _load_summary(campaign_id: str) -> dict[str, Any] | None:
    for rel in ("campaign_summary.json", "summary.json", "metrics/summary.json"):
        path = _REPO_ROOT / "results" / campaign_id / rel
        if path.is_file():
            return json.loads(path.read_text(encoding="utf-8"))
    return None


def _campaign_label(campaign_id: str) -> str:
    if campaign_id.startswith("exp02_heuristic_"):
        return campaign_id.replace("exp02_heuristic_", "")
    if campaign_id.startswith("exp03_tabular_"):
        return campaign_id.replace("exp03_tabular_", "")
    if campaign_id.startswith("exp05_constructs_"):
        return campaign_id.replace("exp05_constructs_", "")
    return campaign_id


def build_programme_hypothesis_verdicts(campaign_ids: list[str] | None = None) -> str:
    campaign_ids = campaign_ids or discover_dissertation_campaigns()
    mapping = {
        "H1": ["exp01_reconnaissance_foundations"],
        "H2": [c for c in campaign_ids if c.startswith("exp02_heuristic_") or c.startswith("exp05_constructs_")],
        "H3": [c for c in campaign_ids if c.startswith("exp03_tabular_") or c.startswith("exp04_deep_")],
        "H4": [
            c
            for c in campaign_ids
            if c in ("exp04_deep_encoder_iv_obs_v1", "exp04_deep_encoder_iv_obs_v2")
        ],
        "H5": [c for c in campaign_ids if c in ("exp05_constructs_stopping_voi", "exp02_heuristic_stopping_voi")],
        "H6": [c for c in campaign_ids if c == "exp06_generalisation_holdout"],
    }
    lines = [
        "# Dissertation hypothesis verdicts (EXP01–EXP08)",
        "",
        "Auto-evaluated from completed campaign results.",
        "",
    ]
    for hyp, camps in mapping.items():
        lines.append(f"## {hyp}")
        matched = [c for c in camps if c in campaign_ids]
        if not matched:
            lines.append("- **Status:** no evidence")
            lines.append("")
            continue
        for cid in matched:
            result = evaluate_hypothesis(hyp, _REPO_ROOT / "results" / cid)
            lines.append(f"### `{cid}`")
            lines.append(f"- **Verdict:** `{result['verdict']}`")
            lines.append(f"- **Rationale:** {result['rationale']}")
            if cid == "exp06_generalisation_holdout":
                holdout_md = _REPO_ROOT / "results" / cid / "reports" / "holdout_degradation.md"
                if holdout_md.is_file():
                    lines.append(f"- **Holdout report:** `results/{cid}/reports/holdout_degradation.md`")
        lines.append("")
    return "\n".join(lines)


def assemble_dissertation_synthesis(
    campaign_ids: list[str] | None = None,
    *,
    output_dir: Path | str | None = None,
) -> Path:
    campaign_ids = campaign_ids or discover_dissertation_campaigns()
    out = Path(output_dir) if output_dir else _REPO_ROOT / "results" / "dissertation_synthesis"
    out.mkdir(parents=True, exist_ok=True)

    summaries = {cid: s for cid in campaign_ids if (s := _load_summary(cid))}
    (out / "campaign_index.json").write_text(
        json.dumps({"campaigns": campaign_ids, "with_summary": sorted(summaries)}, indent=2) + "\n",
        encoding="utf-8",
    )
    (out / "hypothesis_verdicts.md").write_text(
        build_programme_hypothesis_verdicts(campaign_ids), encoding="utf-8"
    )

    ranking_summaries = {
        _campaign_label(cid): summary
        for cid, summary in summaries.items()
        if cid.startswith(("exp03_", "exp04_", "exp05_constructs_"))
    }
    try:
        from mrf.evaluation.plots import plot_learner_ranking_matrix, plot_ladder_synthesis

        if ranking_summaries:
            plot_learner_ranking_matrix(
                ranking_summaries,
                metric="critical_coverage",
                output_path=out / "learner_ranking_critical.png",
            )
            plot_learner_ranking_matrix(
                ranking_summaries,
                metric="step_count",
                output_path=out / "learner_ranking_steps.png",
            )
        construct_paths = {
            _campaign_label(cid): _REPO_ROOT / "results" / cid / "summary.json"
            for cid in campaign_ids
            if cid.startswith("exp05_constructs_")
            and (_REPO_ROOT / "results" / cid / "summary.json").is_file()
        }
        if len(construct_paths) >= 2:
            plot_ladder_synthesis(construct_paths, output_path=out / "ladder_synthesis.png")
    except ImportError:
        pass

    for cid in campaign_ids:
        reports = _REPO_ROOT / "results" / cid / "reports" / "hypothesis_verdicts.md"
        if reports.is_file():
            dest = out / "per_campaign" / f"{cid}_hypothesis_verdicts.md"
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(reports.read_text(encoding="utf-8"), encoding="utf-8")
        elif (_REPO_ROOT / "results" / cid).is_dir():
            write_hypothesis_verdicts(_REPO_ROOT / "results" / cid)
            reports = _REPO_ROOT / "results" / cid / "reports" / "hypothesis_verdicts.md"
            if reports.is_file():
                dest = out / "per_campaign" / f"{cid}_hypothesis_verdicts.md"
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_text(reports.read_text(encoding="utf-8"), encoding="utf-8")

    return out
