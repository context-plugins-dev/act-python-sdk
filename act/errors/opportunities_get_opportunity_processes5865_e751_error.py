from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

OpportunitiesGetOpportunityProcesses5865E751ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _OpportunitiesGetOpportunityProcesses5865E751Error:
    def map(self, status_code: int, content: bytes) -> OpportunitiesGetOpportunityProcesses5865E751ErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


opportunities_get_opportunity_processes5865_e751_error_mapper: Final[
    ErrorMapper[OpportunitiesGetOpportunityProcesses5865E751ErrorBody]
] = _OpportunitiesGetOpportunityProcesses5865E751Error()
