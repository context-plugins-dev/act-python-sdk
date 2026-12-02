from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CompaniesDeleteAssociatedCompaniesFromContactF2Baec23ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CompaniesDeleteAssociatedCompaniesFromContactF2Baec23Error:
    def map(self, status_code: int, content: bytes) -> CompaniesDeleteAssociatedCompaniesFromContactF2Baec23ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


companies_delete_associated_companies_from_contact_f2_baec23_error_mapper: Final[
    ErrorMapper[CompaniesDeleteAssociatedCompaniesFromContactF2Baec23ErrorBody]
] = _CompaniesDeleteAssociatedCompaniesFromContactF2Baec23Error()
