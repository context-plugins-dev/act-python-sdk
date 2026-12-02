from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CompaniesPutAssociatedCompaniesToOpportunityD1Eda1D2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CompaniesPutAssociatedCompaniesToOpportunityD1Eda1D2Error:
    def map(self, status_code: int, content: bytes) -> CompaniesPutAssociatedCompaniesToOpportunityD1Eda1D2ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


companies_put_associated_companies_to_opportunity_d1_eda1_d2_error_mapper: Final[
    ErrorMapper[CompaniesPutAssociatedCompaniesToOpportunityD1Eda1D2ErrorBody]
] = _CompaniesPutAssociatedCompaniesToOpportunityD1Eda1D2Error()
