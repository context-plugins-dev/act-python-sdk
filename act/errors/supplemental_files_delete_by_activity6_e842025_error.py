from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SupplementalFilesDeleteByActivity6E842025ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SupplementalFilesDeleteByActivity6E842025Error:
    def map(self, status_code: int, content: bytes) -> SupplementalFilesDeleteByActivity6E842025ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 423 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


supplemental_files_delete_by_activity6_e842025_error_mapper: Final[
    ErrorMapper[SupplementalFilesDeleteByActivity6E842025ErrorBody]
] = _SupplementalFilesDeleteByActivity6E842025Error()
