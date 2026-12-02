from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ConfigurationsGetAnalyticConfigurationOpportunityPipelineViewSettings6Aeeaaa0ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ConfigurationsGetAnalyticConfigurationOpportunityPipelineViewSettings6Aeeaaa0Error:
    def map(
        self, status_code: int, content: bytes
    ) -> ConfigurationsGetAnalyticConfigurationOpportunityPipelineViewSettings6Aeeaaa0ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


configurations_get_analytic_configuration_opportunity_pipeline_view_settings6_aeeaaa0_error_mapper: Final[
    ErrorMapper[ConfigurationsGetAnalyticConfigurationOpportunityPipelineViewSettings6Aeeaaa0ErrorBody]
] = _ConfigurationsGetAnalyticConfigurationOpportunityPipelineViewSettings6Aeeaaa0Error()
