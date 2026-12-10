"""Top-level describe-episode CLI."""

from __future__ import annotations

import argparse
import sys

from mrf.experiment.describe_episode import print_episode_summary


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="describe-episode")
    parser.add_argument("episode_dir")
    parser.add_argument("--verbose", action="store_true")
    parser.add_argument("--format", choices=["text", "md"], default="text")
    args = parser.parse_args(argv)
    if args.format == "md":
        from mrf.experiment.narrative import describe_episode_markdown

        print(describe_episode_markdown(args.episode_dir, verbose=args.verbose))
    else:
        print_episode_summary(args.episode_dir, verbose=args.verbose)
    return 0


if __name__ == "__main__":
    sys.exit(main())
