"""Versioned observation encoders — selectable independent variable."""

from __future__ import annotations

from envs.encoders.base import (
    DEFAULT_OBSERVATION_ENCODER,
    SUPPORTED_OBSERVATION_ENCODERS,
    ObservationEncoder,
    ObservationVector,
)
from envs.encoders.obs_v1 import ObsV1Encoder
from envs.encoders.obs_v2 import ObsV2Encoder
from envs.encoders.obs_v3 import ObsV3Encoder

_ENCODERS: dict[str, ObservationEncoder] = {
    ObsV1Encoder.id: ObsV1Encoder(),
    ObsV2Encoder.id: ObsV2Encoder(),
    ObsV3Encoder.id: ObsV3Encoder(),
}


def get_observation_encoder(encoder_id: str | None = None) -> ObservationEncoder:
    """Return a registered observation encoder (default obs_v1)."""
    key = encoder_id or DEFAULT_OBSERVATION_ENCODER
    encoder = _ENCODERS.get(key)
    if encoder is None:
        supported = ", ".join(sorted(_ENCODERS))
        raise ValueError(f"unknown observation_encoder {key!r}; supported: {supported}")
    return encoder


def encode_observation(
    state,
    scenario,
    reachability=None,
    *,
    encoder_id: str | None = None,
    env_state=None,
) -> ObservationVector:
    """Encode env knowledge into an observation vector."""
    encoder = get_observation_encoder(encoder_id)
    return encoder.encode(state, scenario, reachability, env_state=env_state)


def observation_size(scenario, *, encoder_id: str | None = None) -> int:
    """Return fixed observation dimension for scenario + encoder."""
    return get_observation_encoder(encoder_id).size(scenario)


def observation_encoder_metadata(encoder_id: str | None = None) -> dict[str, str]:
    """Provenance block for manifests and checkpoints."""
    return get_observation_encoder(encoder_id).metadata()


__all__ = [
    "DEFAULT_OBSERVATION_ENCODER",
    "SUPPORTED_OBSERVATION_ENCODERS",
    "ObservationEncoder",
    "ObservationVector",
    "encode_observation",
    "get_observation_encoder",
    "observation_encoder_metadata",
    "observation_size",
]
