from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PreferencesPutContactSalutationPreferences610E1A3FErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PreferencesPutContactSalutationPreferences610E1A3FError:
    def map(self, status_code: int, content: bytes) -> PreferencesPutContactSalutationPreferences610E1A3FErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


preferences_put_contact_salutation_preferences610_e1_a3_f_error_mapper: Final[
    ErrorMapper[PreferencesPutContactSalutationPreferences610E1A3FErrorBody]
] = _PreferencesPutContactSalutationPreferences610E1A3FError()
