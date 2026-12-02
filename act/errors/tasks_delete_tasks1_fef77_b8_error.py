from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TasksDeleteTasks1Fef77B8ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TasksDeleteTasks1Fef77B8Error:
    def map(self, status_code: int, content: bytes) -> TasksDeleteTasks1Fef77B8ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


tasks_delete_tasks1_fef77_b8_error_mapper: Final[
    ErrorMapper[TasksDeleteTasks1Fef77B8ErrorBody]
] = _TasksDeleteTasks1Fef77B8Error()
