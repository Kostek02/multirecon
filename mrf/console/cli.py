"""MultiRecon research console entry point."""

from __future__ import annotations

import argparse
import sys

from mrf.console.display import render_landing_page, render_verify_report
from mrf.console.env_check import critical_passed, run_all_checks
from mrf.console.menu import run_menu
from mrf.console.status import collect_status
from mrf.console.verify_full import format_verify_full_report, run_verify_full, verify_full_passed


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="multirecon",
        description="MultiRecon research console — setup verification and workflow orchestration",
    )
    parser.add_argument(
        "--verify-full",
        action="store_true",
        help="Run full offline trust gate (benchmarks, smoke campaign, replay, metrics)",
    )
    parser.add_argument(
        "--verify",
        action="store_true",
        help="Run environment verification and exit",
    )
    parser.add_argument(
        "--status",
        action="store_true",
        help="Print framework status and exit",
    )
    parser.add_argument(
        "--list-commands",
        action="store_true",
        help="Print CLI reference path and exit",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.list_commands:
        from mrf.console.env_check import repo_root

        guide = repo_root() / "docs" / "researcher_guide.md"
        print(f"CLI reference: {guide}")
        print("Section: ## CLI reference (all entry points)")
        return 0
    if args.verify_full:
        steps = run_verify_full()
        print(format_verify_full_report(steps))
        return 0 if verify_full_passed(steps) else 1
    if args.verify:
        checks = run_all_checks()
        print(render_verify_report(checks))
        return 0 if critical_passed(checks) else 1
    if args.status:
        status = collect_status()
        print(render_landing_page(status))
        return 0
    return run_menu()


if __name__ == "__main__":
    raise SystemExit(main())
