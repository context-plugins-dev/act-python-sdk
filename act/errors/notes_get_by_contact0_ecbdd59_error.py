from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

NotesGetByContact0Ecbdd59ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _NotesGetByContact0Ecbdd59Error:
    def map(self, status_code: int, content: bytes) -> NotesGetByContact0Ecbdd59ErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


notes_get_by_contact0_ecbdd59_error_mapper: Final[
    ErrorMapper[NotesGetByContact0Ecbdd59ErrorBody]
] = _NotesGetByContact0Ecbdd59Error()
