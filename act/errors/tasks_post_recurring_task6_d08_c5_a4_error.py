from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TasksPostRecurringTask6D08C5A4ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TasksPostRecurringTask6D08C5A4Error:
    def map(self, status_code: int, content: bytes) -> TasksPostRecurringTask6D08C5A4ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


tasks_post_recurring_task6_d08_c5_a4_error_mapper: Final[
    ErrorMapper[TasksPostRecurringTask6D08C5A4ErrorBody]
] = _TasksPostRecurringTask6D08C5A4Error()
