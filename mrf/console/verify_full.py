"""Full framework trust gate — install, benchmarks, smoke campaign, replay, metrics."""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Literal

from mrf.benchmark.validate import validate_benchmark
from mrf.campaign.runner import CampaignRunner, CampaignRunnerOptions
from mrf.config import load_scenario_by_id
from mrf.console.env_check import critical_passed, format_check_report, repo_root, run_all_checks
from mrf.evaluation.metrics import compute_episode_metrics
from mrf.report.experiment import write_experiment_report

Severity = Literal["critical", "optional"]

_ALL_SCENARIOS = (
    "tiny_office",
    "small_office",
    "budget_pressure_v1",
    "pivot_ambiguity",
    "scan_tradeoff",
    "stopping_voi",
)

_SMOKE_CONFIG = "experiments/campaigns/smoke/tiny_office_smoke.yaml"


@dataclass(frozen=True)
class VerifyStep:
    name: str
    passed: bool
    detail: str
    severity: Severity = "critical"



def _verify_replay_parity(episode_dir: Path) -> tuple[bool, str]:
    from envs import episode as episode_engine
    from envs.action import Action, ActionType
    from envs.state import EnvState
    from mrf.config import load_scenario_by_id
    from mrf.executor.replay_backend import ReplayScanBackend
    from mrf.logging.coverage import compute_coverage
    from mrf.logging.schema import EVENT_EPISODE_FINISHED

    replay_doc = json.loads((episode_dir / "replay.json").read_text(encoding="utf-8"))
    manifest = json.loads((episode_dir / "manifest.json").read_text(encoding="utf-8"))
    scenario_id = manifest.get("scenario_id", "tiny_office")
    scenario = load_scenario_by_id(scenario_id)
    events = [
        json.loads(line)
        for line in (episode_dir / "events.jsonl").read_text(encoding="utf-8").strip().splitlines()
        if line.strip()
    ]
    finished = next(e for e in events if e["event_type"] == EVENT_EPISODE_FINISHED)

    replay_state = EnvState.initial(scenario)
    replay_backend = ReplayScanBackend(episode_dir, replay_doc["steps"])
    for entry in replay_doc["steps"]:
        action_data = entry["action"]
        action = Action(
            type=ActionType(action_data["type"]),
            target_subnet=action_data.get("target_subnet"),
            target_host=action_data.get("target_host"),
        )
        replay_backend.begin_step(int(entry["step"]))
        episode_engine.step(
            action,
            state=replay_state,
            scenario=scenario,
            scan_backend=replay_backend,
        )

    host_ids = []
    for ip in replay_state.knowledge.discovered_hosts:
        host = scenario.hosts_by_ip.get(ip)
        if host:
            host_ids.append(host.id)
    if sorted(finished["payload"]["discovered_host_ids"]) != sorted(host_ids):
        return False, "discovered_host_ids mismatch"
    final_coverage = compute_coverage(
        replay_state.knowledge,
        replay_state.reachability,
        scenario,
    )
    if final_coverage != finished["payload"]["final_coverage"]:
        return False, "final_coverage mismatch"
    return True, "replay parity ok"


def _verify_metrics_roundtrip(episode_dir: Path) -> tuple[bool, str]:
    stored_path = episode_dir / "metrics.json"
    if not stored_path.is_file():
        return False, "missing metrics.json"
    stored = json.loads(stored_path.read_text(encoding="utf-8"))
    recomputed = compute_episode_metrics(episode_dir, write=False)
    for key in ("step_count", "critical_coverage", "host_coverage"):
        if stored.get(key) != recomputed.get(key):
            return False, f"metric drift on {key}: {stored.get(key)} != {recomputed.get(key)}"
    return True, "metrics round-trip ok"


def run_verify_full(*, root: Path | None = None, skip_campaign: bool = False) -> list[VerifyStep]:
    """Run the full offline trust gate."""
    repo = root or repo_root()
    steps: list[VerifyStep] = []

    env_checks = run_all_checks(root=repo)
    env_report = format_check_report(env_checks)
    steps.append(
        VerifyStep(
            "Install checks",
            critical_passed(env_checks),
            env_report.splitlines()[-1]
            if critical_passed(env_checks)
            else env_report,
        )
    )
    if not critical_passed(env_checks):
        return steps

    failed_scenarios: list[str] = []
    for scenario_id in _ALL_SCENARIOS:
        result = validate_benchmark(load_scenario_by_id(scenario_id))
        if not result.passed:
            failed_scenarios.append(scenario_id)
    steps.append(
        VerifyStep(
            "Benchmark validate (6 scenarios)",
            not failed_scenarios,
            "all passed" if not failed_scenarios else f"failed: {', '.join(failed_scenarios)}",
        )
    )
    if failed_scenarios:
        return steps

    if skip_campaign:
        steps.append(VerifyStep("Smoke campaign", True, "skipped", "optional"))
        return steps

    smoke_path = repo / _SMOKE_CONFIG
    if not smoke_path.is_file():
        steps.append(VerifyStep("Smoke campaign", False, f"missing {_SMOKE_CONFIG}"))
        return steps

    import mrf.logging.paths as log_paths

    logs_root = repo / "logs" / "verify_full"
    results_root = repo / "results"
    if logs_root.exists():
        import shutil
        shutil.rmtree(logs_root)
    logs_root.mkdir(parents=True, exist_ok=True)

    original_experiments_root = log_paths.experiments_root

    def _verify_logs_root():
        return logs_root / "experiments"

    log_paths.experiments_root = _verify_logs_root  # type: ignore[assignment]
    log_paths.experiment_dir = lambda eid: _verify_logs_root() / eid  # type: ignore[assignment]
    log_paths.experiment_episodes_dir = lambda eid: _verify_logs_root() / eid / "episodes"  # type: ignore[assignment]

    try:
        result = CampaignRunner().run(
            smoke_path,
            CampaignRunnerOptions(
                output_dir=results_root,
                skip_validate=False,
                skip_figures=True,
                skip_repro=False,
                partial_ok=False,
                force=True,
            ),
        )
        campaign_ok = result.exit_code == 0
        steps.append(
            VerifyStep(
                "Smoke campaign",
                campaign_ok,
                f"exit {result.exit_code}" if not campaign_ok else "tiny_office_smoke completed",
            )
        )
        if not campaign_ok:
            return steps

        campaign_id = "tiny_office_smoke"
        exp_logs = _verify_logs_root() / campaign_id / "episodes"
        episodes = sorted(p for p in exp_logs.glob("*") if p.is_dir())
        if len(episodes) != 4:
            steps.append(
                VerifyStep(
                    "Episode count",
                    False,
                    f"expected 4 episodes, got {len(episodes)}",
                )
            )
            return steps

        replay_failures: list[str] = []
        metrics_failures: list[str] = []
        for ep in episodes:
            ok, msg = _verify_replay_parity(ep)
            if not ok:
                replay_failures.append(f"{ep.name}: {msg}")
            ok_m, msg_m = _verify_metrics_roundtrip(ep)
            if not ok_m:
                metrics_failures.append(f"{ep.name}: {msg_m}")

        steps.append(
            VerifyStep(
                "Replay parity",
                not replay_failures,
                "; ".join(replay_failures) if replay_failures else f"{len(episodes)} episodes",
            )
        )
        steps.append(
            VerifyStep(
                "Metrics regeneration",
                not metrics_failures,
                "; ".join(metrics_failures) if metrics_failures else f"{len(episodes)} episodes",
            )
        )

        report_path = results_root / campaign_id / "reports" / "report.md"
        try:
            write_experiment_report(campaign_id, output_path=report_path)
            steps.append(
                VerifyStep(
                    "Report regeneration",
                    report_path.is_file() and report_path.stat().st_size > 0,
                    str(report_path),
                )
            )
        except Exception as exc:  # noqa: BLE001
            steps.append(VerifyStep("Report regeneration", False, str(exc)))

        manifest = results_root / campaign_id / "repro" / f"{campaign_id}_manifest.json"
        steps.append(
            VerifyStep(
                "Repro manifest",
                manifest.is_file(),
                str(manifest) if manifest.is_file() else "not written",
            )
        )
    finally:
        log_paths.experiments_root = original_experiments_root

    return steps


def verify_full_passed(steps: list[VerifyStep]) -> bool:
    return all(s.passed for s in steps if s.severity == "critical")


def format_verify_full_report(steps: list[VerifyStep]) -> str:
    lines = ["Full framework verification", "=" * 56]
    for step in steps:
        mark = "OK" if step.passed else "FAIL"
        if step.passed or "\n" not in step.detail:
            lines.append(f"[{mark}] {step.name}: {step.detail}")
        else:
            lines.append(f"[{mark}] {step.name}:")
            lines.extend(step.detail.splitlines())
    lines.append("=" * 56)
    if verify_full_passed(steps):
        lines.append("All critical verification steps passed.")
    else:
        lines.append("Verification failed — see steps above.")
        if steps and not steps[0].passed and steps[0].name == "Install checks":
            venv = repo_root() / ".venv" / "bin" / "python"
            if venv.is_file():
                lines.append(
                    f"Hint: {venv} -m mrf.console.cli --verify-full"
                )
    return "\n".join(lines)
