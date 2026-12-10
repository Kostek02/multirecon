"""Confirmatory protocol v2 structure."""

import yaml

_PROTOCOL_V2 = "experiments/protocols/confirmatory_v2_0_0.yaml"


def test_confirmatory_protocol_v2_structure():
    raw = yaml.safe_load(open(_PROTOCOL_V2, encoding="utf-8").read())
    protocol = raw["protocol"]
    assert protocol["version"] == "2.0.0"
    assert protocol["supersedes"] == "confirmatory_v1_0_1"
    assert "stochastic" in protocol["tier_policy"]
    assert protocol["seed_policy"]["stochastic_strategies"]["confirmatory_seeds"] == "1..30"
    must_run = [c["id"] for c in protocol["confirmatory_campaigns"]["must_run"]]
    assert "exp05_constructs_stopping_voi" in must_run
    assert "exp06_generalisation_holdout" in must_run
    assert "exp08_sim_to_real_small_office" in must_run
