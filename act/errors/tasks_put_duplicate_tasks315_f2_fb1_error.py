from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TasksPutDuplicateTasks315F2Fb1ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TasksPutDuplicateTasks315F2Fb1Error:
    def map(self, status_code: int, content: bytes) -> TasksPutDuplicateTasks315F2Fb1ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


tasks_put_duplicate_tasks315_f2_fb1_error_mapper: Final[
    ErrorMapper[TasksPutDuplicateTasks315F2Fb1ErrorBody]
] = _TasksPutDuplicateTasks315F2Fb1Error()
