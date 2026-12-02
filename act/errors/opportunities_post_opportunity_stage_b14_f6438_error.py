from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

OpportunitiesPostOpportunityStageB14F6438ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _OpportunitiesPostOpportunityStageB14F6438Error:
    def map(self, status_code: int, content: bytes) -> OpportunitiesPostOpportunityStageB14F6438ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


opportunities_post_opportunity_stage_b14_f6438_error_mapper: Final[
    ErrorMapper[OpportunitiesPostOpportunityStageB14F6438ErrorBody]
] = _OpportunitiesPostOpportunityStageB14F6438Error()
