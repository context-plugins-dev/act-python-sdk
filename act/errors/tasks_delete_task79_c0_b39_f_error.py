from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TasksDeleteTask79C0B39FErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TasksDeleteTask79C0B39FError:
    def map(self, status_code: int, content: bytes) -> TasksDeleteTask79C0B39FErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


tasks_delete_task79_c0_b39_f_error_mapper: Final[
    ErrorMapper[TasksDeleteTask79C0B39FErrorBody]
] = _TasksDeleteTask79C0B39FError()
