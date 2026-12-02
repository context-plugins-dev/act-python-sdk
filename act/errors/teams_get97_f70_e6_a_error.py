from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TeamsGet97F70E6AErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TeamsGet97F70E6AError:
    def map(self, status_code: int, content: bytes) -> TeamsGet97F70E6AErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


teams_get97_f70_e6_a_error_mapper: Final[ErrorMapper[TeamsGet97F70E6AErrorBody]] = _TeamsGet97F70E6AError()
