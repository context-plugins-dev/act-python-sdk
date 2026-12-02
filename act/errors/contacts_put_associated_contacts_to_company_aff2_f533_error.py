from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ContactsPutAssociatedContactsToCompanyAff2F533ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ContactsPutAssociatedContactsToCompanyAff2F533Error:
    def map(self, status_code: int, content: bytes) -> ContactsPutAssociatedContactsToCompanyAff2F533ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


contacts_put_associated_contacts_to_company_aff2_f533_error_mapper: Final[
    ErrorMapper[ContactsPutAssociatedContactsToCompanyAff2F533ErrorBody]
] = _ContactsPutAssociatedContactsToCompanyAff2F533Error()
