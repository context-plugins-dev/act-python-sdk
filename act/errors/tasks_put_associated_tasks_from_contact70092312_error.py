from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TasksPutAssociatedTasksFromContact70092312ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TasksPutAssociatedTasksFromContact70092312Error:
    def map(self, status_code: int, content: bytes) -> TasksPutAssociatedTasksFromContact70092312ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


tasks_put_associated_tasks_from_contact70092312_error_mapper: Final[
    ErrorMapper[TasksPutAssociatedTasksFromContact70092312ErrorBody]
] = _TasksPutAssociatedTasksFromContact70092312Error()
