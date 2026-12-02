from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ContactsDeleteAssociatedContactsFromGroup62F8F0FaErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ContactsDeleteAssociatedContactsFromGroup62F8F0FaError:
    def map(self, status_code: int, content: bytes) -> ContactsDeleteAssociatedContactsFromGroup62F8F0FaErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


contacts_delete_associated_contacts_from_group62_f8_f0_fa_error_mapper: Final[
    ErrorMapper[ContactsDeleteAssociatedContactsFromGroup62F8F0FaErrorBody]
] = _ContactsDeleteAssociatedContactsFromGroup62F8F0FaError()
