from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

MetadataInfoPostCacheRefreshD813A0E2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _MetadataInfoPostCacheRefreshD813A0E2Error:
    def map(self, status_code: int, content: bytes) -> MetadataInfoPostCacheRefreshD813A0E2ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


metadata_info_post_cache_refresh_d813_a0_e2_error_mapper: Final[
    ErrorMapper[MetadataInfoPostCacheRefreshD813A0E2ErrorBody]
] = _MetadataInfoPostCacheRefreshD813A0E2Error()
