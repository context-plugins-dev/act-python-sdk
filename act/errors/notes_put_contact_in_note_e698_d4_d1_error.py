from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

NotesPutContactInNoteE698D4D1ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _NotesPutContactInNoteE698D4D1Error:
    def map(self, status_code: int, content: bytes) -> NotesPutContactInNoteE698D4D1ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


notes_put_contact_in_note_e698_d4_d1_error_mapper: Final[
    ErrorMapper[NotesPutContactInNoteE698D4D1ErrorBody]
] = _NotesPutContactInNoteE698D4D1Error()
