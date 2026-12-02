from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AnalyticsGetOpportunityCloseReasonCountAbe6C32DErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AnalyticsGetOpportunityCloseReasonCountAbe6C32DError:
    def map(self, status_code: int, content: bytes) -> AnalyticsGetOpportunityCloseReasonCountAbe6C32DErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


analytics_get_opportunity_close_reason_count_abe6_c32_d_error_mapper: Final[
    ErrorMapper[AnalyticsGetOpportunityCloseReasonCountAbe6C32DErrorBody]
] = _AnalyticsGetOpportunityCloseReasonCountAbe6C32DError()
