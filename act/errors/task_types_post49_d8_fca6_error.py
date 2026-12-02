from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TaskTypesPost49D8Fca6ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TaskTypesPost49D8Fca6Error:
    def map(self, status_code: int, content: bytes) -> TaskTypesPost49D8Fca6ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


task_types_post49_d8_fca6_error_mapper: Final[
    ErrorMapper[TaskTypesPost49D8Fca6ErrorBody]
] = _TaskTypesPost49D8Fca6Error()
