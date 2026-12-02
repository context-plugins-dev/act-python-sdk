from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CustomEntitiesGet534E3316ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CustomEntitiesGet534E3316Error:
    def map(self, status_code: int, content: bytes) -> CustomEntitiesGet534E3316ErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


custom_entities_get534_e3316_error_mapper: Final[
    ErrorMapper[CustomEntitiesGet534E3316ErrorBody]
] = _CustomEntitiesGet534E3316Error()
