from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ConfigurationsGetAnalyticConfigurationKpiViewDefinitions8C0032C7ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ConfigurationsGetAnalyticConfigurationKpiViewDefinitions8C0032C7Error:
    def map(
        self, status_code: int, content: bytes
    ) -> ConfigurationsGetAnalyticConfigurationKpiViewDefinitions8C0032C7ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


configurations_get_analytic_configuration_kpi_view_definitions8_c0032_c7_error_mapper: Final[
    ErrorMapper[ConfigurationsGetAnalyticConfigurationKpiViewDefinitions8C0032C7ErrorBody]
] = _ConfigurationsGetAnalyticConfigurationKpiViewDefinitions8C0032C7Error()
