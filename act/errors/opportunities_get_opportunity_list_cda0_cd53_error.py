from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

OpportunitiesGetOpportunityListCda0Cd53ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _OpportunitiesGetOpportunityListCda0Cd53Error:
    def map(self, status_code: int, content: bytes) -> OpportunitiesGetOpportunityListCda0Cd53ErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


opportunities_get_opportunity_list_cda0_cd53_error_mapper: Final[
    ErrorMapper[OpportunitiesGetOpportunityListCda0Cd53ErrorBody]
] = _OpportunitiesGetOpportunityListCda0Cd53Error()
