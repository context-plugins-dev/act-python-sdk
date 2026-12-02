from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DatabaseGetDatabaseBackupA1F60887ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DatabaseGetDatabaseBackupA1F60887Error:
    def map(self, status_code: int, content: bytes) -> DatabaseGetDatabaseBackupA1F60887ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


database_get_database_backup_a1_f60887_error_mapper: Final[
    ErrorMapper[DatabaseGetDatabaseBackupA1F60887ErrorBody]
] = _DatabaseGetDatabaseBackupA1F60887Error()
