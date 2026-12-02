from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SyncDataPostSearchSyncedExternalId8F2C702DErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SyncDataPostSearchSyncedExternalId8F2C702DError:
    def map(self, status_code: int, content: bytes) -> SyncDataPostSearchSyncedExternalId8F2C702DErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


sync_data_post_search_synced_external_id8_f2_c702_d_error_mapper: Final[
    ErrorMapper[SyncDataPostSearchSyncedExternalId8F2C702DErrorBody]
] = _SyncDataPostSearchSyncedExternalId8F2C702DError()
