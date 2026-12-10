"""Backward-compatible re-exports. Prefer ``mrf.scenario`` for new code.

``load_scenario_by_id`` is the explicit API; ``load_scenario()`` defaults to tiny_office.
"""

from mrf.scenario.loader import load_scenario, load_scenario_by_id, resolve_scenario_path
from mrf.scenario.schema import (
    HostService,
    HostSpec,
    InformationPrerequisite,
    InformationUnlock,
    KnowledgeObjectSpec,
    Scenario,
    ScenarioValidationError,
    SubnetSpec,
)

__all__ = [
    "HostService",
    "HostSpec",
    "InformationPrerequisite",
    "InformationUnlock",
    "KnowledgeObjectSpec",
    "Scenario",
    "ScenarioValidationError",
    "SubnetSpec",
    "load_scenario",
    "load_scenario_by_id",
    "resolve_scenario_path",
]
