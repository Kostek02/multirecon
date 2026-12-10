"""WP3: confirmatory protocol schema and dissertation campaign binding."""

import yaml

from mrf.benchmark.validate import validate_protocol_conformance
from mrf.campaign.config import load_campaign_config

_PROTOCOL_V1 = "experiments/protocols/confirmatory_v1_0_1.yaml"
_PROTOCOL_V2 = "experiments/protocols/confirmatory_v2_0_0.yaml"


def test_confirmatory_protocol_structure():
    raw = yaml.safe_load(open(_PROTOCOL_V1, encoding="utf-8").read())
    protocol = raw["protocol"]
    assert protocol["instrumentation_schema"] == "1.2"
    assert protocol["version"] == "1.0.1"
    assert "H3" in protocol["hypotheses"]
    assert protocol["live_replication"]["mandatory"] is True
    assert "enterprise" in protocol["excluded_tiers"]
    assert "scoped_claims" in protocol["live_replication"]


def test_dissertation_experiments_reference_v3_protocol():
    for path in (
        "experiments/dissertation/EXP01_Reconnaissance_Foundations/campaign.yaml",
        "experiments/dissertation/EXP05_Reconnaissance_Constructs/stopping_voi.yaml",
        "experiments/dissertation/EXP05_Reconnaissance_Constructs/information_dependency_v2.yaml",
    ):
        cfg = load_campaign_config(path)
        assert cfg.phase == "confirmatory"
        assert cfg.protocol_path is not None
        assert cfg.protocol_path.name == "confirmatory_v3_0_0.yaml"
    idrf = load_campaign_config(
        "experiments/dissertation/EXP05_Reconnaissance_Constructs/information_dependency_v2.yaml"
    )
    assert idrf.scenario_id == "information_dependency_v2"
    assert idrf.training is not None
    assert idrf.training.policy == "never"


def test_pilot_experiments_are_exploratory_by_default():
    cfg = load_campaign_config("experiments/campaigns/smoke/tiny_office_smoke.yaml")
    assert cfg.phase == "exploratory"


def test_protocol_requires_live_arm():
    raw = yaml.safe_load(open(_PROTOCOL_V1, encoding="utf-8").read())
    live = raw["protocol"]["live_replication"]
    assert live["experiment"].endswith("small_office_live_replication_v1.yaml")
    assert "heuristic" in live["strategies"]
    assert "q_learning" in live["strategies"]


def test_v2_protocol_scenario_shas_match_frozen_registry():
    issues = validate_protocol_conformance(_PROTOCOL_V2)
    codes = {i.code for i in issues}
    assert "protocol_scenario_sha_mismatch" not in codes
    assert "protocol_checkpoint_sha_mismatch" not in codes
    assert "protocol_checkpoint_missing" not in codes
