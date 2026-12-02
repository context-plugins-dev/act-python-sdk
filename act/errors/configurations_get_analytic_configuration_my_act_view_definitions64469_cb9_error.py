from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ConfigurationsGetAnalyticConfigurationMyActViewDefinitions64469Cb9ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ConfigurationsGetAnalyticConfigurationMyActViewDefinitions64469Cb9Error:
    def map(
        self, status_code: int, content: bytes
    ) -> ConfigurationsGetAnalyticConfigurationMyActViewDefinitions64469Cb9ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


configurations_get_analytic_configuration_my_act_view_definitions64469_cb9_error_mapper: Final[
    ErrorMapper[ConfigurationsGetAnalyticConfigurationMyActViewDefinitions64469Cb9ErrorBody]
] = _ConfigurationsGetAnalyticConfigurationMyActViewDefinitions64469Cb9Error()
