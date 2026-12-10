"""CLI entry for results export."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from mrf.evaluation.export import export_experiment


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="export-results", description="Export experiment tables")
    parser.add_argument("experiment_id")
    parser.add_argument("--output-dir", type=Path, default=None)
    args = parser.parse_args(argv)
    paths = export_experiment(args.experiment_id, output_dir=args.output_dir)
    for name, path in sorted(paths.items()):
        print(f"{name}: {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
