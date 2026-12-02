from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PreferencesGetContactsDuplicatesSettings35C0Db85ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PreferencesGetContactsDuplicatesSettings35C0Db85Error:
    def map(self, status_code: int, content: bytes) -> PreferencesGetContactsDuplicatesSettings35C0Db85ErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


preferences_get_contacts_duplicates_settings35_c0_db85_error_mapper: Final[
    ErrorMapper[PreferencesGetContactsDuplicatesSettings35C0Db85ErrorBody]
] = _PreferencesGetContactsDuplicatesSettings35C0Db85Error()
