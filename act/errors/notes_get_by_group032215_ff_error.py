from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

NotesGetByGroup032215FfErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _NotesGetByGroup032215FfError:
    def map(self, status_code: int, content: bytes) -> NotesGetByGroup032215FfErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


notes_get_by_group032215_ff_error_mapper: Final[
    ErrorMapper[NotesGetByGroup032215FfErrorBody]
] = _NotesGetByGroup032215FfError()
