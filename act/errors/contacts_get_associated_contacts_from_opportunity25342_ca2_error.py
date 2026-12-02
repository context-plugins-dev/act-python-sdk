from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ContactsGetAssociatedContactsFromOpportunity25342Ca2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ContactsGetAssociatedContactsFromOpportunity25342Ca2Error:
    def map(self, status_code: int, content: bytes) -> ContactsGetAssociatedContactsFromOpportunity25342Ca2ErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


contacts_get_associated_contacts_from_opportunity25342_ca2_error_mapper: Final[
    ErrorMapper[ContactsGetAssociatedContactsFromOpportunity25342Ca2ErrorBody]
] = _ContactsGetAssociatedContactsFromOpportunity25342Ca2Error()
