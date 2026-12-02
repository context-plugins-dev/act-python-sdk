from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DocumentsGet7Bf30D0CErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DocumentsGet7Bf30D0CError:
    def map(self, status_code: int, content: bytes) -> DocumentsGet7Bf30D0CErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


documents_get7_bf30_d0_c_error_mapper: Final[ErrorMapper[DocumentsGet7Bf30D0CErrorBody]] = _DocumentsGet7Bf30D0CError()
