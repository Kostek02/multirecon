"""Tests for provenance metadata."""

from __future__ import annotations

from pathlib import Path

from mrf.logging.provenance import collect_provenance, file_sha256, mrf_version


def test_mrf_version_matches_package():
    assert mrf_version() == "1.0.0"


def test_file_sha256_stable(tmp_path: Path):
    path = tmp_path / "data.txt"
    path.write_text("hello", encoding="utf-8")
    digest = file_sha256(path)
    assert len(digest) == 64
    assert digest == file_sha256(path)


def test_collect_provenance_includes_packages():
    block = collect_provenance(include_packages=True)
    assert block["mrf_version"]
    assert "package_versions" in block
    assert "pyyaml" in block["package_versions"]
    assert "git_dirty_tree" in block
    assert isinstance(block["git_dirty_tree"], bool)
