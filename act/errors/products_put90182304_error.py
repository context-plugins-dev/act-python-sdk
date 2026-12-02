from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ProductsPut90182304ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ProductsPut90182304Error:
    def map(self, status_code: int, content: bytes) -> ProductsPut90182304ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


products_put90182304_error_mapper: Final[ErrorMapper[ProductsPut90182304ErrorBody]] = _ProductsPut90182304Error()
