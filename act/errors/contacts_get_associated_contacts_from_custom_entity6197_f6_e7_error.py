from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ContactsGetAssociatedContactsFromCustomEntity6197F6E7ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ContactsGetAssociatedContactsFromCustomEntity6197F6E7Error:
    def map(self, status_code: int, content: bytes) -> ContactsGetAssociatedContactsFromCustomEntity6197F6E7ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


contacts_get_associated_contacts_from_custom_entity6197_f6_e7_error_mapper: Final[
    ErrorMapper[ContactsGetAssociatedContactsFromCustomEntity6197F6E7ErrorBody]
] = _ContactsGetAssociatedContactsFromCustomEntity6197F6E7Error()
