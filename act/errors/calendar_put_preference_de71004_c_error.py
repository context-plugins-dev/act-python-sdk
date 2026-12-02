from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CalendarPutPreferenceDe71004CErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CalendarPutPreferenceDe71004CError:
    def map(self, status_code: int, content: bytes) -> CalendarPutPreferenceDe71004CErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


calendar_put_preference_de71004_c_error_mapper: Final[
    ErrorMapper[CalendarPutPreferenceDe71004CErrorBody]
] = _CalendarPutPreferenceDe71004CError()
