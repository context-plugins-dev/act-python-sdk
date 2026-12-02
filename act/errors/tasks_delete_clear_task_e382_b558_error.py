from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TasksDeleteClearTaskE382B558ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TasksDeleteClearTaskE382B558Error:
    def map(self, status_code: int, content: bytes) -> TasksDeleteClearTaskE382B558ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


tasks_delete_clear_task_e382_b558_error_mapper: Final[
    ErrorMapper[TasksDeleteClearTaskE382B558ErrorBody]
] = _TasksDeleteClearTaskE382B558Error()
