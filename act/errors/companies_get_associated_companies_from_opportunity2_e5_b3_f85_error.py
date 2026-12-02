from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CompaniesGetAssociatedCompaniesFromOpportunity2E5B3F85ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CompaniesGetAssociatedCompaniesFromOpportunity2E5B3F85Error:
    def map(self, status_code: int, content: bytes) -> CompaniesGetAssociatedCompaniesFromOpportunity2E5B3F85ErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


companies_get_associated_companies_from_opportunity2_e5_b3_f85_error_mapper: Final[
    ErrorMapper[CompaniesGetAssociatedCompaniesFromOpportunity2E5B3F85ErrorBody]
] = _CompaniesGetAssociatedCompaniesFromOpportunity2E5B3F85Error()
