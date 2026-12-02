from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GeographicsGetPhoneFormatsDf3Dde31ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GeographicsGetPhoneFormatsDf3Dde31Error:
    def map(self, status_code: int, content: bytes) -> GeographicsGetPhoneFormatsDf3Dde31ErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


geographics_get_phone_formats_df3_dde31_error_mapper: Final[
    ErrorMapper[GeographicsGetPhoneFormatsDf3Dde31ErrorBody]
] = _GeographicsGetPhoneFormatsDf3Dde31Error()
