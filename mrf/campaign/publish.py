"""Publication bundle for campaign evidence."""

from __future__ import annotations

import json
import shutil
import tarfile
from pathlib import Path
from typing import Any

from mrf.logging.provenance import collect_provenance, file_sha256, mrf_version

_REPO_ROOT = Path(__file__).resolve().parents[2]


def build_publication_bundle(campaign_dir: Path, output_path: Path | None = None) -> Path:
    """Create a tar.gz archive of campaign results for sharing."""
    campaign_dir = campaign_dir.resolve()
    if not campaign_dir.is_dir():
        raise FileNotFoundError(f"campaign directory not found: {campaign_dir}")

    bundle_name = f"{campaign_dir.name}_publication.tar.gz"
    out = output_path or (campaign_dir / bundle_name)

    manifest: dict[str, Any] = {
        "schema_version": "1.0",
        "campaign_id": campaign_dir.name,
        "mrf_version": mrf_version(),
        "provenance": collect_provenance(include_packages=True),
        "files": [],
    }

    with tarfile.open(out, "w:gz") as tar:
        for path in sorted(campaign_dir.rglob("*")):
            if not path.is_file():
                continue
            if path.name.endswith(".tar.gz"):
                continue
            rel = path.relative_to(campaign_dir)
            tar.add(path, arcname=str(rel))
            try:
                rel_repo = str(path.relative_to(_REPO_ROOT))
            except ValueError:
                rel_repo = str(path)
            manifest["files"].append({"path": rel_repo, "sha256": file_sha256(path)})

        manifest_bytes = json.dumps(manifest, indent=2, sort_keys=True).encode("utf-8")
        import io

        info = tarfile.TarInfo(name="publication_manifest.json")
        info.size = len(manifest_bytes)
        tar.addfile(info, io.BytesIO(manifest_bytes))

    return out


def copy_publication_readme(campaign_dir: Path) -> Path:
    """Ensure README includes interpretation guidance."""
    readme = campaign_dir / "README.md"
    if not readme.is_file():
        return readme
    text = readme.read_text(encoding="utf-8")
    if "## Interpretation" in text:
        return readme
    appendix = (
        "\n## Interpretation\n\n"
        "- Inferential claims require the campaign's configured min_n "
        "(freeze stochastic tier: offline n=100, live H8 n=30). Below that, mark partial.\n"
        "- `human`/`oracle` is n=1 scripted path and is excluded from KW/MWU.\n"
        "- Hypothesis mapping: `experiments/protocols/confirmatory_v3_0_0.yaml` "
        "and `results/report/`.\n"
        "- Raw step logs are under `episodes/*/events.jsonl` when promoted.\n"
    )
    readme.write_text(text.rstrip() + appendix, encoding="utf-8")
    return readme
