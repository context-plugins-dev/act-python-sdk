from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

OpportunitiesPostOpportunityA5Efcd6EErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _OpportunitiesPostOpportunityA5Efcd6EError:
    def map(self, status_code: int, content: bytes) -> OpportunitiesPostOpportunityA5Efcd6EErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


opportunities_post_opportunity_a5_efcd6_e_error_mapper: Final[
    ErrorMapper[OpportunitiesPostOpportunityA5Efcd6EErrorBody]
] = _OpportunitiesPostOpportunityA5Efcd6EError()
