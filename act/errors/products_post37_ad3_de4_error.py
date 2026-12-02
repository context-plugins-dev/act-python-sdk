from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ProductsPost37Ad3De4ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ProductsPost37Ad3De4Error:
    def map(self, status_code: int, content: bytes) -> ProductsPost37Ad3De4ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


products_post37_ad3_de4_error_mapper: Final[ErrorMapper[ProductsPost37Ad3De4ErrorBody]] = _ProductsPost37Ad3De4Error()
