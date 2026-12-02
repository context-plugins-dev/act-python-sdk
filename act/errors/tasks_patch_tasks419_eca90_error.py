from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TasksPatchTasks419Eca90ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TasksPatchTasks419Eca90Error:
    def map(self, status_code: int, content: bytes) -> TasksPatchTasks419Eca90ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


tasks_patch_tasks419_eca90_error_mapper: Final[
    ErrorMapper[TasksPatchTasks419Eca90ErrorBody]
] = _TasksPatchTasks419Eca90Error()
