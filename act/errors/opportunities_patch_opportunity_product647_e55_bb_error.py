from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

OpportunitiesPatchOpportunityProduct647E55BbErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _OpportunitiesPatchOpportunityProduct647E55BbError:
    def map(self, status_code: int, content: bytes) -> OpportunitiesPatchOpportunityProduct647E55BbErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


opportunities_patch_opportunity_product647_e55_bb_error_mapper: Final[
    ErrorMapper[OpportunitiesPatchOpportunityProduct647E55BbErrorBody]
] = _OpportunitiesPatchOpportunityProduct647E55BbError()
