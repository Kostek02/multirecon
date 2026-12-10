"""DQN agent — masked action selection and learning updates."""

from __future__ import annotations

import copy
import random
from dataclasses import dataclass
from typing import Any

from envs.action import Action, valid_actions
from envs.observation import observation_size
from envs.state import EnvState
from envs.types import StepResult
from mrf.config import Scenario
from mrf.rl.action_encoding import action_feature_dim, encode_action
from mrf.rl.dqn_network import QNetwork, require_torch
from mrf.rl.replay_buffer import ReplayBuffer, Transition


@dataclass
class DQNSelectionContext:
    """Q-value selection context for logging and decision traces."""

    greedy_q: float
    runner_up_q: float
    margin: float
    ranked_actions: list[dict[str, Any]]
    unseen_state: bool = False


class DQNAgent:
    """Deep Q-Network agent with target network and action masking."""

    def __init__(
        self,
        scenario: Scenario,
        *,
        observation_encoder: str = "obs_v1",
        hidden_dim: int = 128,
        gamma: float = 0.95,
        learning_rate: float = 1e-3,
        target_sync_every: int = 100,
        double_dqn: bool = False,
    ) -> None:
        self.scenario = scenario
        self.observation_encoder = observation_encoder
        self.obs_dim = observation_size(scenario, encoder_id=observation_encoder)
        self.action_feat_dim = action_feature_dim(scenario)
        self.gamma = gamma
        self.learning_rate = learning_rate
        self.target_sync_every = target_sync_every
        self.double_dqn = double_dqn
        self._update_count = 0

        self.q_net = QNetwork(self.obs_dim, self.action_feat_dim, hidden_dim=hidden_dim)
        self.target_net = QNetwork(self.obs_dim, self.action_feat_dim, hidden_dim=hidden_dim)
        self._sync_target()

        torch_mod = require_torch()
        import torch.optim as optim

        self.optimizer = optim.Adam(self.q_net.parameters(), lr=learning_rate)
        self._torch = torch_mod
        self._last_context: DQNSelectionContext | None = None

    def _sync_target(self) -> None:
        self.target_net.load_state_dict(self.q_net.state_dict())

    def _obs_vector(self, observation: list[int] | list[float]) -> list[float]:
        return [float(v) for v in observation]

    def score_actions(
        self,
        observation: list[int] | list[float],
        candidates: list[Action],
        *,
        use_target: bool = False,
    ) -> list[tuple[Action, float]]:
        net = self.target_net if use_target else self.q_net
        obs = self._obs_vector(observation)
        scored: list[tuple[Action, float]] = []
        for action in candidates:
            feat = encode_action(action, self.scenario)
            q = net.score(obs, feat)
            scored.append((action, q))
        return scored

    def select_action(
        self,
        observation: list[int] | list[float],
        candidates: list[Action],
        epsilon: float,
        rng: random.Random,
    ) -> Action:
        if epsilon > 0 and rng.random() < epsilon:
            action = rng.choice(candidates)
            self._last_context = DQNSelectionContext(
                greedy_q=0.0,
                runner_up_q=0.0,
                margin=0.0,
                ranked_actions=[],
            )
            return action

        scored = self.score_actions(observation, candidates)
        scored.sort(key=lambda x: x[1], reverse=True)
        best_action, best_q = scored[0]
        runner_up_q = scored[1][1] if len(scored) > 1 else best_q
        ranked = [
            {
                "action": {"type": a.type.value, "target_subnet": a.target_subnet, "target_host": a.target_host},
                "q": round(q, 4),
            }
            for a, q in scored[:5]
        ]
        self._last_context = DQNSelectionContext(
            greedy_q=round(best_q, 4),
            runner_up_q=round(runner_up_q, 4),
            margin=round(best_q - runner_up_q, 4),
            ranked_actions=ranked,
        )
        return best_action

    def selection_context_dict(self) -> dict[str, Any]:
        ctx = self._last_context
        if ctx is None:
            return {}
        return {
            "greedy_q": ctx.greedy_q,
            "runner_up_q": ctx.runner_up_q,
            "margin": ctx.margin,
            "ranked_actions": ctx.ranked_actions,
            "unseen_state": ctx.unseen_state,
            "value_estimate": ctx.greedy_q,
            "observation_encoder": self.observation_encoder,
        }

    def learn(self, buffer: ReplayBuffer, batch_size: int) -> float | None:
        """Perform one gradient step; return mean loss or None if buffer too small."""
        if len(buffer) < batch_size:
            return None

        transitions = buffer.sample(batch_size)
        torch_mod = self._torch

        states, actions, rewards, next_states, dones = [], [], [], [], []
        next_max_qs: list[float] = []

        for tr in transitions:
            states.append(tr.obs + tr.action_feat)
            actions.append(tr.action_feat)
            rewards.append(tr.reward)
            next_states.append(tr.next_obs)
            dones.append(float(tr.done))

            if tr.done or not tr.next_action_feats:
                next_max_qs.append(0.0)
            elif self.double_dqn:
                online_qs = [
                    (feat, self.q_net.score(tr.next_obs, feat)) for feat in tr.next_action_feats
                ]
                best_feat = max(online_qs, key=lambda x: x[1])[0]
                next_max_qs.append(self.target_net.score(tr.next_obs, best_feat))
            else:
                next_qs = [
                    self.target_net.score(tr.next_obs, feat) for feat in tr.next_action_feats
                ]
                next_max_qs.append(max(next_qs))

        state_action_batch = torch_mod.tensor(states, dtype=torch_mod.float32)
        rewards_t = torch_mod.tensor(rewards, dtype=torch_mod.float32)
        next_max_t = torch_mod.tensor(next_max_qs, dtype=torch_mod.float32)
        dones_t = torch_mod.tensor(dones, dtype=torch_mod.float32)

        self.q_net.train()
        current_q = self.q_net.score_batch(state_action_batch, None)
        target_q = rewards_t + self.gamma * next_max_t * (1.0 - dones_t)

        loss = torch_mod.nn.functional.mse_loss(current_q, target_q)
        self.optimizer.zero_grad()
        loss.backward()
        grad_norm = 0.0
        for param in self.q_net.parameters():
            if param.grad is not None:
                grad_norm += float(param.grad.data.norm(2).item()) ** 2
        grad_norm = grad_norm**0.5
        self.optimizer.step()
        self._last_grad_norm = grad_norm

        self._update_count += 1
        if self._update_count % self.target_sync_every == 0:
            self._sync_target()

        return float(loss.item())

    def build_transition(
        self,
        obs: list[int] | list[float],
        action: Action,
        reward: float,
        next_obs: list[int] | list[float],
        next_state: EnvState,
        *,
        done: bool,
    ) -> Transition:
        next_candidates = valid_actions(next_state, self.scenario) if not done else []
        return Transition(
            obs=self._obs_vector(obs),
            action_feat=encode_action(action, self.scenario),
            reward=reward,
            next_obs=self._obs_vector(next_obs),
            next_action_feats=tuple(
                encode_action(a, self.scenario) for a in next_candidates
            ),
            done=done,
        )

    def to_metadata(self) -> dict[str, Any]:
        return {
            "observation_encoder": self.observation_encoder,
            "obs_dim": self.obs_dim,
            "action_feat_dim": self.action_feat_dim,
            "gamma": self.gamma,
            "learning_rate": self.learning_rate,
            "target_sync_every": self.target_sync_every,
            "double_dqn": self.double_dqn,
        }

    @classmethod
    def from_metadata(
        cls,
        scenario: Scenario,
        metadata: dict[str, Any],
        *,
        hidden_dim: int | None = None,
    ) -> DQNAgent:
        hp = metadata.get("hyperparameters", {})
        agent = cls(
            scenario,
            observation_encoder=metadata.get(
                "observation_encoder", hp.get("observation_encoder", "obs_v1")
            ),
            hidden_dim=int(hp.get("hidden_dim", hidden_dim or 128)),
            gamma=float(hp.get("gamma", metadata.get("gamma", 0.95))),
            learning_rate=float(hp.get("learning_rate", metadata.get("learning_rate", 1e-3))),
            target_sync_every=int(hp.get("target_sync_every", metadata.get("target_sync_every", 100))),
            double_dqn=bool(hp.get("double_dqn", metadata.get("double_dqn", False))),
        )
        return agent
