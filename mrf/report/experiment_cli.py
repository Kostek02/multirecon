"""CLI entry for experiment reports."""

from __future__ import annotations

import argparse
import sys

from mrf.evaluation.export import export_experiment
from mrf.report.experiment import write_experiment_report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="report-experiment", description="Generate experiment report")
    parser.add_argument("experiment_id")
    parser.add_argument("--output", type=str, default=None)
    parser.add_argument("--run-analysis", action="store_true")
    parser.add_argument("--export-tables", action="store_true")
    args = parser.parse_args(argv)

    report_path = write_experiment_report(
        args.experiment_id,
        args.output,
        run_analysis=args.run_analysis,
    )
    print(f"report: {report_path}")
    if args.export_tables:
        paths = export_experiment(args.experiment_id)
        for name, path in sorted(paths.items()):
            print(f"{name}: {path}")
    return 0


if __name__ == "__main__":
    import sys

    sys.exit(main())
