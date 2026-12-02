from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

HistoryPutContactInHistory59F6F097ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _HistoryPutContactInHistory59F6F097Error:
    def map(self, status_code: int, content: bytes) -> HistoryPutContactInHistory59F6F097ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


history_put_contact_in_history59_f6_f097_error_mapper: Final[
    ErrorMapper[HistoryPutContactInHistory59F6F097ErrorBody]
] = _HistoryPutContactInHistory59F6F097Error()
