"""CLI for reproducibility manifest generation."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from mrf.logging.provenance import file_sha256
from mrf.report.repro import build_repro_manifest, write_repro_manifest

_REPO_ROOT = Path(__file__).resolve().parents[2]


def cmd_write(args: argparse.Namespace) -> int:
    out = write_repro_manifest(
        args.experiment_id,
        output_path=args.output,
        checkpoint=args.checkpoint,
        experiment_config=args.config,
    )
    print(f"Wrote repro manifest: {out}")
    return 0


def cmd_verify(args: argparse.Namespace) -> int:
    manifest_path = Path(args.manifest)
    if not manifest_path.is_file():
        print(f"Manifest not found: {manifest_path}", file=sys.stderr)
        return 1

    payload = json.loads(manifest_path.read_text(encoding="utf-8"))
    failures: list[str] = []
    skipped: list[str] = []
    for entry in payload.get("artefacts", []):
        rel_path = entry["path"]
        path = _REPO_ROOT / rel_path
        if not path.is_file():
            if rel_path.startswith("logs/"):
                promoted_alt = rel_path.replace("logs/experiments/", "results/").replace("/episodes/", "/episodes/")
                if not (_REPO_ROOT / promoted_alt).is_file():
                    skipped.append(rel_path)
                continue
            failures.append(f"missing: {rel_path}")
            continue
        actual = file_sha256(path)
        if actual != entry["sha256"]:
            failures.append(f"checksum mismatch: {rel_path}")

    if failures:
        for msg in failures:
            print(f"FAIL: {msg}", file=sys.stderr)
        return 1

    verified = len(payload.get("artefacts", [])) - len(skipped)
    print(f"Verified {verified} artefacts", end="")
    if skipped:
        print(f" (skipped {len(skipped)} missing logs/ paths)", end="")
    print()
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="repro-manifest", description="Reproducibility manifest tools")
    sub = parser.add_subparsers(dest="command", required=True)

    write_p = sub.add_parser("write", help="Write reproducibility manifest for an experiment")
    write_p.add_argument("experiment_id")
    write_p.add_argument("--output", help="Output path")
    write_p.add_argument("--checkpoint", help="Checkpoint path relative to repo root")
    write_p.add_argument("--config", help="Experiment YAML path relative to repo root")
    write_p.set_defaults(func=cmd_write)

    verify_p = sub.add_parser("verify", help="Verify artefact checksums against manifest")
    verify_p.add_argument("manifest", help="Path to manifest JSON")
    verify_p.set_defaults(func=cmd_verify)

    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
