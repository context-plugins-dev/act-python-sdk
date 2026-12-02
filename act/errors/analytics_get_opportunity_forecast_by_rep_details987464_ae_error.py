from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AnalyticsGetOpportunityForecastByRepDetails987464AeErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AnalyticsGetOpportunityForecastByRepDetails987464AeError:
    def map(self, status_code: int, content: bytes) -> AnalyticsGetOpportunityForecastByRepDetails987464AeErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


analytics_get_opportunity_forecast_by_rep_details987464_ae_error_mapper: Final[
    ErrorMapper[AnalyticsGetOpportunityForecastByRepDetails987464AeErrorBody]
] = _AnalyticsGetOpportunityForecastByRepDetails987464AeError()
