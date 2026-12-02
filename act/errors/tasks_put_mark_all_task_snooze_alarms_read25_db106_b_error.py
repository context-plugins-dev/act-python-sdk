from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TasksPutMarkAllTaskSnoozeAlarmsRead25Db106BErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TasksPutMarkAllTaskSnoozeAlarmsRead25Db106BError:
    def map(self, status_code: int, content: bytes) -> TasksPutMarkAllTaskSnoozeAlarmsRead25Db106BErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


tasks_put_mark_all_task_snooze_alarms_read25_db106_b_error_mapper: Final[
    ErrorMapper[TasksPutMarkAllTaskSnoozeAlarmsRead25Db106BErrorBody]
] = _TasksPutMarkAllTaskSnoozeAlarmsRead25Db106BError()
