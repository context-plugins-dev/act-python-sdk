from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CorsGetAllowedCors949584D1ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CorsGetAllowedCors949584D1Error:
    def map(self, status_code: int, content: bytes) -> CorsGetAllowedCors949584D1ErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


cors_get_allowed_cors949584_d1_error_mapper: Final[
    ErrorMapper[CorsGetAllowedCors949584D1ErrorBody]
] = _CorsGetAllowedCors949584D1Error()
