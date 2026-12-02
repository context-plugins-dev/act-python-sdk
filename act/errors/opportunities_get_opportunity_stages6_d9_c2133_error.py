from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

OpportunitiesGetOpportunityStages6D9C2133ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _OpportunitiesGetOpportunityStages6D9C2133Error:
    def map(self, status_code: int, content: bytes) -> OpportunitiesGetOpportunityStages6D9C2133ErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


opportunities_get_opportunity_stages6_d9_c2133_error_mapper: Final[
    ErrorMapper[OpportunitiesGetOpportunityStages6D9C2133ErrorBody]
] = _OpportunitiesGetOpportunityStages6D9C2133Error()
