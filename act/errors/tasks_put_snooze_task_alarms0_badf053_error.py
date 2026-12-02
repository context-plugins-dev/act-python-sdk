from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TasksPutSnoozeTaskAlarms0Badf053ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TasksPutSnoozeTaskAlarms0Badf053Error:
    def map(self, status_code: int, content: bytes) -> TasksPutSnoozeTaskAlarms0Badf053ErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


tasks_put_snooze_task_alarms0_badf053_error_mapper: Final[
    ErrorMapper[TasksPutSnoozeTaskAlarms0Badf053ErrorBody]
] = _TasksPutSnoozeTaskAlarms0Badf053Error()
