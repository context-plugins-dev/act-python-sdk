from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DatabaseDeleteDatabaseBackup13928FfbErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DatabaseDeleteDatabaseBackup13928FfbError:
    def map(self, status_code: int, content: bytes) -> DatabaseDeleteDatabaseBackup13928FfbErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


database_delete_database_backup13928_ffb_error_mapper: Final[
    ErrorMapper[DatabaseDeleteDatabaseBackup13928FfbErrorBody]
] = _DatabaseDeleteDatabaseBackup13928FfbError()
