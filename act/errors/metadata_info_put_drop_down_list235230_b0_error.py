from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

MetadataInfoPutDropDownList235230B0ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _MetadataInfoPutDropDownList235230B0Error:
    def map(self, status_code: int, content: bytes) -> MetadataInfoPutDropDownList235230B0ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


metadata_info_put_drop_down_list235230_b0_error_mapper: Final[
    ErrorMapper[MetadataInfoPutDropDownList235230B0ErrorBody]
] = _MetadataInfoPutDropDownList235230B0Error()
