from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

HistoryGetByCompanyD8603D38ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _HistoryGetByCompanyD8603D38Error:
    def map(self, status_code: int, content: bytes) -> HistoryGetByCompanyD8603D38ErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


history_get_by_company_d8603_d38_error_mapper: Final[
    ErrorMapper[HistoryGetByCompanyD8603D38ErrorBody]
] = _HistoryGetByCompanyD8603D38Error()
