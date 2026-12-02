from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

OpportunitiesPostOpportunityProcess4F592A0CErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _OpportunitiesPostOpportunityProcess4F592A0CError:
    def map(self, status_code: int, content: bytes) -> OpportunitiesPostOpportunityProcess4F592A0CErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


opportunities_post_opportunity_process4_f592_a0_c_error_mapper: Final[
    ErrorMapper[OpportunitiesPostOpportunityProcess4F592A0CErrorBody]
] = _OpportunitiesPostOpportunityProcess4F592A0CError()
