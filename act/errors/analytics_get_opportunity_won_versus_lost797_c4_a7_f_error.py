from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AnalyticsGetOpportunityWonVersusLost797C4A7FErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AnalyticsGetOpportunityWonVersusLost797C4A7FError:
    def map(self, status_code: int, content: bytes) -> AnalyticsGetOpportunityWonVersusLost797C4A7FErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


analytics_get_opportunity_won_versus_lost797_c4_a7_f_error_mapper: Final[
    ErrorMapper[AnalyticsGetOpportunityWonVersusLost797C4A7FErrorBody]
] = _AnalyticsGetOpportunityWonVersusLost797C4A7FError()
