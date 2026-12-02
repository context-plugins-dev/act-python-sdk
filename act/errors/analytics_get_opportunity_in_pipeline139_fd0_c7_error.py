from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AnalyticsGetOpportunityInPipeline139Fd0C7ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AnalyticsGetOpportunityInPipeline139Fd0C7Error:
    def map(self, status_code: int, content: bytes) -> AnalyticsGetOpportunityInPipeline139Fd0C7ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


analytics_get_opportunity_in_pipeline139_fd0_c7_error_mapper: Final[
    ErrorMapper[AnalyticsGetOpportunityInPipeline139Fd0C7ErrorBody]
] = _AnalyticsGetOpportunityInPipeline139Fd0C7Error()
