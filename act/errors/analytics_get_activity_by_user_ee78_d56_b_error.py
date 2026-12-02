from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AnalyticsGetActivityByUserEe78D56BErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AnalyticsGetActivityByUserEe78D56BError:
    def map(self, status_code: int, content: bytes) -> AnalyticsGetActivityByUserEe78D56BErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


analytics_get_activity_by_user_ee78_d56_b_error_mapper: Final[
    ErrorMapper[AnalyticsGetActivityByUserEe78D56BErrorBody]
] = _AnalyticsGetActivityByUserEe78D56BError()
