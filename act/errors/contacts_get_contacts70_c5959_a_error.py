from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ContactsGetContacts70C5959AErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ContactsGetContacts70C5959AError:
    def map(self, status_code: int, content: bytes) -> ContactsGetContacts70C5959AErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


contacts_get_contacts70_c5959_a_error_mapper: Final[
    ErrorMapper[ContactsGetContacts70C5959AErrorBody]
] = _ContactsGetContacts70C5959AError()
