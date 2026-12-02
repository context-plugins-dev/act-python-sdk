from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TasksGetTasks95690A14ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TasksGetTasks95690A14Error:
    def map(self, status_code: int, content: bytes) -> TasksGetTasks95690A14ErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


tasks_get_tasks95690_a14_error_mapper: Final[
    ErrorMapper[TasksGetTasks95690A14ErrorBody]
] = _TasksGetTasks95690A14Error()
