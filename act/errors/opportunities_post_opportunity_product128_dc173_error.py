from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

OpportunitiesPostOpportunityProduct128Dc173ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _OpportunitiesPostOpportunityProduct128Dc173Error:
    def map(self, status_code: int, content: bytes) -> OpportunitiesPostOpportunityProduct128Dc173ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


opportunities_post_opportunity_product128_dc173_error_mapper: Final[
    ErrorMapper[OpportunitiesPostOpportunityProduct128Dc173ErrorBody]
] = _OpportunitiesPostOpportunityProduct128Dc173Error()
