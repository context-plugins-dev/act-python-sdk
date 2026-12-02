from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TasksDeleteRecurringTasks82Deae6FErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TasksDeleteRecurringTasks82Deae6FError:
    def map(self, status_code: int, content: bytes) -> TasksDeleteRecurringTasks82Deae6FErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


tasks_delete_recurring_tasks82_deae6_f_error_mapper: Final[
    ErrorMapper[TasksDeleteRecurringTasks82Deae6FErrorBody]
] = _TasksDeleteRecurringTasks82Deae6FError()
