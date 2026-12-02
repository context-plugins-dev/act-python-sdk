from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TasksPutClearTask0212212AErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TasksPutClearTask0212212AError:
    def map(self, status_code: int, content: bytes) -> TasksPutClearTask0212212AErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


tasks_put_clear_task0212212_a_error_mapper: Final[
    ErrorMapper[TasksPutClearTask0212212AErrorBody]
] = _TasksPutClearTask0212212AError()
