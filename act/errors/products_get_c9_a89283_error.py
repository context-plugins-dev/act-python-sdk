from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ProductsGetC9A89283ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ProductsGetC9A89283Error:
    def map(self, status_code: int, content: bytes) -> ProductsGetC9A89283ErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


products_get_c9_a89283_error_mapper: Final[ErrorMapper[ProductsGetC9A89283ErrorBody]] = _ProductsGetC9A89283Error()
