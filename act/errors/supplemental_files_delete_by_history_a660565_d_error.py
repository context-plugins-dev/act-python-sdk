from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SupplementalFilesDeleteByHistoryA660565DErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SupplementalFilesDeleteByHistoryA660565DError:
    def map(self, status_code: int, content: bytes) -> SupplementalFilesDeleteByHistoryA660565DErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


supplemental_files_delete_by_history_a660565_d_error_mapper: Final[
    ErrorMapper[SupplementalFilesDeleteByHistoryA660565DErrorBody]
] = _SupplementalFilesDeleteByHistoryA660565DError()
