from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PreferencesPutContactsDuplicatesSettings331Ae30FErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PreferencesPutContactsDuplicatesSettings331Ae30FError:
    def map(self, status_code: int, content: bytes) -> PreferencesPutContactsDuplicatesSettings331Ae30FErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


preferences_put_contacts_duplicates_settings331_ae30_f_error_mapper: Final[
    ErrorMapper[PreferencesPutContactsDuplicatesSettings331Ae30FErrorBody]
] = _PreferencesPutContactsDuplicatesSettings331Ae30FError()
