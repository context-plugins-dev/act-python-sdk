from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SupplementalFilesPostDocumentAttachments32Fdfb20ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SupplementalFilesPostDocumentAttachments32Fdfb20Error:
    def map(self, status_code: int, content: bytes) -> SupplementalFilesPostDocumentAttachments32Fdfb20ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 409 | 415 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


supplemental_files_post_document_attachments32_fdfb20_error_mapper: Final[
    ErrorMapper[SupplementalFilesPostDocumentAttachments32Fdfb20ErrorBody]
] = _SupplementalFilesPostDocumentAttachments32Fdfb20Error()
