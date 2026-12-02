from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AnalyticsGetOpportunityInPipeline28599Da0ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AnalyticsGetOpportunityInPipeline28599Da0Error:
    def map(self, status_code: int, content: bytes) -> AnalyticsGetOpportunityInPipeline28599Da0ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


analytics_get_opportunity_in_pipeline28599_da0_error_mapper: Final[
    ErrorMapper[AnalyticsGetOpportunityInPipeline28599Da0ErrorBody]
] = _AnalyticsGetOpportunityInPipeline28599Da0Error()
