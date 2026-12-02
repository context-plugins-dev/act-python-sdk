from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PreferencesDeletePreferencesDac20CcdErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PreferencesDeletePreferencesDac20CcdError:
    def map(self, status_code: int, content: bytes) -> PreferencesDeletePreferencesDac20CcdErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


preferences_delete_preferences_dac20_ccd_error_mapper: Final[
    ErrorMapper[PreferencesDeletePreferencesDac20CcdErrorBody]
] = _PreferencesDeletePreferencesDac20CcdError()
