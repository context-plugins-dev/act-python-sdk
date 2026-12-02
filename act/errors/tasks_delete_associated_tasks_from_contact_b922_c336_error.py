from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TasksDeleteAssociatedTasksFromContactB922C336ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TasksDeleteAssociatedTasksFromContactB922C336Error:
    def map(self, status_code: int, content: bytes) -> TasksDeleteAssociatedTasksFromContactB922C336ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


tasks_delete_associated_tasks_from_contact_b922_c336_error_mapper: Final[
    ErrorMapper[TasksDeleteAssociatedTasksFromContactB922C336ErrorBody]
] = _TasksDeleteAssociatedTasksFromContactB922C336Error()
