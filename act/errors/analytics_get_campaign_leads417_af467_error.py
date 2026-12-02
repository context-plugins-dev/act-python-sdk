from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AnalyticsGetCampaignLeads417Af467ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AnalyticsGetCampaignLeads417Af467Error:
    def map(self, status_code: int, content: bytes) -> AnalyticsGetCampaignLeads417Af467ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


analytics_get_campaign_leads417_af467_error_mapper: Final[
    ErrorMapper[AnalyticsGetCampaignLeads417Af467ErrorBody]
] = _AnalyticsGetCampaignLeads417Af467Error()
