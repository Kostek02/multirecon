"""Tag common failure modes from episode event logs."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable

from mrf.analysis.behaviour import FAILURE_MODES, action_sequence_from_events, load_episode_events
from mrf.logging.paths import experiment_dir

RuleFn = Callable[[dict[str, Any], list[dict[str, Any]]], bool]


@dataclass
class FailureFinding:
    failure_mode: str
    root_cause: str
    episode_id: str
    strategy: str
    severity: str = "note"
    recommended_explanation: str = ""
    example_action: str | None = None


@dataclass
class FailureAnalysisReport:
    campaign_id: str
    findings: list[FailureFinding] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "campaign_id": self.campaign_id,
            "finding_count": len(self.findings),
            "findings": [f.__dict__ for f in self.findings],
        }


def _detect_action_loop(seq: list[str], *, min_cycle: int = 2, repeats: int = 3) -> bool:
    if len(seq) < min_cycle * repeats:
        return False
    for cycle_len in range(min_cycle, len(seq) // repeats + 1):
        pattern = seq[-cycle_len:]
        if len(pattern) != cycle_len:
            continue
        ok = True
        for r in range(1, repeats):
            start = len(seq) - cycle_len * (r + 1)
            end = len(seq) - cycle_len * r
            if seq[start:end] != pattern:
                ok = False
                break
        if ok:
            return True
    return False


def _wrong_pivot(metrics: dict[str, Any], events: list[dict[str, Any]]) -> bool:
    if metrics.get("coverage", {}).get("critical", 0) >= 1.0:
        return False
    for event in events:
        if event.get("event_type") != "StepCompleted":
            continue
        action = event.get("payload", {}).get("action", {})
        if action.get("type") != "pivot":
            continue
        delta = event.get("payload", {}).get("knowledge_delta", {})
        if delta.get("subnets_unlocked", 0) == 0 and not event.get("payload", {}).get("blocked"):
            return True
    return False


def _classify_episode(
    metrics: dict[str, Any],
    events: list[dict[str, Any]],
) -> list[FailureFinding]:
    findings: list[FailureFinding] = []
    ep = metrics.get("episode_id", "?")
    strategy = metrics.get("strategy", "?")
    stopping = metrics.get("stopping", {})
    behaviour = metrics.get("behaviour", {})
    seq = action_sequence_from_events(events)

    if stopping.get("steps_after_critical", 0) and stopping["steps_after_critical"] > 2:
        findings.append(
            FailureFinding(
                failure_mode="over_reconnaissance",
                root_cause=f"continued {stopping['steps_after_critical']} steps after critical discovery",
                episode_id=ep,
                strategy=strategy,
                severity="note",
                recommended_explanation=FAILURE_MODES["over_reconnaissance"],
            )
        )

    if metrics.get("coverage", {}).get("critical", 0) < 1.0 and stopping.get("voluntary_stop"):
        findings.append(
            FailureFinding(
                failure_mode="premature_stop",
                root_cause="stopped before full critical coverage",
                episode_id=ep,
                strategy=strategy,
                severity="warning",
                recommended_explanation=FAILURE_MODES["premature_stop"],
                example_action=seq[-1] if seq else None,
            )
        )

    if stopping.get("termination_reason") == "budget_exhausted":
        findings.append(
            FailureFinding(
                failure_mode="budget_exhaustion",
                root_cause="action budget exhausted before objective complete",
                episode_id=ep,
                strategy=strategy,
                severity="warning",
                recommended_explanation="Policy failed to reach critical assets within budget.",
            )
        )

    if (behaviour.get("redundant_scan_rate") or 0) > 0.3:
        findings.append(
            FailureFinding(
                failure_mode="scan_redundancy",
                root_cause=f"redundant_scan_rate={behaviour['redundant_scan_rate']}",
                episode_id=ep,
                strategy=strategy,
                recommended_explanation=FAILURE_MODES["scan_redundancy"],
            )
        )

    rl = metrics.get("rl") or {}
    if (rl.get("unseen_state_rate") or 0) > 0.5 and strategy in ("q_learning", "dqn"):
        findings.append(
            FailureFinding(
                failure_mode="observation_aliasing",
                root_cause=f"unseen_state_rate={rl.get('unseen_state_rate')}",
                episode_id=ep,
                strategy=strategy,
                recommended_explanation=FAILURE_MODES["observation_aliasing"],
            )
        )

    if _wrong_pivot(metrics, events):
        findings.append(
            FailureFinding(
                failure_mode="wrong_pivot",
                root_cause="pivot did not unlock new subnet before critical discovery",
                episode_id=ep,
                strategy=strategy,
                severity="warning",
                recommended_explanation=FAILURE_MODES["wrong_pivot"],
            )
        )

    scan_quality = metrics.get("scan_quality") or {}
    if scan_quality.get("false_positives", 0) > 0 and strategy == "heuristic":
        findings.append(
            FailureFinding(
                failure_mode="deception_susceptible",
                root_cause=f"false_positives={scan_quality['false_positives']}",
                episode_id=ep,
                strategy=strategy,
                recommended_explanation=FAILURE_MODES["deception_susceptible"],
            )
        )

    if _detect_action_loop(seq):
        findings.append(
            FailureFinding(
                failure_mode="action_loop",
                root_cause="repeated action cycle detected in trajectory",
                episode_id=ep,
                strategy=strategy,
                severity="warning",
                recommended_explanation="Policy entered a scan/pivot loop without information gain.",
                example_action=" -> ".join(seq[-6:]),
            )
        )

    if (stopping.get("regret_vs_oracle_steps") or 0) > 3 and strategy in ("q_learning", "dqn", "heuristic"):
        findings.append(
            FailureFinding(
                failure_mode="oracle_gap",
                root_cause=f"regret_vs_oracle_steps={stopping.get('regret_vs_oracle_steps')}",
                episode_id=ep,
                strategy=strategy,
                recommended_explanation="Policy substantially longer than derived oracle path.",
            )
        )

    return findings


def analyse_campaign_failures(campaign_dir: Path, *, campaign_id: str | None = None) -> FailureAnalysisReport:
    campaign_id = campaign_id or campaign_dir.name
    report = FailureAnalysisReport(campaign_id=campaign_id)
    eps_root = campaign_dir / "episodes"
    if not eps_root.is_dir():
        for candidate in campaign_dir.glob("*/episodes"):
            if candidate.is_dir():
                eps_root = candidate
                break
    if not eps_root.is_dir():
        return report

    for ep_dir in sorted(p for p in eps_root.iterdir() if p.is_dir()):
        metrics_path = ep_dir / "metrics.json"
        if not metrics_path.is_file():
            continue
        metrics = json.loads(metrics_path.read_text(encoding="utf-8"))
        events_path = ep_dir / "events.jsonl"
        events = (
            [json.loads(line) for line in events_path.read_text(encoding="utf-8").splitlines() if line.strip()]
            if events_path.is_file()
            else []
        )
        report.findings.extend(_classify_episode(metrics, events))
    return report


def write_failure_analysis_markdown(report: FailureAnalysisReport, output_path: Path) -> Path:
    lines = [
        f"# Failure analysis — {report.campaign_id}",
        "",
        f"Automated classification of {len(report.findings)} failure signals.",
        "",
    ]
    if not report.findings:
        lines.append("No failure modes detected under current rules.")
        lines.append("")
    else:
        by_mode: dict[str, list[FailureFinding]] = {}
        for f in report.findings:
            by_mode.setdefault(f.failure_mode, []).append(f)
        for mode, items in sorted(by_mode.items()):
            lines.append(f"## {mode}")
            lines.append("")
            for item in items[:5]:
                lines.append(f"- **{item.strategy}** / `{item.episode_id}` [{item.severity}]")
                lines.append(f"  - Root cause: {item.root_cause}")
                lines.append(f"  - Explanation: {item.recommended_explanation}")
                if item.example_action:
                    lines.append(f"  - Example trace: `{item.example_action}`")
            if len(items) > 5:
                lines.append(f"- … and {len(items) - 5} more")
            lines.append("")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text("\n".join(lines), encoding="utf-8")
    return output_path


def analyse_experiment_failures(experiment_id: str) -> FailureAnalysisReport:
    root = experiment_dir(experiment_id)
    return analyse_campaign_failures(root, campaign_id=experiment_id)
