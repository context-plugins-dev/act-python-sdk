from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TasksGetRecurringTasks6D8Fb44EErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TasksGetRecurringTasks6D8Fb44EError:
    def map(self, status_code: int, content: bytes) -> TasksGetRecurringTasks6D8Fb44EErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


tasks_get_recurring_tasks6_d8_fb44_e_error_mapper: Final[
    ErrorMapper[TasksGetRecurringTasks6D8Fb44EErrorBody]
] = _TasksGetRecurringTasks6D8Fb44EError()
