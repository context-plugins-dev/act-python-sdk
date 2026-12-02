from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AnalyticsGetEmarketingHistory1Fecbf61ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AnalyticsGetEmarketingHistory1Fecbf61Error:
    def map(self, status_code: int, content: bytes) -> AnalyticsGetEmarketingHistory1Fecbf61ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


analytics_get_emarketing_history1_fecbf61_error_mapper: Final[
    ErrorMapper[AnalyticsGetEmarketingHistory1Fecbf61ErrorBody]
] = _AnalyticsGetEmarketingHistory1Fecbf61Error()
