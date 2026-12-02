from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SecondaryContactsGetCd9Bb980ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SecondaryContactsGetCd9Bb980Error:
    def map(self, status_code: int, content: bytes) -> SecondaryContactsGetCd9Bb980ErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


secondary_contacts_get_cd9_bb980_error_mapper: Final[
    ErrorMapper[SecondaryContactsGetCd9Bb980ErrorBody]
] = _SecondaryContactsGetCd9Bb980Error()
