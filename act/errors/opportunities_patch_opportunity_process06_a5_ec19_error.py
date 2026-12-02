from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

OpportunitiesPatchOpportunityProcess06A5Ec19ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _OpportunitiesPatchOpportunityProcess06A5Ec19Error:
    def map(self, status_code: int, content: bytes) -> OpportunitiesPatchOpportunityProcess06A5Ec19ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


opportunities_patch_opportunity_process06_a5_ec19_error_mapper: Final[
    ErrorMapper[OpportunitiesPatchOpportunityProcess06A5Ec19ErrorBody]
] = _OpportunitiesPatchOpportunityProcess06A5Ec19Error()
