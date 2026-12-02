from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CalendarGetPreferencesAd38D5BeErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CalendarGetPreferencesAd38D5BeError:
    def map(self, status_code: int, content: bytes) -> CalendarGetPreferencesAd38D5BeErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


calendar_get_preferences_ad38_d5_be_error_mapper: Final[
    ErrorMapper[CalendarGetPreferencesAd38D5BeErrorBody]
] = _CalendarGetPreferencesAd38D5BeError()
