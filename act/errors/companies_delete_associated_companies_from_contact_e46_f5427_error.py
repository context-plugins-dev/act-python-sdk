from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CompaniesDeleteAssociatedCompaniesFromContactE46F5427ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CompaniesDeleteAssociatedCompaniesFromContactE46F5427Error:
    def map(self, status_code: int, content: bytes) -> CompaniesDeleteAssociatedCompaniesFromContactE46F5427ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


companies_delete_associated_companies_from_contact_e46_f5427_error_mapper: Final[
    ErrorMapper[CompaniesDeleteAssociatedCompaniesFromContactE46F5427ErrorBody]
] = _CompaniesDeleteAssociatedCompaniesFromContactE46F5427Error()
