from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

OpportunitiesGetOpportunityStagesByProcessB86A73FeErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _OpportunitiesGetOpportunityStagesByProcessB86A73FeError:
    def map(self, status_code: int, content: bytes) -> OpportunitiesGetOpportunityStagesByProcessB86A73FeErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


opportunities_get_opportunity_stages_by_process_b86_a73_fe_error_mapper: Final[
    ErrorMapper[OpportunitiesGetOpportunityStagesByProcessB86A73FeErrorBody]
] = _OpportunitiesGetOpportunityStagesByProcessB86A73FeError()
