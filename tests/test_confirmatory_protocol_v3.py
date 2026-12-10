"""confirmatory_v3_0_0 protocol structure tests."""

from __future__ import annotations

from pathlib import Path

import yaml


def test_confirmatory_v3_exists():
    path = Path("experiments/protocols/confirmatory_v3_0_0.yaml")
    assert path.is_file()
    raw = yaml.safe_load(path.read_text(encoding="utf-8"))
    proto = raw["protocol"]
    assert proto["id"] == "confirmatory_v3_0_0"
    assert "total_info_gain" in proto["endpoint_hierarchy"]["primary"]
    assert proto["matched_coverage_gate"]["threshold"] == 0.95
