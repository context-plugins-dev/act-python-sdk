from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PreferencesGetContactSalutationPreferences2C8E9C92ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PreferencesGetContactSalutationPreferences2C8E9C92Error:
    def map(self, status_code: int, content: bytes) -> PreferencesGetContactSalutationPreferences2C8E9C92ErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


preferences_get_contact_salutation_preferences2_c8_e9_c92_error_mapper: Final[
    ErrorMapper[PreferencesGetContactSalutationPreferences2C8E9C92ErrorBody]
] = _PreferencesGetContactSalutationPreferences2C8E9C92Error()
