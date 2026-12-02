from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

OpportunitiesPutOpportunityA7A0Ec30ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _OpportunitiesPutOpportunityA7A0Ec30Error:
    def map(self, status_code: int, content: bytes) -> OpportunitiesPutOpportunityA7A0Ec30ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


opportunities_put_opportunity_a7_a0_ec30_error_mapper: Final[
    ErrorMapper[OpportunitiesPutOpportunityA7A0Ec30ErrorBody]
] = _OpportunitiesPutOpportunityA7A0Ec30Error()
