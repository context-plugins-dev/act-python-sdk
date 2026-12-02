from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DatabasePostLock59B1C239ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DatabasePostLock59B1C239Error:
    def map(self, status_code: int, content: bytes) -> DatabasePostLock59B1C239ErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


database_post_lock59_b1_c239_error_mapper: Final[
    ErrorMapper[DatabasePostLock59B1C239ErrorBody]
] = _DatabasePostLock59B1C239Error()
