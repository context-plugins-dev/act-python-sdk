from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

OpportunitiesGetOpportunityE0756909ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _OpportunitiesGetOpportunityE0756909Error:
    def map(self, status_code: int, content: bytes) -> OpportunitiesGetOpportunityE0756909ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


opportunities_get_opportunity_e0756909_error_mapper: Final[
    ErrorMapper[OpportunitiesGetOpportunityE0756909ErrorBody]
] = _OpportunitiesGetOpportunityE0756909Error()
