from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

MetadataInfoGetField76332063ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _MetadataInfoGetField76332063Error:
    def map(self, status_code: int, content: bytes) -> MetadataInfoGetField76332063ErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


metadata_info_get_field76332063_error_mapper: Final[
    ErrorMapper[MetadataInfoGetField76332063ErrorBody]
] = _MetadataInfoGetField76332063Error()
