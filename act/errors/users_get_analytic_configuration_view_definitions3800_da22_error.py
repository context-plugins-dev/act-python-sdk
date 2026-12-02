from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UsersGetAnalyticConfigurationViewDefinitions3800Da22ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UsersGetAnalyticConfigurationViewDefinitions3800Da22Error:
    def map(self, status_code: int, content: bytes) -> UsersGetAnalyticConfigurationViewDefinitions3800Da22ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


users_get_analytic_configuration_view_definitions3800_da22_error_mapper: Final[
    ErrorMapper[UsersGetAnalyticConfigurationViewDefinitions3800Da22ErrorBody]
] = _UsersGetAnalyticConfigurationViewDefinitions3800Da22Error()
