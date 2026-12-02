from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TasksGetAssociatedTasksFromContact416Bb7A5ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TasksGetAssociatedTasksFromContact416Bb7A5Error:
    def map(self, status_code: int, content: bytes) -> TasksGetAssociatedTasksFromContact416Bb7A5ErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


tasks_get_associated_tasks_from_contact416_bb7_a5_error_mapper: Final[
    ErrorMapper[TasksGetAssociatedTasksFromContact416Bb7A5ErrorBody]
] = _TasksGetAssociatedTasksFromContact416Bb7A5Error()
