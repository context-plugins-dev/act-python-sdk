from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TaskTypesPut85Cd258CErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TaskTypesPut85Cd258CError:
    def map(self, status_code: int, content: bytes) -> TaskTypesPut85Cd258CErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


task_types_put85_cd258_c_error_mapper: Final[ErrorMapper[TaskTypesPut85Cd258CErrorBody]] = _TaskTypesPut85Cd258CError()
