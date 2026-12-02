from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DatabasePostDemoData8Bc3A811ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DatabasePostDemoData8Bc3A811Error:
    def map(self, status_code: int, content: bytes) -> DatabasePostDemoData8Bc3A811ErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


database_post_demo_data8_bc3_a811_error_mapper: Final[
    ErrorMapper[DatabasePostDemoData8Bc3A811ErrorBody]
] = _DatabasePostDemoData8Bc3A811Error()
