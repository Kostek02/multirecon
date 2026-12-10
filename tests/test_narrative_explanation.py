"""Narrative and explanation writer smoke tests."""

from __future__ import annotations

import json
from pathlib import Path

from mrf.experiment.explanation import write_all_episode_explanations
from mrf.experiment.narrative import write_all_episode_narratives
from mrf.logging.schema import SCHEMA_VERSION


def test_fixture_episodes_schema_version():
    root = Path(__file__).parent / "fixtures" / "episodes"
    for name in ("heuristic_s42", "no_recon_s1"):
        manifest = json.loads((root / name / "manifest.json").read_text(encoding="utf-8"))
        assert manifest["schema_version"] in ("1.3", SCHEMA_VERSION)


def test_narrative_and_explanation_writers_on_fixtures():
    root = Path(__file__).parent / "fixtures" / "episodes"
    narratives = write_all_episode_narratives(root)
    explanations = write_all_episode_explanations(root)
    assert narratives
    assert explanations
    for path in narratives + explanations:
        assert path.is_file()
        assert path.read_text(encoding="utf-8").strip()
