from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AnalyticsGetOpportunityForecastByRepF4797D7AErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AnalyticsGetOpportunityForecastByRepF4797D7AError:
    def map(self, status_code: int, content: bytes) -> AnalyticsGetOpportunityForecastByRepF4797D7AErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


analytics_get_opportunity_forecast_by_rep_f4797_d7_a_error_mapper: Final[
    ErrorMapper[AnalyticsGetOpportunityForecastByRepF4797D7AErrorBody]
] = _AnalyticsGetOpportunityForecastByRepF4797D7AError()
