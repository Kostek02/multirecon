"""WP1: distractor pressure via distinct scan fixtures (tiny_office, small_office)."""

from envs.action import Action, ActionType
from envs.multirecon_env import MultiReconEnv
from mrf.benchmark.validate import validate_benchmark
from mrf.config import load_scenario_by_id


def test_tiny_office_host_discovery_omits_distractor_printer():
    env = MultiReconEnv(
        scenario_id="tiny_office",
        log_runs=False,
        backend_mode="offline_fixture",
        seed=1,
    )
    try:
        env.reset()
        result = env.step(Action(type=ActionType.HOST_DISCOVERY, target_subnet="dmz"))
        assert not result.metadata.get("invalid")
        ips = env.state.knowledge.discovered_hosts if env.state else {}
        assert "10.10.1.11" in ips
        assert "10.10.1.12" in ips
        assert "10.10.1.13" not in ips
    finally:
        env.close()


def test_tiny_office_service_scan_reveals_distractor():
    env = MultiReconEnv(
        scenario_id="tiny_office",
        log_runs=False,
        backend_mode="offline_fixture",
        seed=1,
    )
    try:
        env.reset()
        result = env.step(Action(type=ActionType.SERVICE_SCAN, target_subnet="dmz"))
        assert not result.metadata.get("invalid")
        ips = env.state.knowledge.discovered_hosts if env.state else {}
        assert "10.10.1.13" in ips
    finally:
        env.close()


def test_tiny_office_no_distractor_validator_warning():
    result = validate_benchmark(load_scenario_by_id("tiny_office"))
    codes = {w.code for w in result.warnings}
    assert "distractor_ineffective" not in codes


def test_small_office_dmz_service_scan_reveals_ftp_decoy():
    env = MultiReconEnv(
        scenario_id="small_office",
        log_runs=False,
        backend_mode="offline_fixture",
        seed=1,
    )
    try:
        env.reset()
        result = env.step(Action(type=ActionType.SERVICE_SCAN, target_subnet="dmz"))
        assert not result.metadata.get("invalid")
        ips = env.state.knowledge.discovered_hosts if env.state else {}
        assert "10.20.1.13" in ips  # ftp01 distractor visible
        assert "10.20.1.12" in ips  # jump01 pivot
    finally:
        env.close()


def test_small_office_pivot_blocked_on_ftp_distractor():
    env = MultiReconEnv(
        scenario_id="small_office",
        log_runs=False,
        backend_mode="offline_fixture",
        seed=1,
    )
    try:
        env.reset()
        env.step(Action(type=ActionType.SERVICE_SCAN, target_subnet="dmz"))
        result = env.step(Action(type=ActionType.PIVOT, target_host="ftp01"))
        assert result.metadata.get("blocked") or result.metadata.get("invalid")
        assert env.state is not None
        reach = env.state.reachability
        assert reach is not None
        assert "user_lan" not in reach.reachable_subnets
    finally:
        env.close()


def test_small_office_pivot_succeeds_on_jump01():
    env = MultiReconEnv(
        scenario_id="small_office",
        log_runs=False,
        backend_mode="offline_fixture",
        seed=1,
    )
    try:
        env.reset()
        env.step(Action(type=ActionType.SERVICE_SCAN, target_subnet="dmz"))
        result = env.step(Action(type=ActionType.PIVOT, target_host="jump01"))
        assert not result.metadata.get("blocked")
        assert not result.metadata.get("invalid")
        reach = env.state.reachability if env.state else None
        assert reach is not None
        assert "user_lan" in reach.reachable_subnets
    finally:
        env.close()


def test_small_office_no_distractor_validator_warning():
    result = validate_benchmark(load_scenario_by_id("small_office"))
    codes = {w.code for w in result.warnings}
    assert "distractor_ineffective" not in codes
