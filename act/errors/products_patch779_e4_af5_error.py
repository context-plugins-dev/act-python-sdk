from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ProductsPatch779E4Af5ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ProductsPatch779E4Af5Error:
    def map(self, status_code: int, content: bytes) -> ProductsPatch779E4Af5ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


products_patch779_e4_af5_error_mapper: Final[
    ErrorMapper[ProductsPatch779E4Af5ErrorBody]
] = _ProductsPatch779E4Af5Error()
