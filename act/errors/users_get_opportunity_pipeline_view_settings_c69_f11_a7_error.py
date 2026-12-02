from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UsersGetOpportunityPipelineViewSettingsC69F11A7ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UsersGetOpportunityPipelineViewSettingsC69F11A7Error:
    def map(self, status_code: int, content: bytes) -> UsersGetOpportunityPipelineViewSettingsC69F11A7ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


users_get_opportunity_pipeline_view_settings_c69_f11_a7_error_mapper: Final[
    ErrorMapper[UsersGetOpportunityPipelineViewSettingsC69F11A7ErrorBody]
] = _UsersGetOpportunityPipelineViewSettingsC69F11A7Error()
