from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ConfigurationsPutAnalyticConfigurationMyActViewDefinitions63Cd19DcErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ConfigurationsPutAnalyticConfigurationMyActViewDefinitions63Cd19DcError:
    def map(
        self, status_code: int, content: bytes
    ) -> ConfigurationsPutAnalyticConfigurationMyActViewDefinitions63Cd19DcErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


configurations_put_analytic_configuration_my_act_view_definitions63_cd19_dc_error_mapper: Final[
    ErrorMapper[ConfigurationsPutAnalyticConfigurationMyActViewDefinitions63Cd19DcErrorBody]
] = _ConfigurationsPutAnalyticConfigurationMyActViewDefinitions63Cd19DcError()
