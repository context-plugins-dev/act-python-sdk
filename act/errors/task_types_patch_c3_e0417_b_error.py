from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TaskTypesPatchC3E0417BErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TaskTypesPatchC3E0417BError:
    def map(self, status_code: int, content: bytes) -> TaskTypesPatchC3E0417BErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


task_types_patch_c3_e0417_b_error_mapper: Final[
    ErrorMapper[TaskTypesPatchC3E0417BErrorBody]
] = _TaskTypesPatchC3E0417BError()
