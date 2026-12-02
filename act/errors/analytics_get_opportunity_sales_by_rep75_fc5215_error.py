from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AnalyticsGetOpportunitySalesByRep75Fc5215ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AnalyticsGetOpportunitySalesByRep75Fc5215Error:
    def map(self, status_code: int, content: bytes) -> AnalyticsGetOpportunitySalesByRep75Fc5215ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


analytics_get_opportunity_sales_by_rep75_fc5215_error_mapper: Final[
    ErrorMapper[AnalyticsGetOpportunitySalesByRep75Fc5215ErrorBody]
] = _AnalyticsGetOpportunitySalesByRep75Fc5215Error()
