from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

OpportunitiesGetOpportunityAccessLevel8D67555DErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _OpportunitiesGetOpportunityAccessLevel8D67555DError:
    def map(self, status_code: int, content: bytes) -> OpportunitiesGetOpportunityAccessLevel8D67555DErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


opportunities_get_opportunity_access_level8_d67555_d_error_mapper: Final[
    ErrorMapper[OpportunitiesGetOpportunityAccessLevel8D67555DErrorBody]
] = _OpportunitiesGetOpportunityAccessLevel8D67555DError()
