from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

HistoryGetF9Fa0741ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _HistoryGetF9Fa0741Error:
    def map(self, status_code: int, content: bytes) -> HistoryGetF9Fa0741ErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


history_get_f9_fa0741_error_mapper: Final[ErrorMapper[HistoryGetF9Fa0741ErrorBody]] = _HistoryGetF9Fa0741Error()
