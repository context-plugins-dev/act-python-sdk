from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SupplementalFilesPostNoteAttachmentsAcc89468ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SupplementalFilesPostNoteAttachmentsAcc89468Error:
    def map(self, status_code: int, content: bytes) -> SupplementalFilesPostNoteAttachmentsAcc89468ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 409 | 415 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


supplemental_files_post_note_attachments_acc89468_error_mapper: Final[
    ErrorMapper[SupplementalFilesPostNoteAttachmentsAcc89468ErrorBody]
] = _SupplementalFilesPostNoteAttachmentsAcc89468Error()
