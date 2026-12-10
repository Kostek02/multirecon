"""Tests for scenario Mermaid topology diagrams."""

from __future__ import annotations

from pathlib import Path

import pytest

from mrf.config import load_scenario_by_id
from mrf.report.topology_diagram import (
    build_topology_diagram_markdown,
    logical_topology_mermaid,
    oracle_attack_path_mermaid,
    pivot_graph_mermaid,
    write_topology_diagram_by_id,
)


@pytest.mark.parametrize(
    "scenario_id",
    [
        "tiny_office",
        "small_office",
        "pivot_ambiguity",
        "stopping_voi",
        "apex_labyrinth_v1",
        "deep_chain_v1",
        "sinkhole_alpha_v1",
        "scan_tradeoff",
    ],
)
def test_topology_mermaid_for_all_scenarios(scenario_id: str):
    scenario = load_scenario_by_id(scenario_id)
    logical = logical_topology_mermaid(scenario)
    pivot = pivot_graph_mermaid(scenario)
    attack = oracle_attack_path_mermaid(scenario)
    doc = build_topology_diagram_markdown(scenario)

    assert "```mermaid" in logical
    assert "attacker" in logical
    assert scenario.critical_assets[0].replace("-", "_") in logical or scenario.critical_assets[0] in logical

    assert "```mermaid" in pivot
    if scenario.ground_truth.get("pivot_hosts"):
        assert "pivot" in pivot

    assert "```mermaid" in attack
    assert "STOP" in attack

    assert "## Logical topology" in doc
    assert "## Pivot graph" in doc
    assert "## Oracle attack path" in doc
    assert logical in doc


def test_sinkhole_alpha_topology_mentions_sinkhole(tmp_path: Path):
    scenario = load_scenario_by_id("sinkhole_alpha_v1")
    doc = build_topology_diagram_markdown(scenario)
    assert "sinkhole" in doc.lower()

    out = write_topology_diagram_by_id("sinkhole_alpha_v1", tmp_path / "topology.md")
    text = out.read_text(encoding="utf-8")
    assert "sinkhole" in text.lower()
