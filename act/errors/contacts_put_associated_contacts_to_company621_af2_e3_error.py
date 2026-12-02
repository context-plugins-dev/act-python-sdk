from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ContactsPutAssociatedContactsToCompany621Af2E3ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ContactsPutAssociatedContactsToCompany621Af2E3Error:
    def map(self, status_code: int, content: bytes) -> ContactsPutAssociatedContactsToCompany621Af2E3ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


contacts_put_associated_contacts_to_company621_af2_e3_error_mapper: Final[
    ErrorMapper[ContactsPutAssociatedContactsToCompany621Af2E3ErrorBody]
] = _ContactsPutAssociatedContactsToCompany621Af2E3Error()
