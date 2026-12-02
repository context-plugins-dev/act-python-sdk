from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TasksPutClearTaskAlarmsMulti6D1600DdErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TasksPutClearTaskAlarmsMulti6D1600DdError:
    def map(self, status_code: int, content: bytes) -> TasksPutClearTaskAlarmsMulti6D1600DdErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


tasks_put_clear_task_alarms_multi6_d1600_dd_error_mapper: Final[
    ErrorMapper[TasksPutClearTaskAlarmsMulti6D1600DdErrorBody]
] = _TasksPutClearTaskAlarmsMulti6D1600DdError()
