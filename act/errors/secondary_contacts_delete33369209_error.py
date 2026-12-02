from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SecondaryContactsDelete33369209ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SecondaryContactsDelete33369209Error:
    def map(self, status_code: int, content: bytes) -> SecondaryContactsDelete33369209ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


secondary_contacts_delete33369209_error_mapper: Final[
    ErrorMapper[SecondaryContactsDelete33369209ErrorBody]
] = _SecondaryContactsDelete33369209Error()
