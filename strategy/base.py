"""Strategy interface for recon policies.

``select_action`` gets StepResult / EnvState / Scenario; don't mutate state or
call scans. Stay within observations + valid_actions — no critical_assets /
ground_truth.
"""

from __future__ import annotations

from abc import ABC, abstractmethod

from envs.action import Action
from envs.state import EnvState
from envs.types import StepResult
from mrf.config import Scenario


class Strategy(ABC):
    """Reconnaissance policy — independent variable in experiments.

    ``select_action`` receives the latest ``StepResult`` (includes observation),
    full ``EnvState``, and ``Scenario``. Must not mutate state or invoke scans directly.
  """

    name: str

    @abstractmethod
    def select_action(
        self,
        step_result: StepResult,
        state: EnvState,
        scenario: Scenario,
    ) -> Action:
        """Choose the next action given the latest step result and env state."""
