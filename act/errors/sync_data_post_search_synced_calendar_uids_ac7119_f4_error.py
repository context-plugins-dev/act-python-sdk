from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SyncDataPostSearchSyncedCalendarUidsAc7119F4ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SyncDataPostSearchSyncedCalendarUidsAc7119F4Error:
    def map(self, status_code: int, content: bytes) -> SyncDataPostSearchSyncedCalendarUidsAc7119F4ErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


sync_data_post_search_synced_calendar_uids_ac7119_f4_error_mapper: Final[
    ErrorMapper[SyncDataPostSearchSyncedCalendarUidsAc7119F4ErrorBody]
] = _SyncDataPostSearchSyncedCalendarUidsAc7119F4Error()
