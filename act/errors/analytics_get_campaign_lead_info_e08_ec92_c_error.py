from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AnalyticsGetCampaignLeadInfoE08Ec92CErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AnalyticsGetCampaignLeadInfoE08Ec92CError:
    def map(self, status_code: int, content: bytes) -> AnalyticsGetCampaignLeadInfoE08Ec92CErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


analytics_get_campaign_lead_info_e08_ec92_c_error_mapper: Final[
    ErrorMapper[AnalyticsGetCampaignLeadInfoE08Ec92CErrorBody]
] = _AnalyticsGetCampaignLeadInfoE08Ec92CError()
