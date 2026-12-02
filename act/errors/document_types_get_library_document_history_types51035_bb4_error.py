from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DocumentTypesGetLibraryDocumentHistoryTypes51035Bb4ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DocumentTypesGetLibraryDocumentHistoryTypes51035Bb4Error:
    def map(self, status_code: int, content: bytes) -> DocumentTypesGetLibraryDocumentHistoryTypes51035Bb4ErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


document_types_get_library_document_history_types51035_bb4_error_mapper: Final[
    ErrorMapper[DocumentTypesGetLibraryDocumentHistoryTypes51035Bb4ErrorBody]
] = _DocumentTypesGetLibraryDocumentHistoryTypes51035Bb4Error()
