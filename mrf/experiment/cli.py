"""CLI for offline episodes and experiments."""

from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path

from mrf.evaluation.metrics import recompute_experiment_metrics
from mrf.experiment.describe_episode import print_episode_summary
from mrf.experiment.describe_experiment import print_experiment_summary
from mrf.experiment.runner import run_experiment_file
from mrf.logging.paths import episodes_root
from mrf.strategy.registry import get_strategy
from mrf.strategy.runner import run_episode
from strategy.human import HumanStrategy


def _cmd_episode(args: argparse.Namespace) -> int:
    logs_root = Path(args.logs_root) if args.logs_root else episodes_root()
    if args.strategy == "human":
        strategy = HumanStrategy()
    else:
        strategy = get_strategy(args.strategy)
    result = run_episode(
        strategy,
        scenario_id=args.scenario,
        seed=args.seed,
        logs_root=logs_root,
        experiment_id=args.experiment_id,
        backend_mode=args.backend_mode,
        log_annotations={"human_mode": "interactive"} if args.strategy == "human" else {},
    )
    print(result.step_count, result.metadata.get("episode_dir", ""))
    return 0


def _cmd_experiment(args: argparse.Namespace) -> int:
    result = run_experiment_file(args.config)
    print(result.experiment_id, result.experiment_dir)
    print(f"episodes={result.episode_count}")
    for strategy, data in sorted(result.summary.get("strategies", {}).items()):
        cov = data.get("coverage", {})
        cost = data.get("cost", {})
        print(
            f"  {strategy}: runs={data.get('run_count')} "
            f"critical={cov.get('critical_mean', 0):.2f} "
            f"steps={cost.get('step_count_mean', 0):.1f} "
            f"scans={cost.get('scan_count_mean', 0):.1f}"
        )
    return 0


def _cmd_metrics(args: argparse.Namespace) -> int:
    summary = recompute_experiment_metrics(args.experiment)
    print(args.experiment, f"strategies={list(summary.get('strategies', {}))}")
    return 0


def _cmd_describe_episode(args: argparse.Namespace) -> int:
    if args.format == "md":
        from mrf.experiment.narrative import describe_episode_markdown

        print(describe_episode_markdown(args.episode_dir, verbose=args.verbose))
    else:
        print_episode_summary(args.episode_dir, verbose=args.verbose)
    return 0


def _cmd_describe_experiment(args: argparse.Namespace) -> int:
    print_experiment_summary(args.experiment_id)
    return 0


def _cmd_campaign(args: argparse.Namespace) -> int:
    from mrf.campaign.runner import CampaignRunner, CampaignRunnerOptions

    opts = CampaignRunnerOptions(
        output_dir=Path(args.output) if args.output else None,
        resume=args.resume,
        force=args.force,
        dry_run=args.dry_run,
        force_train=args.train,
        skip_train=args.skip_train,
        only_strategy=args.only_strategy,
        seed_override=args.seed,
        repeat_override=args.repeat,
        from_stage=args.from_stage,
        skip_validate=args.skip_validate,
        skip_analyse=args.skip_analyse,
        skip_export=args.skip_export,
        skip_figures=args.skip_figures,
        skip_narratives=args.skip_narratives,
        skip_repro=args.skip_repro,
        partial_ok=args.partial_ok,
        publish=args.publish,
        json_output=args.json,
        verbose=args.verbose,
    )
    result = CampaignRunner().run(args.config, opts)

    if args.json:
        payload = {
            "campaign_id": result.campaign_id,
            "experiment_ids": result.experiment_ids,
            "results_dir": str(result.results_dir) if result.results_dir else None,
            "warnings": result.preflight_warnings,
            "exit_code": result.exit_code,
            "dry_run_plan": result.dry_run_plan,
        }
        print(json.dumps(payload, indent=2))
        return result.exit_code

    if args.dry_run and result.dry_run_plan:
        plan = result.dry_run_plan
        print(f"Campaign: {plan['campaign_id']}")
        print(f"Scenario: {plan['scenario_id']}")
        print(f"Backends: {plan['backends']}")
        print(f"Jobs: {len(plan['jobs'])} episodes")
        for job in plan["jobs"]:
            print(f"  {job['experiment_id']} {job['strategy']} seed={job['seed']}")
        print(f"Stages: {' → '.join(plan['stages'])}")
        print(f"Output: {plan['output']}")
        if plan.get("checkpoint"):
            print(f"Checkpoint: {plan['checkpoint']}")
        print(f"Training: {plan['training']}")
        return 0

    if result.exit_code == 0:
        print("Campaign complete:")
        for eid in result.experiment_ids:
            print(f"  experiment={eid}")
        if result.results_dir:
            print(f"  results={result.results_dir}")
    for warn in result.preflight_warnings:
        print(f"  WARN: {warn}")
    return result.exit_code


def _cmd_human_session(args: argparse.Namespace) -> int:
    from datetime import datetime, timezone

    strategy = HumanStrategy()
    result = run_episode(
        strategy,
        scenario_id=args.scenario,
        seed=args.seed,
        backend_mode=args.backend_mode,
        log_annotations={"human_mode": "interactive", "explainability": "full"},
    )
    episode_dir = Path(result.metadata.get("episode_dir", ""))
    if not episode_dir.is_dir():
        print("Episode failed to produce logs.", file=sys.stderr)
        return 1
    ts = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S")
    dest = Path("results/human_sessions") / f"{ts}_{args.scenario}"
    dest.mkdir(parents=True, exist_ok=True)
    for name in ("events.jsonl", "manifest.json", "replay.json", "metrics.json", "narrative.md", "episode_explanation.md"):
        src = episode_dir / name
        if src.is_file():
            shutil.copy2(src, dest / name)
    summary = [
        f"# Human session: {args.scenario}",
        "",
        f"- **Episode:** {result.metadata.get('episode_id')}",
        f"- **Steps:** {result.step_count}",
        f"- **Mode:** interactive",
        "",
        "Promoted from interactive play for step-alignment analysis.",
        "",
    ]
    (dest / "session_summary.md").write_text("\n".join(summary) + "\n", encoding="utf-8")
    print(dest)
    return 0


def _cmd_evidence(args: argparse.Namespace) -> int:
    from mrf.report.study_evidence import assemble_dissertation_evidence
    from mrf.report.study_synthesis import (
        assemble_dissertation_synthesis,
        discover_dissertation_campaigns,
    )

    if getattr(args, "from_manifest", False):
        campaign_ids = discover_dissertation_campaigns()
    elif args.campaigns:
        campaign_ids = [c.strip() for c in args.campaigns.split(",") if c.strip()]
    else:
        print("Provide --campaigns or --from-manifest", file=sys.stderr)
        return 2
    if getattr(args, "synthesis", False):
        dest = assemble_dissertation_synthesis(campaign_ids, output_dir=args.output)
    else:
        dest = assemble_dissertation_evidence(campaign_ids, output_dir=args.output)
    print(dest)
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="mrf-run", description="MRF offline experiment runner")
    sub = parser.add_subparsers(dest="command", required=True)

    episode = sub.add_parser("episode", help="Run a single offline episode")
    episode.add_argument("--strategy", required=True)
    episode.add_argument("--seed", type=int, default=None)
    episode.add_argument("--scenario", default="tiny_office")
    episode.add_argument("--backend-mode", default="offline_fixture", choices=["offline_fixture", "live"])
    episode.add_argument("--logs-root", default=None)
    episode.add_argument("--experiment-id", default=None)
    episode.set_defaults(func=_cmd_episode)

    experiment = sub.add_parser("experiment", help="Run experiment from YAML config")
    experiment.add_argument("config", help="Path to experiment YAML")
    experiment.set_defaults(func=_cmd_experiment)

    metrics = sub.add_parser("metrics", help="Recompute metrics from frozen experiment logs")
    metrics.add_argument("--experiment", required=True, help="Experiment id under logs/experiments/")
    metrics.set_defaults(func=_cmd_metrics)

    describe = sub.add_parser("describe-episode", help="Print human-readable step table from episode logs")
    describe.add_argument("episode_dir", help="Path to episode directory")
    describe.add_argument("--verbose", action="store_true", help="Include decision context and scan timing")
    describe.add_argument("--format", choices=["text", "md"], default="text", help="Output format")
    describe.set_defaults(func=_cmd_describe_episode)

    describe_exp = sub.add_parser("describe-experiment", help="Print campaign summary from experiment logs")
    describe_exp.add_argument("experiment_id", help="Experiment id under logs/experiments/")
    describe_exp.set_defaults(func=_cmd_describe_experiment)

    campaign = sub.add_parser("campaign", help="Full pipeline: validate → run → analyse → export → figures")
    campaign.add_argument("config", help="Path to campaign or experiment YAML")
    campaign.add_argument("-o", "--output", default=None, help="Override results output parent directory")
    campaign.add_argument("-r", "--resume", action="store_true", help="Resume from .campaign_state.json")
    campaign.add_argument("-f", "--force", action="store_true", help="Delete existing output and re-run")
    campaign.add_argument("-n", "--dry-run", action="store_true", help="Print execution plan without running")
    campaign.add_argument("--train", action="store_true", help="Force RL training stage")
    campaign.add_argument("--skip-train", action="store_true", help="Skip RL training stage")
    campaign.add_argument("--only-strategy", default=None, help="Run a single strategy only")
    campaign.add_argument("--seed", type=int, default=None, help="Override all seeds")
    campaign.add_argument("--repeat", type=int, default=None, help="Override campaign repeat count")
    campaign.add_argument("--from-stage", default=None, help="Resume starting at named stage")
    campaign.add_argument("--skip-validate", action="store_true")
    campaign.add_argument("--skip-analyse", action="store_true")
    campaign.add_argument("--skip-export", action="store_true")
    campaign.add_argument("--skip-figures", action="store_true")
    campaign.add_argument("--skip-narratives", action="store_true")
    campaign.add_argument("--skip-repro", action="store_true")
    campaign.add_argument("--partial-ok", action="store_true", help="Exit 0 even if contract has gaps")
    campaign.add_argument("--publish", action="store_true", help="Create publication tar.gz after successful run")
    campaign.add_argument("--json", action="store_true", help="Emit machine-readable summary")
    campaign.add_argument("-v", "--verbose", action="store_true")
    campaign.set_defaults(func=_cmd_campaign)

    human_session = sub.add_parser("human-session", help="Interactive human play → results/human_sessions/")
    human_session.add_argument("--scenario", required=True)
    human_session.add_argument("--seed", type=int, default=None)
    human_session.add_argument("--backend-mode", default="offline_fixture", choices=["offline_fixture", "live"])
    human_session.set_defaults(func=_cmd_human_session)

    evidence = sub.add_parser("evidence", help="Assemble dissertation evidence bundle")
    evidence.add_argument(
        "--campaigns",
        default=None,
        help="Comma-separated campaign IDs (omit with --from-manifest)",
    )
    evidence.add_argument(
        "--from-manifest",
        action="store_true",
        help="Use all completed campaigns from experiments/dissertation/manifest.json",
    )
    evidence.add_argument(
        "--synthesis",
        action="store_true",
        help="Write cross-experiment synthesis to results/dissertation_synthesis/",
    )
    evidence.add_argument("-o", "--output", default=None, help="Output directory")
    evidence.set_defaults(func=_cmd_evidence)

    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
