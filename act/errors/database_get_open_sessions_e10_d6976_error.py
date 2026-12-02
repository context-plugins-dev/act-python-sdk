from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DatabaseGetOpenSessionsE10D6976ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DatabaseGetOpenSessionsE10D6976Error:
    def map(self, status_code: int, content: bytes) -> DatabaseGetOpenSessionsE10D6976ErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


database_get_open_sessions_e10_d6976_error_mapper: Final[
    ErrorMapper[DatabaseGetOpenSessionsE10D6976ErrorBody]
] = _DatabaseGetOpenSessionsE10D6976Error()
