from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ActivitySeriesGetDeprecatedFe2F02D8ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ActivitySeriesGetDeprecatedFe2F02D8Error:
    def map(self, status_code: int, content: bytes) -> ActivitySeriesGetDeprecatedFe2F02D8ErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


activity_series_get_deprecated_fe2_f02_d8_error_mapper: Final[
    ErrorMapper[ActivitySeriesGetDeprecatedFe2F02D8ErrorBody]
] = _ActivitySeriesGetDeprecatedFe2F02D8Error()
