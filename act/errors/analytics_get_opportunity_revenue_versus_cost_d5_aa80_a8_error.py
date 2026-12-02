from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AnalyticsGetOpportunityRevenueVersusCostD5Aa80A8ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AnalyticsGetOpportunityRevenueVersusCostD5Aa80A8Error:
    def map(self, status_code: int, content: bytes) -> AnalyticsGetOpportunityRevenueVersusCostD5Aa80A8ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


analytics_get_opportunity_revenue_versus_cost_d5_aa80_a8_error_mapper: Final[
    ErrorMapper[AnalyticsGetOpportunityRevenueVersusCostD5Aa80A8ErrorBody]
] = _AnalyticsGetOpportunityRevenueVersusCostD5Aa80A8Error()
