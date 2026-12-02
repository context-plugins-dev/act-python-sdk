from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CustomEntitiesPost4Be499F1ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CustomEntitiesPost4Be499F1Error:
    def map(self, status_code: int, content: bytes) -> CustomEntitiesPost4Be499F1ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


custom_entities_post4_be499_f1_error_mapper: Final[
    ErrorMapper[CustomEntitiesPost4Be499F1ErrorBody]
] = _CustomEntitiesPost4Be499F1Error()
