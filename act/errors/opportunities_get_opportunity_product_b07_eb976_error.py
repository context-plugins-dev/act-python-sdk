from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

OpportunitiesGetOpportunityProductB07Eb976ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _OpportunitiesGetOpportunityProductB07Eb976Error:
    def map(self, status_code: int, content: bytes) -> OpportunitiesGetOpportunityProductB07Eb976ErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


opportunities_get_opportunity_product_b07_eb976_error_mapper: Final[
    ErrorMapper[OpportunitiesGetOpportunityProductB07Eb976ErrorBody]
] = _OpportunitiesGetOpportunityProductB07Eb976Error()
