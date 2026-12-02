from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ContactsDeleteAssociatedContactsFromCompany01636144ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ContactsDeleteAssociatedContactsFromCompany01636144Error:
    def map(self, status_code: int, content: bytes) -> ContactsDeleteAssociatedContactsFromCompany01636144ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


contacts_delete_associated_contacts_from_company01636144_error_mapper: Final[
    ErrorMapper[ContactsDeleteAssociatedContactsFromCompany01636144ErrorBody]
] = _ContactsDeleteAssociatedContactsFromCompany01636144Error()
