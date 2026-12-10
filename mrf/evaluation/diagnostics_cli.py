"""CLI for episode diagnostics and transfer RCA."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from mrf.evaluation.diagnostics import (
    analyze_state_collisions,
    build_transfer_diagnostics,
    compare_episode_replays,
    compare_step_alignment,
    export_knowledge_trajectory,
    generate_strategy_diff_markdown,
    generate_transfer_rca_markdown,
    policy_agreement_matrix,
    write_transfer_diagnostics,
)
from mrf.logging.paths import experiment_dir


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="MultiRecon episode diagnostics")
    sub = parser.add_subparsers(dest="command", required=True)

    traj = sub.add_parser("trajectory", help="Export knowledge trajectory CSV")
    traj.add_argument("episode_dir", type=Path)

    diag = sub.add_parser("transfer", help="Write transfer_diagnostics.json for an episode")
    diag.add_argument("episode_dir", type=Path)
    diag.add_argument("--checkpoint", type=Path, default=None)

    cmp = sub.add_parser("compare", help="Compare two episode replays")
    cmp.add_argument("episode_a", type=Path)
    cmp.add_argument("episode_b", type=Path)

    rca = sub.add_parser("rca", help="Generate transfer RCA markdown for live replication")
    rca.add_argument("experiment_id", help="e.g. small_office_live_replication_final_001")
    rca.add_argument("--offline-experiment", default="small_office_matrix_v1")
    rca.add_argument("--output", type=Path, default=None)
    rca.add_argument(
        "--checkpoint",
        type=Path,
        default=Path("tests/fixtures/checkpoints/small_office_qlearning.json"),
    )

    agree = sub.add_parser("policy-agreement", help="Pairwise action match rates across strategies")
    agree.add_argument("experiment_id")

    align = sub.add_parser("align", help="Step alignment vs baseline episode")
    align.add_argument("baseline", type=Path, help="Baseline episode dir (e.g. human/oracle)")
    align.add_argument("compare", type=Path, help="Episode dir to compare")

    diff = sub.add_parser("strategy-diff", help="Strategy diff report for experiment")
    diff.add_argument("experiment_id")
    diff.add_argument("-o", "--output", type=Path, default=None)

    collide = sub.add_parser("state-collisions", help="Q-table state space summary")
    collide.add_argument("checkpoint", type=Path)

    args = parser.parse_args(argv)

    if args.command == "trajectory":
        out = export_knowledge_trajectory(args.episode_dir)
        print(out)
        return 0

    if args.command == "transfer":
        out = write_transfer_diagnostics(args.episode_dir, checkpoint_path=args.checkpoint)
        print(json.dumps(build_transfer_diagnostics(args.episode_dir, checkpoint_path=args.checkpoint), indent=2))
        print(f"Wrote {out}")
        return 0

    if args.command == "compare":
        result = compare_episode_replays(args.episode_a, args.episode_b)
        print(json.dumps(result, indent=2))
        return 0

    if args.command == "rca":
        repo = Path(__file__).resolve().parents[2]
        offline_summary = repo / "results" / args.offline_experiment / "summary.json"
        live_summary = repo / "results" / args.experiment_id / "summary.json"
        exp_logs = experiment_dir(args.experiment_id)
        offline_logs = experiment_dir(args.offline_experiment)

        offline_eps: dict[str, Path] = {}
        live_eps: dict[str, Path] = {}
        if offline_logs.is_dir():
            for ep in (offline_logs / "episodes").glob("*"):
                if ep.is_dir():
                    strat = json.loads((ep / "manifest.json").read_text()).get("strategy")
                    if strat:
                        offline_eps[strat] = ep
        if exp_logs.is_dir():
            for ep in (exp_logs / "episodes").glob("*"):
                if ep.is_dir():
                    strat = json.loads((ep / "manifest.json").read_text()).get("strategy")
                    if strat:
                        live_eps[strat] = ep

        from mrf.evaluation.diagnostics import oracle_actions_from_experiment_yaml

        oracle = oracle_actions_from_experiment_yaml(
            repo / "experiments" / f"{args.offline_experiment.replace('.yaml', '')}.yaml"
            if (repo / "experiments" / f"{args.offline_experiment}.yaml").is_file()
            else repo / "experiments" / "campaigns" / "confirmatory" / "small_office_matrix_v1.yaml"
        )

        md = generate_transfer_rca_markdown(
            experiment_id=args.experiment_id,
            offline_summary_path=offline_summary,
            live_summary_path=live_summary,
            offline_episode_dirs=offline_eps or None,
            live_episode_dirs=live_eps or None,
            checkpoint_path=args.checkpoint,
            oracle_actions=oracle or None,
        )
        out = args.output or repo / "results" / args.experiment_id / "transfer_rca.md"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(md, encoding="utf-8")
        print(f"Wrote {out}")
        return 0

    if args.command == "policy-agreement":
        exp_logs = experiment_dir(args.experiment_id) / "episodes"
        episode_dirs: dict[str, Path] = {}
        for ep in sorted(exp_logs.glob("*")):
            if not ep.is_dir():
                continue
            manifest = json.loads((ep / "manifest.json").read_text(encoding="utf-8"))
            strat = manifest.get("strategy")
            seed = manifest.get("seed")
            if strat is not None:
                episode_dirs[f"{strat}_s{seed}"] = ep
        by_strategy: dict[str, Path] = {}
        for ep in sorted(exp_logs.glob("*")):
            if not ep.is_dir():
                continue
            manifest = json.loads((ep / "manifest.json").read_text(encoding="utf-8"))
            strat = manifest.get("strategy")
            if strat and strat not in by_strategy:
                by_strategy[strat] = ep
        matrix = policy_agreement_matrix(by_strategy)
        print(json.dumps(matrix, indent=2))
        return 0

    if args.command == "align":
        print(compare_step_alignment(args.baseline, args.compare))
        return 0

    if args.command == "strategy-diff":
        md = generate_strategy_diff_markdown(args.experiment_id)
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(md, encoding="utf-8")
            print(args.output)
        else:
            print(md)
        return 0

    if args.command == "state-collisions":
        print(json.dumps(analyze_state_collisions(args.checkpoint), indent=2))
        return 0

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
