"""Tests for versioned observation encoders."""

from __future__ import annotations

import pytest

from envs.encoders import (
    DEFAULT_OBSERVATION_ENCODER,
    encode_observation,
    get_observation_encoder,
    observation_size,
)
from envs.observation import knowledge_to_observation
from envs.state import EnvState
from mrf.config import load_scenario_by_id


@pytest.mark.parametrize("scenario_id", ["tiny_office", "small_office"])
def test_obs_v1_matches_legacy_observation(scenario_id: str) -> None:
    scenario = load_scenario_by_id(scenario_id)
    state = EnvState.initial(scenario)
    reachability = state.reachability
    assert reachability is not None

    legacy = knowledge_to_observation(
        state.knowledge, scenario, reachability, encoder_id="obs_v1"
    )
    encoded = encode_observation(
        state.knowledge, scenario, reachability, encoder_id="obs_v1", env_state=state
    )
    assert legacy == encoded
    assert all(isinstance(v, int) for v in legacy)
    assert len(legacy) == observation_size(scenario, encoder_id="obs_v1")


def test_obs_v2_richer_than_v1() -> None:
    scenario = load_scenario_by_id("tiny_office")
    state = EnvState.initial(scenario)
    reachability = state.reachability
    assert reachability is not None

    v1 = encode_observation(
        state.knowledge, scenario, reachability, encoder_id="obs_v1", env_state=state
    )
    v2 = encode_observation(
        state.knowledge, scenario, reachability, encoder_id="obs_v2", env_state=state
    )
    assert len(v2) > len(v1)
    assert all(isinstance(v, float) for v in v2)
    assert len(v2) == observation_size(scenario, encoder_id="obs_v2")


def test_default_encoder_is_obs_v1() -> None:
    assert get_observation_encoder().id == DEFAULT_OBSERVATION_ENCODER
    assert DEFAULT_OBSERVATION_ENCODER == "obs_v1"


def test_unknown_encoder_raises() -> None:
    with pytest.raises(ValueError, match="unknown observation_encoder"):
        get_observation_encoder("obs_v99")
