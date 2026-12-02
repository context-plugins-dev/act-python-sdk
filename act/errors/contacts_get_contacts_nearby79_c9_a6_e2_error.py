from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ContactsGetContactsNearby79C9A6E2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ContactsGetContactsNearby79C9A6E2Error:
    def map(self, status_code: int, content: bytes) -> ContactsGetContactsNearby79C9A6E2ErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


contacts_get_contacts_nearby79_c9_a6_e2_error_mapper: Final[
    ErrorMapper[ContactsGetContactsNearby79C9A6E2ErrorBody]
] = _ContactsGetContactsNearby79C9A6E2Error()
