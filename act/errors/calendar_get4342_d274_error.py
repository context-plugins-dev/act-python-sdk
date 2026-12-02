from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CalendarGet4342D274ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CalendarGet4342D274Error:
    def map(self, status_code: int, content: bytes) -> CalendarGet4342D274ErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


calendar_get4342_d274_error_mapper: Final[ErrorMapper[CalendarGet4342D274ErrorBody]] = _CalendarGet4342D274Error()
