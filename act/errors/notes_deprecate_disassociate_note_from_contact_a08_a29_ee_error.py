from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

NotesDeprecateDisassociateNoteFromContactA08A29EeErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _NotesDeprecateDisassociateNoteFromContactA08A29EeError:
    def map(self, status_code: int, content: bytes) -> NotesDeprecateDisassociateNoteFromContactA08A29EeErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


notes_deprecate_disassociate_note_from_contact_a08_a29_ee_error_mapper: Final[
    ErrorMapper[NotesDeprecateDisassociateNoteFromContactA08A29EeErrorBody]
] = _NotesDeprecateDisassociateNoteFromContactA08A29EeError()
