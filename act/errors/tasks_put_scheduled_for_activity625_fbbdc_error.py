from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TasksPutScheduledForActivity625FbbdcErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TasksPutScheduledForActivity625FbbdcError:
    def map(self, status_code: int, content: bytes) -> TasksPutScheduledForActivity625FbbdcErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


tasks_put_scheduled_for_activity625_fbbdc_error_mapper: Final[
    ErrorMapper[TasksPutScheduledForActivity625FbbdcErrorBody]
] = _TasksPutScheduledForActivity625FbbdcError()
