from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DocumentsDelete279427F5ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DocumentsDelete279427F5Error:
    def map(self, status_code: int, content: bytes) -> DocumentsDelete279427F5ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 423 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


documents_delete279427_f5_error_mapper: Final[
    ErrorMapper[DocumentsDelete279427F5ErrorBody]
] = _DocumentsDelete279427F5Error()
