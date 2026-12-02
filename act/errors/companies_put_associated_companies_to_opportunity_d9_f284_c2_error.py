from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CompaniesPutAssociatedCompaniesToOpportunityD9F284C2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CompaniesPutAssociatedCompaniesToOpportunityD9F284C2Error:
    def map(self, status_code: int, content: bytes) -> CompaniesPutAssociatedCompaniesToOpportunityD9F284C2ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


companies_put_associated_companies_to_opportunity_d9_f284_c2_error_mapper: Final[
    ErrorMapper[CompaniesPutAssociatedCompaniesToOpportunityD9F284C2ErrorBody]
] = _CompaniesPutAssociatedCompaniesToOpportunityD9F284C2Error()
