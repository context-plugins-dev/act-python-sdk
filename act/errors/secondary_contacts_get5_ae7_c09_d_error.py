from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SecondaryContactsGet5Ae7C09DErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SecondaryContactsGet5Ae7C09DError:
    def map(self, status_code: int, content: bytes) -> SecondaryContactsGet5Ae7C09DErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


secondary_contacts_get5_ae7_c09_d_error_mapper: Final[
    ErrorMapper[SecondaryContactsGet5Ae7C09DErrorBody]
] = _SecondaryContactsGet5Ae7C09DError()
