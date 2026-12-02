from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UsersDeleteAnalyticConfigurationViewDefinitionsBde9Ad07ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UsersDeleteAnalyticConfigurationViewDefinitionsBde9Ad07Error:
    def map(self, status_code: int, content: bytes) -> UsersDeleteAnalyticConfigurationViewDefinitionsBde9Ad07ErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


users_delete_analytic_configuration_view_definitions_bde9_ad07_error_mapper: Final[
    ErrorMapper[UsersDeleteAnalyticConfigurationViewDefinitionsBde9Ad07ErrorBody]
] = _UsersDeleteAnalyticConfigurationViewDefinitionsBde9Ad07Error()
