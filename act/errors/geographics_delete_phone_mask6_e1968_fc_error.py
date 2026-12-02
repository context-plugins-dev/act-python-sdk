from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GeographicsDeletePhoneMask6E1968FcErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GeographicsDeletePhoneMask6E1968FcError:
    def map(self, status_code: int, content: bytes) -> GeographicsDeletePhoneMask6E1968FcErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


geographics_delete_phone_mask6_e1968_fc_error_mapper: Final[
    ErrorMapper[GeographicsDeletePhoneMask6E1968FcErrorBody]
] = _GeographicsDeletePhoneMask6E1968FcError()
