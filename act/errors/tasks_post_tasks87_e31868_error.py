from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TasksPostTasks87E31868ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TasksPostTasks87E31868Error:
    def map(self, status_code: int, content: bytes) -> TasksPostTasks87E31868ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


tasks_post_tasks87_e31868_error_mapper: Final[
    ErrorMapper[TasksPostTasks87E31868ErrorBody]
] = _TasksPostTasks87E31868Error()
