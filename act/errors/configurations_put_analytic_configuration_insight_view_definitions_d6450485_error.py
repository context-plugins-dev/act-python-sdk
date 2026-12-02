from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ConfigurationsPutAnalyticConfigurationInsightViewDefinitionsD6450485ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ConfigurationsPutAnalyticConfigurationInsightViewDefinitionsD6450485Error:
    def map(
        self, status_code: int, content: bytes
    ) -> ConfigurationsPutAnalyticConfigurationInsightViewDefinitionsD6450485ErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


configurations_put_analytic_configuration_insight_view_definitions_d6450485_error_mapper: Final[
    ErrorMapper[ConfigurationsPutAnalyticConfigurationInsightViewDefinitionsD6450485ErrorBody]
] = _ConfigurationsPutAnalyticConfigurationInsightViewDefinitionsD6450485Error()
