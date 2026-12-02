from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

NotesPatch5F3A0F8FErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _NotesPatch5F3A0F8FError:
    def map(self, status_code: int, content: bytes) -> NotesPatch5F3A0F8FErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


notes_patch5_f3_a0_f8_f_error_mapper: Final[ErrorMapper[NotesPatch5F3A0F8FErrorBody]] = _NotesPatch5F3A0F8FError()
