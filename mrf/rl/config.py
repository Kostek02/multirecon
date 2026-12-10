"""Training YAML configuration."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml

from envs.encoders import DEFAULT_OBSERVATION_ENCODER, SUPPORTED_OBSERVATION_ENCODERS

_REPO_ROOT = Path(__file__).resolve().parents[2]


class TrainingConfigError(ValueError):
    """Raised when training YAML is invalid."""


@dataclass(frozen=True)
class TrainingConfig:
    """Validated offline Q-Learning training definition."""

    id: str
    scenario_id: str
    backend_mode: str
    episodes: int
    seed: int
    checkpoint_out: Path
    hyperparameters: dict[str, Any]
    source_path: Path = field(repr=False, compare=False)
    observation_encoder: str = DEFAULT_OBSERVATION_ENCODER
    learner: str = "q_learning"

    @property
    def alpha(self) -> float:
        return float(self.hyperparameters.get("alpha", 0.1))

    @property
    def gamma(self) -> float:
        return float(self.hyperparameters.get("gamma", 0.95))

    @property
    def epsilon_start(self) -> float:
        return float(self.hyperparameters.get("epsilon_start", 1.0))

    @property
    def epsilon_end(self) -> float:
        return float(self.hyperparameters.get("epsilon_end", 0.05))

    @property
    def epsilon_decay_episodes(self) -> int:
        return int(self.hyperparameters.get("epsilon_decay_episodes", self.episodes))


def load_training_config(path: str | Path) -> TrainingConfig:
    """Load and validate a training YAML file."""
    config_path = Path(path).resolve()
    if not config_path.is_file():
        raise FileNotFoundError(f"training config not found: {config_path}")

    raw = yaml.safe_load(config_path.read_text(encoding="utf-8"))
    if not isinstance(raw, dict):
        raise TrainingConfigError("training file must be a mapping")

    block = raw.get("training")
    if not isinstance(block, dict):
        raise TrainingConfigError("training file requires top-level 'training' key")

    training_id = block.get("id")
    if not training_id or not isinstance(training_id, str):
        raise TrainingConfigError("training.id is required")

    scenario_id = block.get("scenario_id", "tiny_office")
    backend_mode = block.get("backend_mode", "offline_fixture")
    if backend_mode != "offline_fixture":
        raise TrainingConfigError("backend_mode must be offline_fixture")

    episodes = int(block.get("episodes", 0))
    if episodes <= 0:
        raise TrainingConfigError("training.episodes must be positive")

    seed = int(block.get("seed", 42))
    checkpoint_out = Path(block.get("checkpoint_out", f"checkpoints/{training_id}.json"))
    if not checkpoint_out.is_absolute():
        checkpoint_out = (_REPO_ROOT / checkpoint_out).resolve()

    hyperparameters = dict(block.get("hyperparameters", {}))

    observation_encoder = block.get("observation_encoder", DEFAULT_OBSERVATION_ENCODER)
    if observation_encoder not in SUPPORTED_OBSERVATION_ENCODERS:
        raise TrainingConfigError(
            f"unsupported observation_encoder: {observation_encoder!r}; "
            f"supported: {sorted(SUPPORTED_OBSERVATION_ENCODERS)}"
        )

    learner = block.get("learner", "q_learning")
    if learner not in {"q_learning", "dqn"}:
        raise TrainingConfigError(f"unsupported learner: {learner!r}")

    return TrainingConfig(
        id=training_id,
        scenario_id=scenario_id,
        backend_mode=backend_mode,
        episodes=episodes,
        seed=seed,
        checkpoint_out=checkpoint_out,
        hyperparameters=hyperparameters,
        source_path=config_path,
        observation_encoder=str(observation_encoder),
        learner=str(learner),
    )
