from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GeographicsPutDefaultPhoneMaskB645F864ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GeographicsPutDefaultPhoneMaskB645F864Error:
    def map(self, status_code: int, content: bytes) -> GeographicsPutDefaultPhoneMaskB645F864ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


geographics_put_default_phone_mask_b645_f864_error_mapper: Final[
    ErrorMapper[GeographicsPutDefaultPhoneMaskB645F864ErrorBody]
] = _GeographicsPutDefaultPhoneMaskB645F864Error()
