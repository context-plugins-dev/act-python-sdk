from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

NotesDeleteNoteFromContact285Bfdc0ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _NotesDeleteNoteFromContact285Bfdc0Error:
    def map(self, status_code: int, content: bytes) -> NotesDeleteNoteFromContact285Bfdc0ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


notes_delete_note_from_contact285_bfdc0_error_mapper: Final[
    ErrorMapper[NotesDeleteNoteFromContact285Bfdc0ErrorBody]
] = _NotesDeleteNoteFromContact285Bfdc0Error()
