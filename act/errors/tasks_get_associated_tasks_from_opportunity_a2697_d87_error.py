from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TasksGetAssociatedTasksFromOpportunityA2697D87ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TasksGetAssociatedTasksFromOpportunityA2697D87Error:
    def map(self, status_code: int, content: bytes) -> TasksGetAssociatedTasksFromOpportunityA2697D87ErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


tasks_get_associated_tasks_from_opportunity_a2697_d87_error_mapper: Final[
    ErrorMapper[TasksGetAssociatedTasksFromOpportunityA2697D87ErrorBody]
] = _TasksGetAssociatedTasksFromOpportunityA2697D87Error()
