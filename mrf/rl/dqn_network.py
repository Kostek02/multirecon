"""PyTorch Q-network for masked DQN over parameterized actions."""

from __future__ import annotations

try:
    import torch
    import torch.nn as nn
except ImportError:  # pragma: no cover - optional dependency
    torch = None  # type: ignore[assignment]
    nn = None  # type: ignore[assignment]


def require_torch():
    if torch is None:
        raise ImportError(
            "PyTorch is required for DQN. Install with: pip install multirecon[torch]"
        )
    return torch


class QNetwork:
    """Q(s, a) scorer — concatenates observation and action features."""

    def __init__(
        self,
        obs_dim: int,
        action_feat_dim: int,
        *,
        hidden_dim: int = 128,
    ) -> None:
        torch_mod = require_torch()
        self.obs_dim = obs_dim
        self.action_feat_dim = action_feat_dim
        self.hidden_dim = hidden_dim
        input_dim = obs_dim + action_feat_dim

        class _Net(nn.Module):
            def __init__(self) -> None:
                super().__init__()
                self.layers = nn.Sequential(
                    nn.Linear(input_dim, hidden_dim),
                    nn.ReLU(),
                    nn.Linear(hidden_dim, hidden_dim),
                    nn.ReLU(),
                    nn.Linear(hidden_dim, 1),
                )

            def forward(self, x: torch_mod.Tensor) -> torch_mod.Tensor:
                return self.layers(x).squeeze(-1)

        self._net = _Net()
        self._device = torch_mod.device("cpu")

    @property
    def net(self):
        return self._net

    def to(self, device) -> QNetwork:
        self._device = device
        self._net.to(device)
        return self

    def parameters(self):
        return self._net.parameters()

    def state_dict(self):
        return self._net.state_dict()

    def load_state_dict(self, state_dict) -> None:
        self._net.load_state_dict(state_dict)

    def train(self, mode: bool = True) -> None:
        self._net.train(mode)

    def eval(self) -> None:
        self._net.eval()

    def score(self, obs_vec: list[float], action_feat: list[float]) -> float:
        """Score a single (observation, action) pair."""
        torch_mod = require_torch()
        self._net.eval()
        with torch_mod.no_grad():
            x = torch_mod.tensor(
                obs_vec + action_feat, dtype=torch_mod.float32, device=self._device
            ).unsqueeze(0)
            return float(self._net(x).item())

    def score_batch(self, obs_batch, action_batch):
        """Score a batch of concatenated [obs || action_feat] vectors."""
        torch_mod = require_torch()
        return self._net(obs_batch)

    def build_input(self, obs_vec: list[float], action_feat: list[float]):
        torch_mod = require_torch()
        return torch_mod.tensor(
            obs_vec + action_feat, dtype=torch_mod.float32, device=self._device
        )
