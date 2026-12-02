from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TasksPutMarkTaskSnoozeAlarmsRead3A2Bcc86ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TasksPutMarkTaskSnoozeAlarmsRead3A2Bcc86Error:
    def map(self, status_code: int, content: bytes) -> TasksPutMarkTaskSnoozeAlarmsRead3A2Bcc86ErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


tasks_put_mark_task_snooze_alarms_read3_a2_bcc86_error_mapper: Final[
    ErrorMapper[TasksPutMarkTaskSnoozeAlarmsRead3A2Bcc86ErrorBody]
] = _TasksPutMarkTaskSnoozeAlarmsRead3A2Bcc86Error()
