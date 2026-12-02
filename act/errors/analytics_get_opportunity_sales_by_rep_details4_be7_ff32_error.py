from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AnalyticsGetOpportunitySalesByRepDetails4Be7Ff32ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AnalyticsGetOpportunitySalesByRepDetails4Be7Ff32Error:
    def map(self, status_code: int, content: bytes) -> AnalyticsGetOpportunitySalesByRepDetails4Be7Ff32ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


analytics_get_opportunity_sales_by_rep_details4_be7_ff32_error_mapper: Final[
    ErrorMapper[AnalyticsGetOpportunitySalesByRepDetails4Be7Ff32ErrorBody]
] = _AnalyticsGetOpportunitySalesByRepDetails4Be7Ff32Error()
