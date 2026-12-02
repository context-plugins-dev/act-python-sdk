from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

HistoryGetE89Efec9ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _HistoryGetE89Efec9Error:
    def map(self, status_code: int, content: bytes) -> HistoryGetE89Efec9ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


history_get_e89_efec9_error_mapper: Final[ErrorMapper[HistoryGetE89Efec9ErrorBody]] = _HistoryGetE89Efec9Error()
