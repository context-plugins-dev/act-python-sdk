from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TaskTypesGetById82B0E217ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TaskTypesGetById82B0E217Error:
    def map(self, status_code: int, content: bytes) -> TaskTypesGetById82B0E217ErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


task_types_get_by_id82_b0_e217_error_mapper: Final[
    ErrorMapper[TaskTypesGetById82B0E217ErrorBody]
] = _TaskTypesGetById82B0E217Error()
