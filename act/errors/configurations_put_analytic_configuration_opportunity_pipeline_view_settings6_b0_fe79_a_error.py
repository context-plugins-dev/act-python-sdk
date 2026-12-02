from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ConfigurationsPutAnalyticConfigurationOpportunityPipelineViewSettings6B0Fe79AErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ConfigurationsPutAnalyticConfigurationOpportunityPipelineViewSettings6B0Fe79AError:
    def map(
        self, status_code: int, content: bytes
    ) -> ConfigurationsPutAnalyticConfigurationOpportunityPipelineViewSettings6B0Fe79AErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


configurations_put_analytic_configuration_opportunity_pipeline_view_settings6_b0_fe79_a_error_mapper: Final[
    ErrorMapper[ConfigurationsPutAnalyticConfigurationOpportunityPipelineViewSettings6B0Fe79AErrorBody]
] = _ConfigurationsPutAnalyticConfigurationOpportunityPipelineViewSettings6B0Fe79AError()
