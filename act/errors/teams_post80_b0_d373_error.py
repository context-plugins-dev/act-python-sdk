from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TeamsPost80B0D373ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TeamsPost80B0D373Error:
    def map(self, status_code: int, content: bytes) -> TeamsPost80B0D373ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


teams_post80_b0_d373_error_mapper: Final[ErrorMapper[TeamsPost80B0D373ErrorBody]] = _TeamsPost80B0D373Error()
