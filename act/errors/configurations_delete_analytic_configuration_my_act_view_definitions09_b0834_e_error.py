from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ConfigurationsDeleteAnalyticConfigurationMyActViewDefinitions09B0834EErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ConfigurationsDeleteAnalyticConfigurationMyActViewDefinitions09B0834EError:
    def map(
        self, status_code: int, content: bytes
    ) -> ConfigurationsDeleteAnalyticConfigurationMyActViewDefinitions09B0834EErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


configurations_delete_analytic_configuration_my_act_view_definitions09_b0834_e_error_mapper: Final[
    ErrorMapper[ConfigurationsDeleteAnalyticConfigurationMyActViewDefinitions09B0834EErrorBody]
] = _ConfigurationsDeleteAnalyticConfigurationMyActViewDefinitions09B0834EError()
