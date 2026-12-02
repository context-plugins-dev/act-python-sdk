from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ActivitySeriesPostDeprecated3028Aef2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ActivitySeriesPostDeprecated3028Aef2Error:
    def map(self, status_code: int, content: bytes) -> ActivitySeriesPostDeprecated3028Aef2ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


activity_series_post_deprecated3028_aef2_error_mapper: Final[
    ErrorMapper[ActivitySeriesPostDeprecated3028Aef2ErrorBody]
] = _ActivitySeriesPostDeprecated3028Aef2Error()
