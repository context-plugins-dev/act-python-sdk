from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TaskTypesPatchUpdateBatchOfActivityTasksDe61FfcdErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TaskTypesPatchUpdateBatchOfActivityTasksDe61FfcdError:
    def map(self, status_code: int, content: bytes) -> TaskTypesPatchUpdateBatchOfActivityTasksDe61FfcdErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


task_types_patch_update_batch_of_activity_tasks_de61_ffcd_error_mapper: Final[
    ErrorMapper[TaskTypesPatchUpdateBatchOfActivityTasksDe61FfcdErrorBody]
] = _TaskTypesPatchUpdateBatchOfActivityTasksDe61FfcdError()
