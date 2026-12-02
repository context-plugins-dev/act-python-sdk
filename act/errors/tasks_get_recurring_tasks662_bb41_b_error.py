from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TasksGetRecurringTasks662Bb41BErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TasksGetRecurringTasks662Bb41BError:
    def map(self, status_code: int, content: bytes) -> TasksGetRecurringTasks662Bb41BErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


tasks_get_recurring_tasks662_bb41_b_error_mapper: Final[
    ErrorMapper[TasksGetRecurringTasks662Bb41BErrorBody]
] = _TasksGetRecurringTasks662Bb41BError()
