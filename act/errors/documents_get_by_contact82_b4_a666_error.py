from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DocumentsGetByContact82B4A666ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DocumentsGetByContact82B4A666Error:
    def map(self, status_code: int, content: bytes) -> DocumentsGetByContact82B4A666ErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


documents_get_by_contact82_b4_a666_error_mapper: Final[
    ErrorMapper[DocumentsGetByContact82B4A666ErrorBody]
] = _DocumentsGetByContact82B4A666Error()
