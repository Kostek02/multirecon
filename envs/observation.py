"""Fixed-size observation vectors for tabular Q-Learning and DQN.

Layout is encoder-driven (obs_v1 frozen baseline, obs_v2 rich features).
Observations are recomputable from knowledge state and are intentionally
omitted from ``events.jsonl``.
"""

from __future__ import annotations

from envs.encoders import (
    DEFAULT_OBSERVATION_ENCODER,
    ObservationVector,
    encode_observation,
    get_observation_encoder,
    observation_encoder_metadata,
    observation_size as encoder_observation_size,
)
from envs.knowledge_state import KnowledgeState
from envs.reachability import ReachabilityState
from envs.state import EnvState
from mrf.config import Scenario


def knowledge_to_observation(
    state: KnowledgeState,
    scenario: Scenario,
    reachability: ReachabilityState | None = None,
    *,
    encoder_id: str | None = None,
    env_state: EnvState | None = None,
) -> ObservationVector:
    """Project knowledge state to a fixed-length vector using the selected encoder."""
    return encode_observation(
        state,
        scenario,
        reachability,
        encoder_id=encoder_id or DEFAULT_OBSERVATION_ENCODER,
        env_state=env_state,
    )


def observation_size(scenario: Scenario, *, encoder_id: str | None = None) -> int:
    return encoder_observation_size(scenario, encoder_id=encoder_id)


__all__ = [
    "ObservationVector",
    "DEFAULT_OBSERVATION_ENCODER",
    "get_observation_encoder",
    "knowledge_to_observation",
    "observation_encoder_metadata",
    "observation_size",
]
