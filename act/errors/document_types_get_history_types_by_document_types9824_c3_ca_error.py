from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DocumentTypesGetHistoryTypesByDocumentTypes9824C3CaErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DocumentTypesGetHistoryTypesByDocumentTypes9824C3CaError:
    def map(self, status_code: int, content: bytes) -> DocumentTypesGetHistoryTypesByDocumentTypes9824C3CaErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


document_types_get_history_types_by_document_types9824_c3_ca_error_mapper: Final[
    ErrorMapper[DocumentTypesGetHistoryTypesByDocumentTypes9824C3CaErrorBody]
] = _DocumentTypesGetHistoryTypesByDocumentTypes9824C3CaError()
