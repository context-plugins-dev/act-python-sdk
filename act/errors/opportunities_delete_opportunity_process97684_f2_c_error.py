from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

OpportunitiesDeleteOpportunityProcess97684F2CErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _OpportunitiesDeleteOpportunityProcess97684F2CError:
    def map(self, status_code: int, content: bytes) -> OpportunitiesDeleteOpportunityProcess97684F2CErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


opportunities_delete_opportunity_process97684_f2_c_error_mapper: Final[
    ErrorMapper[OpportunitiesDeleteOpportunityProcess97684F2CErrorBody]
] = _OpportunitiesDeleteOpportunityProcess97684F2CError()
