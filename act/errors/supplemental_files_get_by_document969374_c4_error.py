from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SupplementalFilesGetByDocument969374C4ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SupplementalFilesGetByDocument969374C4Error:
    def map(self, status_code: int, content: bytes) -> SupplementalFilesGetByDocument969374C4ErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


supplemental_files_get_by_document969374_c4_error_mapper: Final[
    ErrorMapper[SupplementalFilesGetByDocument969374C4ErrorBody]
] = _SupplementalFilesGetByDocument969374C4Error()
