from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

HistoryDeleteContact20F52D44ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _HistoryDeleteContact20F52D44Error:
    def map(self, status_code: int, content: bytes) -> HistoryDeleteContact20F52D44ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


history_delete_contact20_f52_d44_error_mapper: Final[
    ErrorMapper[HistoryDeleteContact20F52D44ErrorBody]
] = _HistoryDeleteContact20F52D44Error()
