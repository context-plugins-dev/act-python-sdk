from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

HistoryDeleteBd3B55A2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _HistoryDeleteBd3B55A2Error:
    def map(self, status_code: int, content: bytes) -> HistoryDeleteBd3B55A2ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


history_delete_bd3_b55_a2_error_mapper: Final[
    ErrorMapper[HistoryDeleteBd3B55A2ErrorBody]
] = _HistoryDeleteBd3B55A2Error()
