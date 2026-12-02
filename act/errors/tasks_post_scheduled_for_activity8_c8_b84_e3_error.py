from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TasksPostScheduledForActivity8C8B84E3ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TasksPostScheduledForActivity8C8B84E3Error:
    def map(self, status_code: int, content: bytes) -> TasksPostScheduledForActivity8C8B84E3ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


tasks_post_scheduled_for_activity8_c8_b84_e3_error_mapper: Final[
    ErrorMapper[TasksPostScheduledForActivity8C8B84E3ErrorBody]
] = _TasksPostScheduledForActivity8C8B84E3Error()
