from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

OpportunitiesPatchOpportunityStage33Fd1F55ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _OpportunitiesPatchOpportunityStage33Fd1F55Error:
    def map(self, status_code: int, content: bytes) -> OpportunitiesPatchOpportunityStage33Fd1F55ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


opportunities_patch_opportunity_stage33_fd1_f55_error_mapper: Final[
    ErrorMapper[OpportunitiesPatchOpportunityStage33Fd1F55ErrorBody]
] = _OpportunitiesPatchOpportunityStage33Fd1F55Error()
