from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AnalyticsGetActivityByUserDetails703Ca4FbErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AnalyticsGetActivityByUserDetails703Ca4FbError:
    def map(self, status_code: int, content: bytes) -> AnalyticsGetActivityByUserDetails703Ca4FbErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


analytics_get_activity_by_user_details703_ca4_fb_error_mapper: Final[
    ErrorMapper[AnalyticsGetActivityByUserDetails703Ca4FbErrorBody]
] = _AnalyticsGetActivityByUserDetails703Ca4FbError()
