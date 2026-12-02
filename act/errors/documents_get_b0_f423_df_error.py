from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DocumentsGetB0F423DfErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DocumentsGetB0F423DfError:
    def map(self, status_code: int, content: bytes) -> DocumentsGetB0F423DfErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


documents_get_b0_f423_df_error_mapper: Final[ErrorMapper[DocumentsGetB0F423DfErrorBody]] = _DocumentsGetB0F423DfError()
