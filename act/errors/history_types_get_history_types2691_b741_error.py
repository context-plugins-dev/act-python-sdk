from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

HistoryTypesGetHistoryTypes2691B741ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _HistoryTypesGetHistoryTypes2691B741Error:
    def map(self, status_code: int, content: bytes) -> HistoryTypesGetHistoryTypes2691B741ErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


history_types_get_history_types2691_b741_error_mapper: Final[
    ErrorMapper[HistoryTypesGetHistoryTypes2691B741ErrorBody]
] = _HistoryTypesGetHistoryTypes2691B741Error()
