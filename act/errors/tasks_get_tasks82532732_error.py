from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TasksGetTasks82532732ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TasksGetTasks82532732Error:
    def map(self, status_code: int, content: bytes) -> TasksGetTasks82532732ErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


tasks_get_tasks82532732_error_mapper: Final[ErrorMapper[TasksGetTasks82532732ErrorBody]] = _TasksGetTasks82532732Error()
