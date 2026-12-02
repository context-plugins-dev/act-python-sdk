from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AnalyticsGetOpportunityForecastByProductDetailsE8Be0Dd8ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AnalyticsGetOpportunityForecastByProductDetailsE8Be0Dd8Error:
    def map(self, status_code: int, content: bytes) -> AnalyticsGetOpportunityForecastByProductDetailsE8Be0Dd8ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


analytics_get_opportunity_forecast_by_product_details_e8_be0_dd8_error_mapper: Final[
    ErrorMapper[AnalyticsGetOpportunityForecastByProductDetailsE8Be0Dd8ErrorBody]
] = _AnalyticsGetOpportunityForecastByProductDetailsE8Be0Dd8Error()
