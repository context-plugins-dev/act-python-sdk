from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

HistoryTypesGetDeprecatedHistoryTypes76F493AbErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _HistoryTypesGetDeprecatedHistoryTypes76F493AbError:
    def map(self, status_code: int, content: bytes) -> HistoryTypesGetDeprecatedHistoryTypes76F493AbErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


history_types_get_deprecated_history_types76_f493_ab_error_mapper: Final[
    ErrorMapper[HistoryTypesGetDeprecatedHistoryTypes76F493AbErrorBody]
] = _HistoryTypesGetDeprecatedHistoryTypes76F493AbError()
