from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TasksGetTasksA7Ae9362ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TasksGetTasksA7Ae9362Error:
    def map(self, status_code: int, content: bytes) -> TasksGetTasksA7Ae9362ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


tasks_get_tasks_a7_ae9362_error_mapper: Final[
    ErrorMapper[TasksGetTasksA7Ae9362ErrorBody]
] = _TasksGetTasksA7Ae9362Error()
