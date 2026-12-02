from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CorsGetAllowedCors656A6DcaErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CorsGetAllowedCors656A6DcaError:
    def map(self, status_code: int, content: bytes) -> CorsGetAllowedCors656A6DcaErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


cors_get_allowed_cors656_a6_dca_error_mapper: Final[
    ErrorMapper[CorsGetAllowedCors656A6DcaErrorBody]
] = _CorsGetAllowedCors656A6DcaError()
