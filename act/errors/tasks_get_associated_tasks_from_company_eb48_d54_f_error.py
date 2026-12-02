from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TasksGetAssociatedTasksFromCompanyEb48D54FErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TasksGetAssociatedTasksFromCompanyEb48D54FError:
    def map(self, status_code: int, content: bytes) -> TasksGetAssociatedTasksFromCompanyEb48D54FErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


tasks_get_associated_tasks_from_company_eb48_d54_f_error_mapper: Final[
    ErrorMapper[TasksGetAssociatedTasksFromCompanyEb48D54FErrorBody]
] = _TasksGetAssociatedTasksFromCompanyEb48D54FError()
