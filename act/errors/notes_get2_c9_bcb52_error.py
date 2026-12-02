from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

NotesGet2C9Bcb52ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _NotesGet2C9Bcb52Error:
    def map(self, status_code: int, content: bytes) -> NotesGet2C9Bcb52ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


notes_get2_c9_bcb52_error_mapper: Final[ErrorMapper[NotesGet2C9Bcb52ErrorBody]] = _NotesGet2C9Bcb52Error()
