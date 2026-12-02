from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

MetadataInfoPostDropDownList15B36751ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _MetadataInfoPostDropDownList15B36751Error:
    def map(self, status_code: int, content: bytes) -> MetadataInfoPostDropDownList15B36751ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


metadata_info_post_drop_down_list15_b36751_error_mapper: Final[
    ErrorMapper[MetadataInfoPostDropDownList15B36751ErrorBody]
] = _MetadataInfoPostDropDownList15B36751Error()
