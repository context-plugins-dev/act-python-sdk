from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CorsDeleteAllowedCorsOriginC0A842D5ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CorsDeleteAllowedCorsOriginC0A842D5Error:
    def map(self, status_code: int, content: bytes) -> CorsDeleteAllowedCorsOriginC0A842D5ErrorBody:
        match status_code:
            case 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


cors_delete_allowed_cors_origin_c0_a842_d5_error_mapper: Final[
    ErrorMapper[CorsDeleteAllowedCorsOriginC0A842D5ErrorBody]
] = _CorsDeleteAllowedCorsOriginC0A842D5Error()
