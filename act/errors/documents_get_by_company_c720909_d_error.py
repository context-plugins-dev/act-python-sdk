from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DocumentsGetByCompanyC720909DErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DocumentsGetByCompanyC720909DError:
    def map(self, status_code: int, content: bytes) -> DocumentsGetByCompanyC720909DErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


documents_get_by_company_c720909_d_error_mapper: Final[
    ErrorMapper[DocumentsGetByCompanyC720909DErrorBody]
] = _DocumentsGetByCompanyC720909DError()
