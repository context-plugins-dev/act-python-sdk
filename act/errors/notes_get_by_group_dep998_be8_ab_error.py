from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

NotesGetByGroupDep998Be8AbErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _NotesGetByGroupDep998Be8AbError:
    def map(self, status_code: int, content: bytes) -> NotesGetByGroupDep998Be8AbErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


notes_get_by_group_dep998_be8_ab_error_mapper: Final[
    ErrorMapper[NotesGetByGroupDep998Be8AbErrorBody]
] = _NotesGetByGroupDep998Be8AbError()
