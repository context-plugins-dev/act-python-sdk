from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AnalyticsGetCustomDataDetailsAe15B56BErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AnalyticsGetCustomDataDetailsAe15B56BError:
    def map(self, status_code: int, content: bytes) -> AnalyticsGetCustomDataDetailsAe15B56BErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


analytics_get_custom_data_details_ae15_b56_b_error_mapper: Final[
    ErrorMapper[AnalyticsGetCustomDataDetailsAe15B56BErrorBody]
] = _AnalyticsGetCustomDataDetailsAe15B56BError()
