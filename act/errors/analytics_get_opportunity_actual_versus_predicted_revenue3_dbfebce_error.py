from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AnalyticsGetOpportunityActualVersusPredictedRevenue3DbfebceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AnalyticsGetOpportunityActualVersusPredictedRevenue3DbfebceError:
    def map(
        self, status_code: int, content: bytes
    ) -> AnalyticsGetOpportunityActualVersusPredictedRevenue3DbfebceErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


analytics_get_opportunity_actual_versus_predicted_revenue3_dbfebce_error_mapper: Final[
    ErrorMapper[AnalyticsGetOpportunityActualVersusPredictedRevenue3DbfebceErrorBody]
] = _AnalyticsGetOpportunityActualVersusPredictedRevenue3DbfebceError()
