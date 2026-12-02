from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ConfigurationsPutAnalyticConfigurationKpiViewDefinitions7F2F92D8ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ConfigurationsPutAnalyticConfigurationKpiViewDefinitions7F2F92D8Error:
    def map(
        self, status_code: int, content: bytes
    ) -> ConfigurationsPutAnalyticConfigurationKpiViewDefinitions7F2F92D8ErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


configurations_put_analytic_configuration_kpi_view_definitions7_f2_f92_d8_error_mapper: Final[
    ErrorMapper[ConfigurationsPutAnalyticConfigurationKpiViewDefinitions7F2F92D8ErrorBody]
] = _ConfigurationsPutAnalyticConfigurationKpiViewDefinitions7F2F92D8Error()
