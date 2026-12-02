from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ContactsDeleteAssociatedContactsFromCompanyBf82Bc0FErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ContactsDeleteAssociatedContactsFromCompanyBf82Bc0FError:
    def map(self, status_code: int, content: bytes) -> ContactsDeleteAssociatedContactsFromCompanyBf82Bc0FErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


contacts_delete_associated_contacts_from_company_bf82_bc0_f_error_mapper: Final[
    ErrorMapper[ContactsDeleteAssociatedContactsFromCompanyBf82Bc0FErrorBody]
] = _ContactsDeleteAssociatedContactsFromCompanyBf82Bc0FError()
