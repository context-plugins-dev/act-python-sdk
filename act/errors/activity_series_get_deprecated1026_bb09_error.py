from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ActivitySeriesGetDeprecated1026Bb09ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ActivitySeriesGetDeprecated1026Bb09Error:
    def map(self, status_code: int, content: bytes) -> ActivitySeriesGetDeprecated1026Bb09ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


activity_series_get_deprecated1026_bb09_error_mapper: Final[
    ErrorMapper[ActivitySeriesGetDeprecated1026Bb09ErrorBody]
] = _ActivitySeriesGetDeprecated1026Bb09Error()
