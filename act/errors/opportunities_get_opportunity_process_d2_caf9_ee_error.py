from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

OpportunitiesGetOpportunityProcessD2Caf9EeErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _OpportunitiesGetOpportunityProcessD2Caf9EeError:
    def map(self, status_code: int, content: bytes) -> OpportunitiesGetOpportunityProcessD2Caf9EeErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


opportunities_get_opportunity_process_d2_caf9_ee_error_mapper: Final[
    ErrorMapper[OpportunitiesGetOpportunityProcessD2Caf9EeErrorBody]
] = _OpportunitiesGetOpportunityProcessD2Caf9EeError()
