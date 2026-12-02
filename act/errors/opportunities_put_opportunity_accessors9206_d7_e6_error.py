from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

OpportunitiesPutOpportunityAccessors9206D7E6ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _OpportunitiesPutOpportunityAccessors9206D7E6Error:
    def map(self, status_code: int, content: bytes) -> OpportunitiesPutOpportunityAccessors9206D7E6ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


opportunities_put_opportunity_accessors9206_d7_e6_error_mapper: Final[
    ErrorMapper[OpportunitiesPutOpportunityAccessors9206D7E6ErrorBody]
] = _OpportunitiesPutOpportunityAccessors9206D7E6Error()
