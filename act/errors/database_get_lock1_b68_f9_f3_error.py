from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DatabaseGetLock1B68F9F3ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DatabaseGetLock1B68F9F3Error:
    def map(self, status_code: int, content: bytes) -> DatabaseGetLock1B68F9F3ErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


database_get_lock1_b68_f9_f3_error_mapper: Final[
    ErrorMapper[DatabaseGetLock1B68F9F3ErrorBody]
] = _DatabaseGetLock1B68F9F3Error()
