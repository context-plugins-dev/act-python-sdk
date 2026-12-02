from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SupplementalFilesGetByNoteE6495E1BErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SupplementalFilesGetByNoteE6495E1BError:
    def map(self, status_code: int, content: bytes) -> SupplementalFilesGetByNoteE6495E1BErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


supplemental_files_get_by_note_e6495_e1_b_error_mapper: Final[
    ErrorMapper[SupplementalFilesGetByNoteE6495E1BErrorBody]
] = _SupplementalFilesGetByNoteE6495E1BError()
