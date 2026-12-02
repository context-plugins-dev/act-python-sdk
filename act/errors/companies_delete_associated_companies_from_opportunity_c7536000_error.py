from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CompaniesDeleteAssociatedCompaniesFromOpportunityC7536000ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CompaniesDeleteAssociatedCompaniesFromOpportunityC7536000Error:
    def map(
        self, status_code: int, content: bytes
    ) -> CompaniesDeleteAssociatedCompaniesFromOpportunityC7536000ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


companies_delete_associated_companies_from_opportunity_c7536000_error_mapper: Final[
    ErrorMapper[CompaniesDeleteAssociatedCompaniesFromOpportunityC7536000ErrorBody]
] = _CompaniesDeleteAssociatedCompaniesFromOpportunityC7536000Error()
