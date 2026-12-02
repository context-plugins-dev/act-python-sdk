from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SupplementalFilesGetByHistoryC6Fd6D97ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SupplementalFilesGetByHistoryC6Fd6D97Error:
    def map(self, status_code: int, content: bytes) -> SupplementalFilesGetByHistoryC6Fd6D97ErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


supplemental_files_get_by_history_c6_fd6_d97_error_mapper: Final[
    ErrorMapper[SupplementalFilesGetByHistoryC6Fd6D97ErrorBody]
] = _SupplementalFilesGetByHistoryC6Fd6D97Error()
