from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UsersPutAnalyticConfigurationViewDefinitions676A59FaErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UsersPutAnalyticConfigurationViewDefinitions676A59FaError:
    def map(self, status_code: int, content: bytes) -> UsersPutAnalyticConfigurationViewDefinitions676A59FaErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


users_put_analytic_configuration_view_definitions676_a59_fa_error_mapper: Final[
    ErrorMapper[UsersPutAnalyticConfigurationViewDefinitions676A59FaErrorBody]
] = _UsersPutAnalyticConfigurationViewDefinitions676A59FaError()
