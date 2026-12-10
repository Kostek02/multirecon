"""CLI for describe-results."""

from __future__ import annotations

import argparse
import sys

from mrf.report.describe_results import print_results_summary


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="describe-results",
        description="Compare committed results/ with live logs/",
    )
    parser.add_argument("experiment_id", help="Experiment id")
    parser.add_argument(
        "--compare-offline",
        default=None,
        help="Offline experiment id for step-level replay diff when logs exist",
    )
    args = parser.parse_args(argv)
    print_results_summary(args.experiment_id, compare_offline=args.compare_offline)
    return 0


if __name__ == "__main__":
    sys.exit(main())
