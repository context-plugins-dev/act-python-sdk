from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DocumentTypesGetHistoryTypesByDocumentType82E4F41AErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DocumentTypesGetHistoryTypesByDocumentType82E4F41AError:
    def map(self, status_code: int, content: bytes) -> DocumentTypesGetHistoryTypesByDocumentType82E4F41AErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


document_types_get_history_types_by_document_type82_e4_f41_a_error_mapper: Final[
    ErrorMapper[DocumentTypesGetHistoryTypesByDocumentType82E4F41AErrorBody]
] = _DocumentTypesGetHistoryTypesByDocumentType82E4F41AError()
