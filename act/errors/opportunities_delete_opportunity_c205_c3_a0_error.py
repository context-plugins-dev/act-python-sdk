from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

OpportunitiesDeleteOpportunityC205C3A0ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _OpportunitiesDeleteOpportunityC205C3A0Error:
    def map(self, status_code: int, content: bytes) -> OpportunitiesDeleteOpportunityC205C3A0ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


opportunities_delete_opportunity_c205_c3_a0_error_mapper: Final[
    ErrorMapper[OpportunitiesDeleteOpportunityC205C3A0ErrorBody]
] = _OpportunitiesDeleteOpportunityC205C3A0Error()
