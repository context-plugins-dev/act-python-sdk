from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TeamsPutDe1E6972ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TeamsPutDe1E6972Error:
    def map(self, status_code: int, content: bytes) -> TeamsPutDe1E6972ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


teams_put_de1_e6972_error_mapper: Final[ErrorMapper[TeamsPutDe1E6972ErrorBody]] = _TeamsPutDe1E6972Error()
