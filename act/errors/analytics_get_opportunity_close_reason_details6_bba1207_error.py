from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AnalyticsGetOpportunityCloseReasonDetails6Bba1207ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AnalyticsGetOpportunityCloseReasonDetails6Bba1207Error:
    def map(self, status_code: int, content: bytes) -> AnalyticsGetOpportunityCloseReasonDetails6Bba1207ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


analytics_get_opportunity_close_reason_details6_bba1207_error_mapper: Final[
    ErrorMapper[AnalyticsGetOpportunityCloseReasonDetails6Bba1207ErrorBody]
] = _AnalyticsGetOpportunityCloseReasonDetails6Bba1207Error()
