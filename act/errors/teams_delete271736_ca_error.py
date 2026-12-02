from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TeamsDelete271736CaErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TeamsDelete271736CaError:
    def map(self, status_code: int, content: bytes) -> TeamsDelete271736CaErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


teams_delete271736_ca_error_mapper: Final[ErrorMapper[TeamsDelete271736CaErrorBody]] = _TeamsDelete271736CaError()
