from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

MetadataInfoPostFieldAd1Fa9C5ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _MetadataInfoPostFieldAd1Fa9C5Error:
    def map(self, status_code: int, content: bytes) -> MetadataInfoPostFieldAd1Fa9C5ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


metadata_info_post_field_ad1_fa9_c5_error_mapper: Final[
    ErrorMapper[MetadataInfoPostFieldAd1Fa9C5ErrorBody]
] = _MetadataInfoPostFieldAd1Fa9C5Error()
