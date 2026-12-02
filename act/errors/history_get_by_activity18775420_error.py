from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

HistoryGetByActivity18775420ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _HistoryGetByActivity18775420Error:
    def map(self, status_code: int, content: bytes) -> HistoryGetByActivity18775420ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


history_get_by_activity18775420_error_mapper: Final[
    ErrorMapper[HistoryGetByActivity18775420ErrorBody]
] = _HistoryGetByActivity18775420Error()
