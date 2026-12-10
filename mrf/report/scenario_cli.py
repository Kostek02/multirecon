"""CLI entry for scenario reports."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from mrf.report.scenario import write_scenario_report, write_scenario_report_from_path


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="describe-scenario", description="Generate scenario markdown report")
    parser.add_argument("scenario_id", nargs="?", default="tiny_office")
    parser.add_argument("--output", type=Path, default=None)
    parser.add_argument("--checkpoint", type=Path, default=None)
    parser.add_argument("--yaml", type=Path, default=None)
    args = parser.parse_args(argv)

    if args.yaml is not None:
        out = args.output or Path("docs/generated/scenarios") / f"{args.scenario_id}.md"
        path = write_scenario_report_from_path(args.yaml, out, checkpoint_path=args.checkpoint)
    else:
        path = write_scenario_report(args.scenario_id, args.output, checkpoint_path=args.checkpoint)
    print(path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
