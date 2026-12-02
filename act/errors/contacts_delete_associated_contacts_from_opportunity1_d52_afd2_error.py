from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ContactsDeleteAssociatedContactsFromOpportunity1D52Afd2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ContactsDeleteAssociatedContactsFromOpportunity1D52Afd2Error:
    def map(self, status_code: int, content: bytes) -> ContactsDeleteAssociatedContactsFromOpportunity1D52Afd2ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


contacts_delete_associated_contacts_from_opportunity1_d52_afd2_error_mapper: Final[
    ErrorMapper[ContactsDeleteAssociatedContactsFromOpportunity1D52Afd2ErrorBody]
] = _ContactsDeleteAssociatedContactsFromOpportunity1D52Afd2Error()
