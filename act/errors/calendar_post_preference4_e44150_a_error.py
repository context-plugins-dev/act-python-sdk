from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CalendarPostPreference4E44150AErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CalendarPostPreference4E44150AError:
    def map(self, status_code: int, content: bytes) -> CalendarPostPreference4E44150AErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


calendar_post_preference4_e44150_a_error_mapper: Final[
    ErrorMapper[CalendarPostPreference4E44150AErrorBody]
] = _CalendarPostPreference4E44150AError()
