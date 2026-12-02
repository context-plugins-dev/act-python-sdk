from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TasksPutTasksF1B2C288ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TasksPutTasksF1B2C288Error:
    def map(self, status_code: int, content: bytes) -> TasksPutTasksF1B2C288ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


tasks_put_tasks_f1_b2_c288_error_mapper: Final[
    ErrorMapper[TasksPutTasksF1B2C288ErrorBody]
] = _TasksPutTasksF1B2C288Error()
