from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CustomEntitiesGetE50407CcErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CustomEntitiesGetE50407CcError:
    def map(self, status_code: int, content: bytes) -> CustomEntitiesGetE50407CcErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


custom_entities_get_e50407_cc_error_mapper: Final[
    ErrorMapper[CustomEntitiesGetE50407CcErrorBody]
] = _CustomEntitiesGetE50407CcError()
