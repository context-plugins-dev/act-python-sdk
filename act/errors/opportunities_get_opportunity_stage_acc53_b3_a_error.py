from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

OpportunitiesGetOpportunityStageAcc53B3AErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _OpportunitiesGetOpportunityStageAcc53B3AError:
    def map(self, status_code: int, content: bytes) -> OpportunitiesGetOpportunityStageAcc53B3AErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


opportunities_get_opportunity_stage_acc53_b3_a_error_mapper: Final[
    ErrorMapper[OpportunitiesGetOpportunityStageAcc53B3AErrorBody]
] = _OpportunitiesGetOpportunityStageAcc53B3AError()
