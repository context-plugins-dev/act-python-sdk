from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AnalyticsGetCustomDataB83Cb8C8ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AnalyticsGetCustomDataB83Cb8C8Error:
    def map(self, status_code: int, content: bytes) -> AnalyticsGetCustomDataB83Cb8C8ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


analytics_get_custom_data_b83_cb8_c8_error_mapper: Final[
    ErrorMapper[AnalyticsGetCustomDataB83Cb8C8ErrorBody]
] = _AnalyticsGetCustomDataB83Cb8C8Error()
