from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ContactsDeleteAssociatedContactsFromOpportunity474A1A27ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ContactsDeleteAssociatedContactsFromOpportunity474A1A27Error:
    def map(self, status_code: int, content: bytes) -> ContactsDeleteAssociatedContactsFromOpportunity474A1A27ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


contacts_delete_associated_contacts_from_opportunity474_a1_a27_error_mapper: Final[
    ErrorMapper[ContactsDeleteAssociatedContactsFromOpportunity474A1A27ErrorBody]
] = _ContactsDeleteAssociatedContactsFromOpportunity474A1A27Error()
