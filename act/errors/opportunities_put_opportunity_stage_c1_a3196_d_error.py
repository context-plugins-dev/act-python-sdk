from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

OpportunitiesPutOpportunityStageC1A3196DErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _OpportunitiesPutOpportunityStageC1A3196DError:
    def map(self, status_code: int, content: bytes) -> OpportunitiesPutOpportunityStageC1A3196DErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


opportunities_put_opportunity_stage_c1_a3196_d_error_mapper: Final[
    ErrorMapper[OpportunitiesPutOpportunityStageC1A3196DErrorBody]
] = _OpportunitiesPutOpportunityStageC1A3196DError()
