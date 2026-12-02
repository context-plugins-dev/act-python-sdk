from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TasksPutDuplicateTasks207483BeErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TasksPutDuplicateTasks207483BeError:
    def map(self, status_code: int, content: bytes) -> TasksPutDuplicateTasks207483BeErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


tasks_put_duplicate_tasks207483_be_error_mapper: Final[
    ErrorMapper[TasksPutDuplicateTasks207483BeErrorBody]
] = _TasksPutDuplicateTasks207483BeError()
