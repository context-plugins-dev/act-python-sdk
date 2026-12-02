from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

HistoryGetByContact6664D670ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _HistoryGetByContact6664D670Error:
    def map(self, status_code: int, content: bytes) -> HistoryGetByContact6664D670ErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


history_get_by_contact6664_d670_error_mapper: Final[
    ErrorMapper[HistoryGetByContact6664D670ErrorBody]
] = _HistoryGetByContact6664D670Error()
