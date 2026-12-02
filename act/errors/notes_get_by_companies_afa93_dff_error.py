from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

NotesGetByCompaniesAfa93DffErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _NotesGetByCompaniesAfa93DffError:
    def map(self, status_code: int, content: bytes) -> NotesGetByCompaniesAfa93DffErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


notes_get_by_companies_afa93_dff_error_mapper: Final[
    ErrorMapper[NotesGetByCompaniesAfa93DffErrorBody]
] = _NotesGetByCompaniesAfa93DffError()
