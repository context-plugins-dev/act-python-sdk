from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AnalyticsGetCampaignSent4B94D20EErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AnalyticsGetCampaignSent4B94D20EError:
    def map(self, status_code: int, content: bytes) -> AnalyticsGetCampaignSent4B94D20EErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


analytics_get_campaign_sent4_b94_d20_e_error_mapper: Final[
    ErrorMapper[AnalyticsGetCampaignSent4B94D20EErrorBody]
] = _AnalyticsGetCampaignSent4B94D20EError()
