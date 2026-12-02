from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CompaniesDeleteAssociatedCompaniesFromOpportunity5A36C037ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CompaniesDeleteAssociatedCompaniesFromOpportunity5A36C037Error:
    def map(
        self, status_code: int, content: bytes
    ) -> CompaniesDeleteAssociatedCompaniesFromOpportunity5A36C037ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


companies_delete_associated_companies_from_opportunity5_a36_c037_error_mapper: Final[
    ErrorMapper[CompaniesDeleteAssociatedCompaniesFromOpportunity5A36C037ErrorBody]
] = _CompaniesDeleteAssociatedCompaniesFromOpportunity5A36C037Error()
