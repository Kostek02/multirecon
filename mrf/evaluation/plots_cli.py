"""CLI entry for figure generation."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from mrf.evaluation.plots import generate_figures


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="generate-figures", description="Generate experiment figures")
    parser.add_argument("experiment_id")
    parser.add_argument("--output-dir", type=Path, default=None)
    parser.add_argument("--checkpoint", type=Path, default=None)
    args = parser.parse_args(argv)

    result = generate_figures(args.experiment_id, output_dir=args.output_dir, checkpoint_path=args.checkpoint)
    for path in result.get("boxplots", []):
        print(f"boxplot: {path}")
    if result.get("training_convergence"):
        print(f"training: {result['training_convergence']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
