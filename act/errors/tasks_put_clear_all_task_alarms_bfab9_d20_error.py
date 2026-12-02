from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TasksPutClearAllTaskAlarmsBfab9D20ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TasksPutClearAllTaskAlarmsBfab9D20Error:
    def map(self, status_code: int, content: bytes) -> TasksPutClearAllTaskAlarmsBfab9D20ErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


tasks_put_clear_all_task_alarms_bfab9_d20_error_mapper: Final[
    ErrorMapper[TasksPutClearAllTaskAlarmsBfab9D20ErrorBody]
] = _TasksPutClearAllTaskAlarmsBfab9D20Error()
