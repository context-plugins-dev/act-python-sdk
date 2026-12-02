from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

MarketingAutomationsGetCampaignResults2Dd93C76ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _MarketingAutomationsGetCampaignResults2Dd93C76Error:
    def map(self, status_code: int, content: bytes) -> MarketingAutomationsGetCampaignResults2Dd93C76ErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


marketing_automations_get_campaign_results2_dd93_c76_error_mapper: Final[
    ErrorMapper[MarketingAutomationsGetCampaignResults2Dd93C76ErrorBody]
] = _MarketingAutomationsGetCampaignResults2Dd93C76Error()
