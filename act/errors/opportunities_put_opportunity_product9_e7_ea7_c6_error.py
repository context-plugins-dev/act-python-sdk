from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

OpportunitiesPutOpportunityProduct9E7Ea7C6ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _OpportunitiesPutOpportunityProduct9E7Ea7C6Error:
    def map(self, status_code: int, content: bytes) -> OpportunitiesPutOpportunityProduct9E7Ea7C6ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


opportunities_put_opportunity_product9_e7_ea7_c6_error_mapper: Final[
    ErrorMapper[OpportunitiesPutOpportunityProduct9E7Ea7C6ErrorBody]
] = _OpportunitiesPutOpportunityProduct9E7Ea7C6Error()
