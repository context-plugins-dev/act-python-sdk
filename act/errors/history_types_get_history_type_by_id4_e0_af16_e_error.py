from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

HistoryTypesGetHistoryTypeById4E0Af16EErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _HistoryTypesGetHistoryTypeById4E0Af16EError:
    def map(self, status_code: int, content: bytes) -> HistoryTypesGetHistoryTypeById4E0Af16EErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


history_types_get_history_type_by_id4_e0_af16_e_error_mapper: Final[
    ErrorMapper[HistoryTypesGetHistoryTypeById4E0Af16EErrorBody]
] = _HistoryTypesGetHistoryTypeById4E0Af16EError()
