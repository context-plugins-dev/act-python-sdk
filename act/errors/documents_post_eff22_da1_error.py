from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DocumentsPostEff22Da1ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DocumentsPostEff22Da1Error:
    def map(self, status_code: int, content: bytes) -> DocumentsPostEff22Da1ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


documents_post_eff22_da1_error_mapper: Final[
    ErrorMapper[DocumentsPostEff22Da1ErrorBody]
] = _DocumentsPostEff22Da1Error()
