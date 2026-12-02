from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

NotesDisassociateNoteFromContact8Feb308DErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _NotesDisassociateNoteFromContact8Feb308DError:
    def map(self, status_code: int, content: bytes) -> NotesDisassociateNoteFromContact8Feb308DErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


notes_disassociate_note_from_contact8_feb308_d_error_mapper: Final[
    ErrorMapper[NotesDisassociateNoteFromContact8Feb308DErrorBody]
] = _NotesDisassociateNoteFromContact8Feb308DError()
