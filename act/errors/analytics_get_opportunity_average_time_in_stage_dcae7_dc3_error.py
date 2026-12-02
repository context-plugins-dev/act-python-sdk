from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AnalyticsGetOpportunityAverageTimeInStageDcae7Dc3ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AnalyticsGetOpportunityAverageTimeInStageDcae7Dc3Error:
    def map(self, status_code: int, content: bytes) -> AnalyticsGetOpportunityAverageTimeInStageDcae7Dc3ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


analytics_get_opportunity_average_time_in_stage_dcae7_dc3_error_mapper: Final[
    ErrorMapper[AnalyticsGetOpportunityAverageTimeInStageDcae7Dc3ErrorBody]
] = _AnalyticsGetOpportunityAverageTimeInStageDcae7Dc3Error()
