from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TasksGetAssociatedTasksFromGroupDcedde6DErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TasksGetAssociatedTasksFromGroupDcedde6DError:
    def map(self, status_code: int, content: bytes) -> TasksGetAssociatedTasksFromGroupDcedde6DErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


tasks_get_associated_tasks_from_group_dcedde6_d_error_mapper: Final[
    ErrorMapper[TasksGetAssociatedTasksFromGroupDcedde6DErrorBody]
] = _TasksGetAssociatedTasksFromGroupDcedde6DError()
