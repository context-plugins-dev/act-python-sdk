from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TasksPutClearTaskAlarmsA1Bc070FErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TasksPutClearTaskAlarmsA1Bc070FError:
    def map(self, status_code: int, content: bytes) -> TasksPutClearTaskAlarmsA1Bc070FErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


tasks_put_clear_task_alarms_a1_bc070_f_error_mapper: Final[
    ErrorMapper[TasksPutClearTaskAlarmsA1Bc070FErrorBody]
] = _TasksPutClearTaskAlarmsA1Bc070FError()
