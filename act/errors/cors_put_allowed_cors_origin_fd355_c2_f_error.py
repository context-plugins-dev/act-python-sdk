from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CorsPutAllowedCorsOriginFd355C2FErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CorsPutAllowedCorsOriginFd355C2FError:
    def map(self, status_code: int, content: bytes) -> CorsPutAllowedCorsOriginFd355C2FErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


cors_put_allowed_cors_origin_fd355_c2_f_error_mapper: Final[
    ErrorMapper[CorsPutAllowedCorsOriginFd355C2FErrorBody]
] = _CorsPutAllowedCorsOriginFd355C2FError()
