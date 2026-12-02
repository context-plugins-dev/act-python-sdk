from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SupplementalFilesPostHistoryAttachmentsB509Af9DErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SupplementalFilesPostHistoryAttachmentsB509Af9DError:
    def map(self, status_code: int, content: bytes) -> SupplementalFilesPostHistoryAttachmentsB509Af9DErrorBody:
        match status_code:
            case 400 | 401 | 404 | 409 | 415 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


supplemental_files_post_history_attachments_b509_af9_d_error_mapper: Final[
    ErrorMapper[SupplementalFilesPostHistoryAttachmentsB509Af9DErrorBody]
] = _SupplementalFilesPostHistoryAttachmentsB509Af9DError()
