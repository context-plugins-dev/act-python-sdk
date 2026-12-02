from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SupplementalFilesDeleteByNote6C96060FErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SupplementalFilesDeleteByNote6C96060FError:
    def map(self, status_code: int, content: bytes) -> SupplementalFilesDeleteByNote6C96060FErrorBody:
        match status_code:
            case 400 | 401 | 404 | 423 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


supplemental_files_delete_by_note6_c96060_f_error_mapper: Final[
    ErrorMapper[SupplementalFilesDeleteByNote6C96060FErrorBody]
] = _SupplementalFilesDeleteByNote6C96060FError()
