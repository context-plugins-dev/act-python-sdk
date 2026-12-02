from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AnalyticsGetCampaignResults0F89Cfc0ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AnalyticsGetCampaignResults0F89Cfc0Error:
    def map(self, status_code: int, content: bytes) -> AnalyticsGetCampaignResults0F89Cfc0ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


analytics_get_campaign_results0_f89_cfc0_error_mapper: Final[
    ErrorMapper[AnalyticsGetCampaignResults0F89Cfc0ErrorBody]
] = _AnalyticsGetCampaignResults0F89Cfc0Error()
