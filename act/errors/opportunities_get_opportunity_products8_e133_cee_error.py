from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

OpportunitiesGetOpportunityProducts8E133CeeErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _OpportunitiesGetOpportunityProducts8E133CeeError:
    def map(self, status_code: int, content: bytes) -> OpportunitiesGetOpportunityProducts8E133CeeErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


opportunities_get_opportunity_products8_e133_cee_error_mapper: Final[
    ErrorMapper[OpportunitiesGetOpportunityProducts8E133CeeErrorBody]
] = _OpportunitiesGetOpportunityProducts8E133CeeError()
