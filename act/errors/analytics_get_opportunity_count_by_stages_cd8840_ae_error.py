from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AnalyticsGetOpportunityCountByStagesCd8840AeErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AnalyticsGetOpportunityCountByStagesCd8840AeError:
    def map(self, status_code: int, content: bytes) -> AnalyticsGetOpportunityCountByStagesCd8840AeErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


analytics_get_opportunity_count_by_stages_cd8840_ae_error_mapper: Final[
    ErrorMapper[AnalyticsGetOpportunityCountByStagesCd8840AeErrorBody]
] = _AnalyticsGetOpportunityCountByStagesCd8840AeError()
