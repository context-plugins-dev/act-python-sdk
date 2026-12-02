from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DatabasePostDatabaseBackupC5Ec02BeErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DatabasePostDatabaseBackupC5Ec02BeError:
    def map(self, status_code: int, content: bytes) -> DatabasePostDatabaseBackupC5Ec02BeErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


database_post_database_backup_c5_ec02_be_error_mapper: Final[
    ErrorMapper[DatabasePostDatabaseBackupC5Ec02BeErrorBody]
] = _DatabasePostDatabaseBackupC5Ec02BeError()
