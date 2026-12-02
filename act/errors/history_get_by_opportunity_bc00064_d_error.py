from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

HistoryGetByOpportunityBc00064DErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _HistoryGetByOpportunityBc00064DError:
    def map(self, status_code: int, content: bytes) -> HistoryGetByOpportunityBc00064DErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


history_get_by_opportunity_bc00064_d_error_mapper: Final[
    ErrorMapper[HistoryGetByOpportunityBc00064DErrorBody]
] = _HistoryGetByOpportunityBc00064DError()
