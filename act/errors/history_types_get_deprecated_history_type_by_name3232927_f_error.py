from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

HistoryTypesGetDeprecatedHistoryTypeByName3232927FErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _HistoryTypesGetDeprecatedHistoryTypeByName3232927FError:
    def map(self, status_code: int, content: bytes) -> HistoryTypesGetDeprecatedHistoryTypeByName3232927FErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


history_types_get_deprecated_history_type_by_name3232927_f_error_mapper: Final[
    ErrorMapper[HistoryTypesGetDeprecatedHistoryTypeByName3232927FErrorBody]
] = _HistoryTypesGetDeprecatedHistoryTypeByName3232927FError()
