from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TeamsPatch90233207ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TeamsPatch90233207Error:
    def map(self, status_code: int, content: bytes) -> TeamsPatch90233207ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


teams_patch90233207_error_mapper: Final[ErrorMapper[TeamsPatch90233207ErrorBody]] = _TeamsPatch90233207Error()
