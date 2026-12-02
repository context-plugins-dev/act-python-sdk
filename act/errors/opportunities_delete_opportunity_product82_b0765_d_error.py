from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

OpportunitiesDeleteOpportunityProduct82B0765DErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _OpportunitiesDeleteOpportunityProduct82B0765DError:
    def map(self, status_code: int, content: bytes) -> OpportunitiesDeleteOpportunityProduct82B0765DErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


opportunities_delete_opportunity_product82_b0765_d_error_mapper: Final[
    ErrorMapper[OpportunitiesDeleteOpportunityProduct82B0765DErrorBody]
] = _OpportunitiesDeleteOpportunityProduct82B0765DError()
