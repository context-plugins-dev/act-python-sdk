from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TasksPutClearTask4Bc27298ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TasksPutClearTask4Bc27298Error:
    def map(self, status_code: int, content: bytes) -> TasksPutClearTask4Bc27298ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


tasks_put_clear_task4_bc27298_error_mapper: Final[
    ErrorMapper[TasksPutClearTask4Bc27298ErrorBody]
] = _TasksPutClearTask4Bc27298Error()
