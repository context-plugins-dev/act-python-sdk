from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PreferencesGetPreferences1Be4A240ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PreferencesGetPreferences1Be4A240Error:
    def map(self, status_code: int, content: bytes) -> PreferencesGetPreferences1Be4A240ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


preferences_get_preferences1_be4_a240_error_mapper: Final[
    ErrorMapper[PreferencesGetPreferences1Be4A240ErrorBody]
] = _PreferencesGetPreferences1Be4A240Error()
