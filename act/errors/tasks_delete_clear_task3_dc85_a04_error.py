from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TasksDeleteClearTask3Dc85A04ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TasksDeleteClearTask3Dc85A04Error:
    def map(self, status_code: int, content: bytes) -> TasksDeleteClearTask3Dc85A04ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


tasks_delete_clear_task3_dc85_a04_error_mapper: Final[
    ErrorMapper[TasksDeleteClearTask3Dc85A04ErrorBody]
] = _TasksDeleteClearTask3Dc85A04Error()
