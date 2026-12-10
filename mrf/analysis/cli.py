"""CLI for experiment statistical analysis."""

from __future__ import annotations

import argparse
import json
import sys

from mrf.analysis.stats import METRIC_PATHS, analyse_all_metrics, analyse_experiment


def _print_table(result: dict) -> None:
    print(f"experiment={result['experiment_id']} metric={result['metric']}")
    kw = result["kruskal_wallis"]
    print(f"kruskal_wallis: H={kw['statistic']:.4f} p={kw['p_value']:.6f} significant={kw['significant']}")
    print("pairwise_mann_whitney:")
    for pair in result["pairwise_mann_whitney"]:
        if pair.get("insufficient_samples"):
            print(f"  {pair['left']} vs {pair['right']}: insufficient samples")
            continue
        print(
            f"  {pair['left']} vs {pair['right']}: "
            f"p={pair['p_value']:.6f} adj_p={pair['p_value_adjusted']:.6f} "
            f"delta={pair['cliffs_delta']:.4f} significant={pair['significant']}"
        )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="mrf-analyse", description="MRF experiment statistical analysis")
    sub = parser.add_subparsers(dest="command", required=True)

    experiment = sub.add_parser("experiment", help="Analyse one experiment")
    experiment.add_argument("experiment_id", help="Experiment id under logs/experiments/")
    experiment.add_argument(
        "--metric",
        default="critical_coverage",
        choices=sorted(METRIC_PATHS),
        help="Metric to compare",
    )
    experiment.add_argument("--alpha", type=float, default=0.05)
    experiment.add_argument("--json", action="store_true", help="Print analysis JSON to stdout")
    experiment.set_defaults(func=_cmd_experiment)

    all_metrics = sub.add_parser("all", help="Analyse all supported metrics")
    all_metrics.add_argument("experiment_id", help="Experiment id under logs/experiments/")
    all_metrics.add_argument("--alpha", type=float, default=0.05)
    all_metrics.add_argument("--json", action="store_true", help="Print analysis JSON to stdout")
    all_metrics.set_defaults(func=_cmd_all)

    args = parser.parse_args(argv)
    return args.func(args)


def _cmd_experiment(args: argparse.Namespace) -> int:
    result = analyse_experiment(args.experiment_id, metric=args.metric, alpha=args.alpha)
    if args.json:
        print(json.dumps(result, indent=2, sort_keys=True))
    else:
        _print_table(result)
    return 0


def _cmd_all(args: argparse.Namespace) -> int:
    results = analyse_all_metrics(args.experiment_id, alpha=args.alpha)
    if args.json:
        print(json.dumps(results, indent=2, sort_keys=True))
    else:
        for metric, result in sorted(results.items()):
            _print_table(result)
            print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
