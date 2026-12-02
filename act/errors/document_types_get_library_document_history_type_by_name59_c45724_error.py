from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DocumentTypesGetLibraryDocumentHistoryTypeByName59C45724ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DocumentTypesGetLibraryDocumentHistoryTypeByName59C45724Error:
    def map(
        self, status_code: int, content: bytes
    ) -> DocumentTypesGetLibraryDocumentHistoryTypeByName59C45724ErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


document_types_get_library_document_history_type_by_name59_c45724_error_mapper: Final[
    ErrorMapper[DocumentTypesGetLibraryDocumentHistoryTypeByName59C45724ErrorBody]
] = _DocumentTypesGetLibraryDocumentHistoryTypeByName59C45724Error()
