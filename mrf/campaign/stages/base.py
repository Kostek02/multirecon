"""Campaign stage protocol and shared types."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Protocol

from mrf.campaign.context import CampaignContext


@dataclass
class StageResult:
    status: str  # complete | skipped | failed | partial
    message: str = ""
    warnings: list[str] = field(default_factory=list)


class CampaignStage(Protocol):
    name: str

    def run(self, ctx: CampaignContext) -> StageResult: ...
