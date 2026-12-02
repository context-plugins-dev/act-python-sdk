from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

NotesDelete158A8476ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _NotesDelete158A8476Error:
    def map(self, status_code: int, content: bytes) -> NotesDelete158A8476ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


notes_delete158_a8476_error_mapper: Final[ErrorMapper[NotesDelete158A8476ErrorBody]] = _NotesDelete158A8476Error()
