"""Write reproducibility manifest for frozen experiment artefacts."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from mrf.logging.provenance import collect_provenance, file_sha256, mrf_version
from mrf.util.retry_io import write_text as retry_write_text

_REPO_ROOT = Path(__file__).resolve().parents[2]

_PROMOTED_EPISODE_FILES = (
    "events.jsonl",
    "manifest.json",
    "replay.json",
    "metrics.json",
    "narrative.md",
    "episode_explanation.md",
    "transfer_diagnostics.json",
)


def _sha256_file(path: Path) -> dict[str, str]:
    resolved = path.resolve()
    try:
        rel = str(resolved.relative_to(_REPO_ROOT))
    except ValueError:
        rel = str(resolved)
    return {"path": rel, "sha256": file_sha256(resolved)}


def _collect_promoted_episode_artefacts(experiment_id: str) -> list[dict[str, str]]:
    """Hash episode logs promoted under results/{experiment_id}/episodes/."""
    entries: list[dict[str, str]] = []
    episodes_root = _REPO_ROOT / "results" / experiment_id / "episodes"
    if not episodes_root.is_dir():
        return entries
    for ep_dir in sorted(p for p in episodes_root.iterdir() if p.is_dir()):
        for name in _PROMOTED_EPISODE_FILES:
            path = ep_dir / name
            if path.is_file():
                entries.append(_sha256_file(path))
    return entries


def _collect_structured_results_artefacts(experiment_id: str) -> list[dict[str, str]]:
    """Hash structured campaign outputs for an experiment id."""
    entries: list[dict[str, str]] = []
    base = _REPO_ROOT / "results" / experiment_id
    candidates = [
        base / "metrics" / "summary.json",
        base / "tables" / "tables_descriptive.csv",
        base / "tables" / "tables_descriptive.md",
        base / "tables" / "tables_inferential.md",
        base / "reports" / "report.md",
        base / "reports" / "stopping_report.md",
        base / "reports" / "transfer_rca.md",
        base / "manifest.json",
        base / "campaign.yaml",
    ]
    for path in candidates:
        if path.is_file():
            entries.append(_sha256_file(path))
    return entries


def build_repro_manifest(
    experiment_id: str,
    *,
    checkpoint: Path | str | None = None,
    experiment_config: Path | str | None = None,
    campaign_id: str | None = None,
) -> dict[str, Any]:
    """Build a manifest of key artefact checksums."""
    exp_root = _REPO_ROOT / "logs" / "experiments" / experiment_id
    results_root = _REPO_ROOT / "results" / (campaign_id or experiment_id)

    manifest: dict[str, Any] = {
        "schema_version": "1.1",
        "experiment_id": experiment_id,
        "campaign_id": campaign_id or experiment_id,
        "mrf_version": mrf_version(),
        "provenance": collect_provenance(include_packages=True),
        "artefacts": [],
    }

    if experiment_config:
        cfg = (_REPO_ROOT / experiment_config).resolve()
        if cfg.is_file():
            manifest["artefacts"].append(_sha256_file(cfg))

    if checkpoint:
        ckpt = (_REPO_ROOT / checkpoint).resolve()
        if ckpt.is_file():
            manifest["artefacts"].append(_sha256_file(ckpt))

    candidates = [
        exp_root / "experiment.json",
        exp_root / "summary.json",
        results_root / "summary.json",
        results_root / "transfer_rca.md",
        results_root / "report.md",
        results_root / "tables_descriptive.csv",
        results_root / "tables_descriptive.md",
        results_root / "tables_inferential.md",
    ]
    seen_paths: set[str] = set()
    for entry in (
        [_sha256_file(p) for p in candidates if p.is_file()]
        + _collect_structured_results_artefacts(campaign_id or experiment_id)
        + _collect_promoted_episode_artefacts(campaign_id or experiment_id)
    ):
        if entry["path"] not in seen_paths:
            seen_paths.add(entry["path"])
            manifest["artefacts"].append(entry)

    return manifest


def write_repro_manifest(
    experiment_id: str,
    output_path: Path | str | None = None,
    **kwargs: Any,
) -> Path:
    out = Path(output_path) if output_path else _REPO_ROOT / "results" / "repro" / f"{experiment_id}_manifest.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    payload = build_repro_manifest(experiment_id, **kwargs)
    retry_write_text(out, json.dumps(payload, indent=2, sort_keys=True) + "\n")
    return out
