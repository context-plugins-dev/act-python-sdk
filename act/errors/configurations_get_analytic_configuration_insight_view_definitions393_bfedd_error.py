from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ConfigurationsGetAnalyticConfigurationInsightViewDefinitions393BfeddErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ConfigurationsGetAnalyticConfigurationInsightViewDefinitions393BfeddError:
    def map(
        self, status_code: int, content: bytes
    ) -> ConfigurationsGetAnalyticConfigurationInsightViewDefinitions393BfeddErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


configurations_get_analytic_configuration_insight_view_definitions393_bfedd_error_mapper: Final[
    ErrorMapper[ConfigurationsGetAnalyticConfigurationInsightViewDefinitions393BfeddErrorBody]
] = _ConfigurationsGetAnalyticConfigurationInsightViewDefinitions393BfeddError()
