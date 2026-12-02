from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

NotesPostDe6D7616ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _NotesPostDe6D7616Error:
    def map(self, status_code: int, content: bytes) -> NotesPostDe6D7616ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


notes_post_de6_d7616_error_mapper: Final[ErrorMapper[NotesPostDe6D7616ErrorBody]] = _NotesPostDe6D7616Error()
