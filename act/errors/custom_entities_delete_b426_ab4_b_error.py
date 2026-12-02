from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CustomEntitiesDeleteB426Ab4BErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CustomEntitiesDeleteB426Ab4BError:
    def map(self, status_code: int, content: bytes) -> CustomEntitiesDeleteB426Ab4BErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


custom_entities_delete_b426_ab4_b_error_mapper: Final[
    ErrorMapper[CustomEntitiesDeleteB426Ab4BErrorBody]
] = _CustomEntitiesDeleteB426Ab4BError()
