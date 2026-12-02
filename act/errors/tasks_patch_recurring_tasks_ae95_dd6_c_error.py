from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TasksPatchRecurringTasksAe95Dd6CErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TasksPatchRecurringTasksAe95Dd6CError:
    def map(self, status_code: int, content: bytes) -> TasksPatchRecurringTasksAe95Dd6CErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


tasks_patch_recurring_tasks_ae95_dd6_c_error_mapper: Final[
    ErrorMapper[TasksPatchRecurringTasksAe95Dd6CErrorBody]
] = _TasksPatchRecurringTasksAe95Dd6CError()
