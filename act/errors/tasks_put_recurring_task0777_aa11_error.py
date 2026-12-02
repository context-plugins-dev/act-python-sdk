from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TasksPutRecurringTask0777Aa11ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TasksPutRecurringTask0777Aa11Error:
    def map(self, status_code: int, content: bytes) -> TasksPutRecurringTask0777Aa11ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


tasks_put_recurring_task0777_aa11_error_mapper: Final[
    ErrorMapper[TasksPutRecurringTask0777Aa11ErrorBody]
] = _TasksPutRecurringTask0777Aa11Error()
