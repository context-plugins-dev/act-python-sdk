from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AnalyticsGetOpportunityForecastByProduct6A5F800EErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AnalyticsGetOpportunityForecastByProduct6A5F800EError:
    def map(self, status_code: int, content: bytes) -> AnalyticsGetOpportunityForecastByProduct6A5F800EErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


analytics_get_opportunity_forecast_by_product6_a5_f800_e_error_mapper: Final[
    ErrorMapper[AnalyticsGetOpportunityForecastByProduct6A5F800EErrorBody]
] = _AnalyticsGetOpportunityForecastByProduct6A5F800EError()
