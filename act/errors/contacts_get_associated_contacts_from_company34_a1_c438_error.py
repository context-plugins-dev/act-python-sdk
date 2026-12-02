from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ContactsGetAssociatedContactsFromCompany34A1C438ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ContactsGetAssociatedContactsFromCompany34A1C438Error:
    def map(self, status_code: int, content: bytes) -> ContactsGetAssociatedContactsFromCompany34A1C438ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


contacts_get_associated_contacts_from_company34_a1_c438_error_mapper: Final[
    ErrorMapper[ContactsGetAssociatedContactsFromCompany34A1C438ErrorBody]
] = _ContactsGetAssociatedContactsFromCompany34A1C438Error()
