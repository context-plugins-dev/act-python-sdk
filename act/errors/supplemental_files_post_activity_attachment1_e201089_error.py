from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SupplementalFilesPostActivityAttachment1E201089ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SupplementalFilesPostActivityAttachment1E201089Error:
    def map(self, status_code: int, content: bytes) -> SupplementalFilesPostActivityAttachment1E201089ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 409 | 415 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


supplemental_files_post_activity_attachment1_e201089_error_mapper: Final[
    ErrorMapper[SupplementalFilesPostActivityAttachment1E201089ErrorBody]
] = _SupplementalFilesPostActivityAttachment1E201089Error()
