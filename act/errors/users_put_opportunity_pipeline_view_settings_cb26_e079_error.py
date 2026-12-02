from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UsersPutOpportunityPipelineViewSettingsCb26E079ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UsersPutOpportunityPipelineViewSettingsCb26E079Error:
    def map(self, status_code: int, content: bytes) -> UsersPutOpportunityPipelineViewSettingsCb26E079ErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


users_put_opportunity_pipeline_view_settings_cb26_e079_error_mapper: Final[
    ErrorMapper[UsersPutOpportunityPipelineViewSettingsCb26E079ErrorBody]
] = _UsersPutOpportunityPipelineViewSettingsCb26E079Error()
