from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

HistoryPut5Ef99B3DErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _HistoryPut5Ef99B3DError:
    def map(self, status_code: int, content: bytes) -> HistoryPut5Ef99B3DErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


history_put5_ef99_b3_d_error_mapper: Final[ErrorMapper[HistoryPut5Ef99B3DErrorBody]] = _HistoryPut5Ef99B3DError()
