from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TeamsGet0D2F7Cc7ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TeamsGet0D2F7Cc7Error:
    def map(self, status_code: int, content: bytes) -> TeamsGet0D2F7Cc7ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


teams_get0_d2_f7_cc7_error_mapper: Final[ErrorMapper[TeamsGet0D2F7Cc7ErrorBody]] = _TeamsGet0D2F7Cc7Error()
