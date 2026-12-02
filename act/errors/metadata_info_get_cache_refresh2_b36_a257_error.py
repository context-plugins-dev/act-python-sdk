from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

MetadataInfoGetCacheRefresh2B36A257ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _MetadataInfoGetCacheRefresh2B36A257Error:
    def map(self, status_code: int, content: bytes) -> MetadataInfoGetCacheRefresh2B36A257ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


metadata_info_get_cache_refresh2_b36_a257_error_mapper: Final[
    ErrorMapper[MetadataInfoGetCacheRefresh2B36A257ErrorBody]
] = _MetadataInfoGetCacheRefresh2B36A257Error()
