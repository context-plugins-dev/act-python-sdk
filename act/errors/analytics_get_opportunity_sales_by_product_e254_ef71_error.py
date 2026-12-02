from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AnalyticsGetOpportunitySalesByProductE254Ef71ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AnalyticsGetOpportunitySalesByProductE254Ef71Error:
    def map(self, status_code: int, content: bytes) -> AnalyticsGetOpportunitySalesByProductE254Ef71ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


analytics_get_opportunity_sales_by_product_e254_ef71_error_mapper: Final[
    ErrorMapper[AnalyticsGetOpportunitySalesByProductE254Ef71ErrorBody]
] = _AnalyticsGetOpportunitySalesByProductE254Ef71Error()
