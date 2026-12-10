"""VoI engine tests."""

from __future__ import annotations

from envs.state import EnvState
from envs.voi.engine import best_action_by_voi, score_legal_actions
from mrf.scenario.loader import load_scenario_by_id
from strategy.voi_greedy import VoIGreedyStrategy


def test_voi_scores_for_legal_actions():
    scenario = load_scenario_by_id("tiny_office_v2")
    state = EnvState.initial(scenario)
    scores = score_legal_actions(state, scenario)
    assert scores
    assert any(not k.startswith("stop:") for k in scores)


def test_voi_greedy_selects_action():
    scenario = load_scenario_by_id("tiny_office_v2")
    state = EnvState.initial(scenario)
    from envs.multirecon_env import MultiReconEnv

    env = MultiReconEnv(scenario_id="tiny_office_v2", log_runs=False, observation_encoder="obs_v3")
    try:
        result = env.reset()
        strategy = VoIGreedyStrategy()
        action = strategy.select_action(result, env.state, env.scenario)
        assert action is not None
    finally:
        env.close()
