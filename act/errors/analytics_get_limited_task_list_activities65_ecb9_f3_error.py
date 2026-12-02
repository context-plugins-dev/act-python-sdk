from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AnalyticsGetLimitedTaskListActivities65Ecb9F3ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AnalyticsGetLimitedTaskListActivities65Ecb9F3Error:
    def map(self, status_code: int, content: bytes) -> AnalyticsGetLimitedTaskListActivities65Ecb9F3ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


analytics_get_limited_task_list_activities65_ecb9_f3_error_mapper: Final[
    ErrorMapper[AnalyticsGetLimitedTaskListActivities65Ecb9F3ErrorBody]
] = _AnalyticsGetLimitedTaskListActivities65Ecb9F3Error()
