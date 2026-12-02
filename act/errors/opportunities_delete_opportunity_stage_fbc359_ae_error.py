from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

OpportunitiesDeleteOpportunityStageFbc359AeErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _OpportunitiesDeleteOpportunityStageFbc359AeError:
    def map(self, status_code: int, content: bytes) -> OpportunitiesDeleteOpportunityStageFbc359AeErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


opportunities_delete_opportunity_stage_fbc359_ae_error_mapper: Final[
    ErrorMapper[OpportunitiesDeleteOpportunityStageFbc359AeErrorBody]
] = _OpportunitiesDeleteOpportunityStageFbc359AeError()
