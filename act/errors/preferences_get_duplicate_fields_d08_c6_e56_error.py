from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PreferencesGetDuplicateFieldsD08C6E56ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PreferencesGetDuplicateFieldsD08C6E56Error:
    def map(self, status_code: int, content: bytes) -> PreferencesGetDuplicateFieldsD08C6E56ErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


preferences_get_duplicate_fields_d08_c6_e56_error_mapper: Final[
    ErrorMapper[PreferencesGetDuplicateFieldsD08C6E56ErrorBody]
] = _PreferencesGetDuplicateFieldsD08C6E56Error()
