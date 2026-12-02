from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

HistoryPostE2B6CabdErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _HistoryPostE2B6CabdError:
    def map(self, status_code: int, content: bytes) -> HistoryPostE2B6CabdErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


history_post_e2_b6_cabd_error_mapper: Final[ErrorMapper[HistoryPostE2B6CabdErrorBody]] = _HistoryPostE2B6CabdError()
