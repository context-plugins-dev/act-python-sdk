from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

MetadataInfoGetField43A47Ef1ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _MetadataInfoGetField43A47Ef1Error:
    def map(self, status_code: int, content: bytes) -> MetadataInfoGetField43A47Ef1ErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


metadata_info_get_field43_a47_ef1_error_mapper: Final[
    ErrorMapper[MetadataInfoGetField43A47Ef1ErrorBody]
] = _MetadataInfoGetField43A47Ef1Error()
