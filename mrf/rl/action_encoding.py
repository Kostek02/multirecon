"""Fixed-size action feature vectors for DQN Q(s, a) scoring."""

from __future__ import annotations

from envs.action import Action, ActionType
from mrf.config import Scenario


def action_feature_dim(scenario: Scenario) -> int:
    """Dimension of the action feature vector for a scenario."""
    return len(ActionType) + len(scenario.subnets) + len(scenario.hosts)


def encode_action(action: Action, scenario: Scenario) -> list[float]:
    """Encode a parameterized action as a fixed-size float vector."""
    features: list[float] = [0.0] * action_feature_dim(scenario)
    type_index = list(ActionType).index(action.type)
    features[type_index] = 1.0

    subnet_offset = len(ActionType)
    if action.target_subnet:
        subnet_ids = [s.id for s in scenario.subnets]
        if action.target_subnet in subnet_ids:
            features[subnet_offset + subnet_ids.index(action.target_subnet)] = 1.0

    host_offset = subnet_offset + len(scenario.subnets)
    if action.target_host:
        host_ids = [h.id for h in scenario.hosts]
        if action.target_host in host_ids:
            features[host_offset + host_ids.index(action.target_host)] = 1.0

    return features
