from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PreferencesPostPreferencesAc8Ae5E2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PreferencesPostPreferencesAc8Ae5E2Error:
    def map(self, status_code: int, content: bytes) -> PreferencesPostPreferencesAc8Ae5E2ErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


preferences_post_preferences_ac8_ae5_e2_error_mapper: Final[
    ErrorMapper[PreferencesPostPreferencesAc8Ae5E2ErrorBody]
] = _PreferencesPostPreferencesAc8Ae5E2Error()
