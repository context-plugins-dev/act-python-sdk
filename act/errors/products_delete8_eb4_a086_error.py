from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ProductsDelete8Eb4A086ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ProductsDelete8Eb4A086Error:
    def map(self, status_code: int, content: bytes) -> ProductsDelete8Eb4A086ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


products_delete8_eb4_a086_error_mapper: Final[
    ErrorMapper[ProductsDelete8Eb4A086ErrorBody]
] = _ProductsDelete8Eb4A086Error()
