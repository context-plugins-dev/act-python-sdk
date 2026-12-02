from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

NotesGet82Ba5566ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _NotesGet82Ba5566Error:
    def map(self, status_code: int, content: bytes) -> NotesGet82Ba5566ErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


notes_get82_ba5566_error_mapper: Final[ErrorMapper[NotesGet82Ba5566ErrorBody]] = _NotesGet82Ba5566Error()
