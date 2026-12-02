from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DatabasePutDatabaseBackup7E76A423ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DatabasePutDatabaseBackup7E76A423Error:
    def map(self, status_code: int, content: bytes) -> DatabasePutDatabaseBackup7E76A423ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


database_put_database_backup7_e76_a423_error_mapper: Final[
    ErrorMapper[DatabasePutDatabaseBackup7E76A423ErrorBody]
] = _DatabasePutDatabaseBackup7E76A423Error()
