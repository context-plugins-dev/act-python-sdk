from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TasksGetTaskPriorities7082F9FfErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TasksGetTaskPriorities7082F9FfError:
    def map(self, status_code: int, content: bytes) -> TasksGetTaskPriorities7082F9FfErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


tasks_get_task_priorities7082_f9_ff_error_mapper: Final[
    ErrorMapper[TasksGetTaskPriorities7082F9FfErrorBody]
] = _TasksGetTaskPriorities7082F9FfError()
