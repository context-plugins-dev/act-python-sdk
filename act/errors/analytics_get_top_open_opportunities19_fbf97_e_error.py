from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AnalyticsGetTopOpenOpportunities19Fbf97EErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AnalyticsGetTopOpenOpportunities19Fbf97EError:
    def map(self, status_code: int, content: bytes) -> AnalyticsGetTopOpenOpportunities19Fbf97EErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


analytics_get_top_open_opportunities19_fbf97_e_error_mapper: Final[
    ErrorMapper[AnalyticsGetTopOpenOpportunities19Fbf97EErrorBody]
] = _AnalyticsGetTopOpenOpportunities19Fbf97EError()
