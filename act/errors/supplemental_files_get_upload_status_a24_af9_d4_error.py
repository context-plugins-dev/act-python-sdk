from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SupplementalFilesGetUploadStatusA24Af9D4ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SupplementalFilesGetUploadStatusA24Af9D4Error:
    def map(self, status_code: int, content: bytes) -> SupplementalFilesGetUploadStatusA24Af9D4ErrorBody:
        match status_code:
            case 400 | 401:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


supplemental_files_get_upload_status_a24_af9_d4_error_mapper: Final[
    ErrorMapper[SupplementalFilesGetUploadStatusA24Af9D4ErrorBody]
] = _SupplementalFilesGetUploadStatusA24Af9D4Error()
