from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ConfigurationsDeleteAnalyticConfigurationInsightViewDefinitions49Fef34FErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ConfigurationsDeleteAnalyticConfigurationInsightViewDefinitions49Fef34FError:
    def map(
        self, status_code: int, content: bytes
    ) -> ConfigurationsDeleteAnalyticConfigurationInsightViewDefinitions49Fef34FErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


configurations_delete_analytic_configuration_insight_view_definitions49_fef34_f_error_mapper: Final[
    ErrorMapper[ConfigurationsDeleteAnalyticConfigurationInsightViewDefinitions49Fef34FErrorBody]
] = _ConfigurationsDeleteAnalyticConfigurationInsightViewDefinitions49Fef34FError()
