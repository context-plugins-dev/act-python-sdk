from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

MetadataInfoDeleteField96Acdbd0ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _MetadataInfoDeleteField96Acdbd0Error:
    def map(self, status_code: int, content: bytes) -> MetadataInfoDeleteField96Acdbd0ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


metadata_info_delete_field96_acdbd0_error_mapper: Final[
    ErrorMapper[MetadataInfoDeleteField96Acdbd0ErrorBody]
] = _MetadataInfoDeleteField96Acdbd0Error()
