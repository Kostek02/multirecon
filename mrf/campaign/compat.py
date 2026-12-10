"""Legacy experiment YAML → CampaignConfig adapter."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from mrf.campaign.config import CampaignConfig, CampaignConfigError, OutputSpec
from mrf.experiment.config import ExperimentConfigError, load_experiment_config

_REPO_ROOT = Path(__file__).resolve().parents[2]


def experiment_to_campaign(raw: dict[str, Any], config_path: Path) -> CampaignConfig:
    """Wrap a legacy experiment-only YAML as CampaignConfig with flat layout."""
    del raw  # loader reads from path
    try:
        exp = load_experiment_config(config_path)
    except ExperimentConfigError as exc:
        raise CampaignConfigError(str(exc)) from exc

    backends = exp.backends or (exp.backend_mode,)

    return CampaignConfig(
        id=exp.id,
        scenario_id=exp.scenario_id,
        backends=backends,
        strategies=exp.runs,
        source_path=config_path,
        phase=exp.campaign_phase,
        protocol_path=exp.protocol_path,
        repeat=exp.repeat,
        layout="legacy",
        campaign_schema="1.0",
        outputs=OutputSpec(root=_REPO_ROOT / "results"),
    )
