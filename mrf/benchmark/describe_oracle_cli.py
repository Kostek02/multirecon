"""CLI: describe-oracle — publish oracle brief for a scenario."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from mrf.benchmark.oracle_derive import write_oracle_brief
from mrf.config import load_scenario_by_id

_REPO = Path(__file__).resolve().parents[2]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Write oracle brief markdown for a scenario")
    parser.add_argument("scenario_id", help="Scenario id (e.g. small_office)")
    parser.add_argument(
        "-o",
        "--output",
        help="Output path (default: docs/generated/scenarios/{id}_oracle.md or stdout with -)",
    )
    args = parser.parse_args(argv)
    scenario = load_scenario_by_id(args.scenario_id)
    if args.output == "-":
        path = _REPO / "docs" / "generated" / "scenarios" / f"{args.scenario_id}_oracle.md"
        write_oracle_brief(scenario, path)
        print(path.read_text(encoding="utf-8"))
        return 0
    out = Path(args.output) if args.output else _REPO / "docs" / "generated" / "scenarios" / f"{args.scenario_id}_oracle.md"
    if not out.is_absolute():
        out = _REPO / out
    write_oracle_brief(scenario, out)
    print(out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
