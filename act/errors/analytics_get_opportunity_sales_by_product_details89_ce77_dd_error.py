from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AnalyticsGetOpportunitySalesByProductDetails89Ce77DdErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AnalyticsGetOpportunitySalesByProductDetails89Ce77DdError:
    def map(self, status_code: int, content: bytes) -> AnalyticsGetOpportunitySalesByProductDetails89Ce77DdErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


analytics_get_opportunity_sales_by_product_details89_ce77_dd_error_mapper: Final[
    ErrorMapper[AnalyticsGetOpportunitySalesByProductDetails89Ce77DdErrorBody]
] = _AnalyticsGetOpportunitySalesByProductDetails89Ce77DdError()
