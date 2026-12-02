from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PreferencesPutPreferences6Dbb04E0ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PreferencesPutPreferences6Dbb04E0Error:
    def map(self, status_code: int, content: bytes) -> PreferencesPutPreferences6Dbb04E0ErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


preferences_put_preferences6_dbb04_e0_error_mapper: Final[
    ErrorMapper[PreferencesPutPreferences6Dbb04E0ErrorBody]
] = _PreferencesPutPreferences6Dbb04E0Error()
