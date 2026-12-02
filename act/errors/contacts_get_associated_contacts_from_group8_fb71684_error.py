from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ContactsGetAssociatedContactsFromGroup8Fb71684ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ContactsGetAssociatedContactsFromGroup8Fb71684Error:
    def map(self, status_code: int, content: bytes) -> ContactsGetAssociatedContactsFromGroup8Fb71684ErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


contacts_get_associated_contacts_from_group8_fb71684_error_mapper: Final[
    ErrorMapper[ContactsGetAssociatedContactsFromGroup8Fb71684ErrorBody]
] = _ContactsGetAssociatedContactsFromGroup8Fb71684Error()
