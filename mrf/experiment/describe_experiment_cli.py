"""Top-level describe-experiment CLI."""

from __future__ import annotations

import argparse
import sys

from mrf.experiment.describe_experiment import print_experiment_summary


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="describe-experiment")
    parser.add_argument("experiment_id")
    args = parser.parse_args(argv)
    print_experiment_summary(args.experiment_id)
    return 0


if __name__ == "__main__":
    sys.exit(main())
