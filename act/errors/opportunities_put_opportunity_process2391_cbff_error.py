from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

OpportunitiesPutOpportunityProcess2391CbffErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _OpportunitiesPutOpportunityProcess2391CbffError:
    def map(self, status_code: int, content: bytes) -> OpportunitiesPutOpportunityProcess2391CbffErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


opportunities_put_opportunity_process2391_cbff_error_mapper: Final[
    ErrorMapper[OpportunitiesPutOpportunityProcess2391CbffErrorBody]
] = _OpportunitiesPutOpportunityProcess2391CbffError()
