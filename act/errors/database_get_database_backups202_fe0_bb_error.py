from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DatabaseGetDatabaseBackups202Fe0BbErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DatabaseGetDatabaseBackups202Fe0BbError:
    def map(self, status_code: int, content: bytes) -> DatabaseGetDatabaseBackups202Fe0BbErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


database_get_database_backups202_fe0_bb_error_mapper: Final[
    ErrorMapper[DatabaseGetDatabaseBackups202Fe0BbErrorBody]
] = _DatabaseGetDatabaseBackups202Fe0BbError()
