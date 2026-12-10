"""CLI entry points for scenario management."""

from __future__ import annotations

import argparse
import sys

from mrf.scenario.docker import ScenarioDocker
from mrf.scenario.loader import load_scenario_by_id


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Reset (redeploy) an MRF scenario")
    parser.add_argument(
        "scenario_id",
        nargs="?",
        default="tiny_office",
        help="Scenario id (default: tiny_office)",
    )
    parser.add_argument(
        "--down",
        action="store_true",
        help="Stop the scenario instead of deploying",
    )
    parser.add_argument(
        "--no-build",
        action="store_true",
        help="Skip image rebuild on deploy",
    )
    args = parser.parse_args(argv)

    try:
        scenario = load_scenario_by_id(args.scenario_id)
    except Exception as exc:
        print(f"mrf-reset: failed to load scenario: {exc}", file=sys.stderr)
        return 1

    docker = ScenarioDocker(scenario)

    if args.down:
        try:
            docker.down()
        except Exception as exc:
            print(f"mrf-reset: down failed: {exc}", file=sys.stderr)
            return 1
        print(f"mrf-reset: {scenario.id} stopped")
        return 0

    result = docker.reset(build=not args.no_build)
    if result.success:
        print(
            f"mrf-reset: {scenario.id} ready "
            f"({len(result.containers)} containers, {result.duration_seconds:.1f}s)"
        )
        return 0

    print(f"mrf-reset: deploy failed: {result.error}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
