from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TaskTypesGetCa70Dd31ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TaskTypesGetCa70Dd31Error:
    def map(self, status_code: int, content: bytes) -> TaskTypesGetCa70Dd31ErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


task_types_get_ca70_dd31_error_mapper: Final[ErrorMapper[TaskTypesGetCa70Dd31ErrorBody]] = _TaskTypesGetCa70Dd31Error()
