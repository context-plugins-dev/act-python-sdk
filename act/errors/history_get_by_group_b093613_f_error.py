from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

HistoryGetByGroupB093613FErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _HistoryGetByGroupB093613FError:
    def map(self, status_code: int, content: bytes) -> HistoryGetByGroupB093613FErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


history_get_by_group_b093613_f_error_mapper: Final[
    ErrorMapper[HistoryGetByGroupB093613FErrorBody]
] = _HistoryGetByGroupB093613FError()
