from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DatabasePostUnlock2Cd3Dc88ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DatabasePostUnlock2Cd3Dc88Error:
    def map(self, status_code: int, content: bytes) -> DatabasePostUnlock2Cd3Dc88ErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


database_post_unlock2_cd3_dc88_error_mapper: Final[
    ErrorMapper[DatabasePostUnlock2Cd3Dc88ErrorBody]
] = _DatabasePostUnlock2Cd3Dc88Error()
