from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DatabasePostDatabase2Ebcd826ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DatabasePostDatabase2Ebcd826Error:
    def map(self, status_code: int, content: bytes) -> DatabasePostDatabase2Ebcd826ErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


database_post_database2_ebcd826_error_mapper: Final[
    ErrorMapper[DatabasePostDatabase2Ebcd826ErrorBody]
] = _DatabasePostDatabase2Ebcd826Error()
