from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SupplementalFilesDeleteByDocumentD3D6Ec90ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SupplementalFilesDeleteByDocumentD3D6Ec90Error:
    def map(self, status_code: int, content: bytes) -> SupplementalFilesDeleteByDocumentD3D6Ec90ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 423 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


supplemental_files_delete_by_document_d3_d6_ec90_error_mapper: Final[
    ErrorMapper[SupplementalFilesDeleteByDocumentD3D6Ec90ErrorBody]
] = _SupplementalFilesDeleteByDocumentD3D6Ec90Error()
