from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CustomEntitiesPutE2Ee1D22ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CustomEntitiesPutE2Ee1D22Error:
    def map(self, status_code: int, content: bytes) -> CustomEntitiesPutE2Ee1D22ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


custom_entities_put_e2_ee1_d22_error_mapper: Final[
    ErrorMapper[CustomEntitiesPutE2Ee1D22ErrorBody]
] = _CustomEntitiesPutE2Ee1D22Error()
