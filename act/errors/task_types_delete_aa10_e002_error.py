from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TaskTypesDeleteAa10E002ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TaskTypesDeleteAa10E002Error:
    def map(self, status_code: int, content: bytes) -> TaskTypesDeleteAa10E002ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


task_types_delete_aa10_e002_error_mapper: Final[
    ErrorMapper[TaskTypesDeleteAa10E002ErrorBody]
] = _TaskTypesDeleteAa10E002Error()
