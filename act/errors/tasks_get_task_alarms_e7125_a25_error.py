from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TasksGetTaskAlarmsE7125A25ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TasksGetTaskAlarmsE7125A25Error:
    def map(self, status_code: int, content: bytes) -> TasksGetTaskAlarmsE7125A25ErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


tasks_get_task_alarms_e7125_a25_error_mapper: Final[
    ErrorMapper[TasksGetTaskAlarmsE7125A25ErrorBody]
] = _TasksGetTaskAlarmsE7125A25Error()
