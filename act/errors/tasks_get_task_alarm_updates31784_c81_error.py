from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TasksGetTaskAlarmUpdates31784C81ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TasksGetTaskAlarmUpdates31784C81Error:
    def map(self, status_code: int, content: bytes) -> TasksGetTaskAlarmUpdates31784C81ErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


tasks_get_task_alarm_updates31784_c81_error_mapper: Final[
    ErrorMapper[TasksGetTaskAlarmUpdates31784C81ErrorBody]
] = _TasksGetTaskAlarmUpdates31784C81Error()
