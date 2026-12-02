from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ProductsGet00075A29ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ProductsGet00075A29Error:
    def map(self, status_code: int, content: bytes) -> ProductsGet00075A29ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


products_get00075_a29_error_mapper: Final[ErrorMapper[ProductsGet00075A29ErrorBody]] = _ProductsGet00075A29Error()
