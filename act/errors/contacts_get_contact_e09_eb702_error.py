from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ContactsGetContactE09Eb702ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ContactsGetContactE09Eb702Error:
    def map(self, status_code: int, content: bytes) -> ContactsGetContactE09Eb702ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


contacts_get_contact_e09_eb702_error_mapper: Final[
    ErrorMapper[ContactsGetContactE09Eb702ErrorBody]
] = _ContactsGetContactE09Eb702Error()
