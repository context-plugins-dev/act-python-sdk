from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

NotesPut3281Df1BErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _NotesPut3281Df1BError:
    def map(self, status_code: int, content: bytes) -> NotesPut3281Df1BErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


notes_put3281_df1_b_error_mapper: Final[ErrorMapper[NotesPut3281Df1BErrorBody]] = _NotesPut3281Df1BError()
