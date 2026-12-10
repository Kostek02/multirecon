"""CLI for describe-training."""

from __future__ import annotations

import argparse
import sys

from mrf.rl.describe_training import print_training_summary


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="describe-training", description="Print Q-Learning checkpoint summary")
    parser.add_argument("checkpoint", help="Path to checkpoint JSON")
    args = parser.parse_args(argv)
    try:
        print_training_summary(args.checkpoint)
    except FileNotFoundError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
