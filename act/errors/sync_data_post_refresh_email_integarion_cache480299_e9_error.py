from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SyncDataPostRefreshEmailIntegarionCache480299E9ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SyncDataPostRefreshEmailIntegarionCache480299E9Error:
    def map(self, status_code: int, content: bytes) -> SyncDataPostRefreshEmailIntegarionCache480299E9ErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


sync_data_post_refresh_email_integarion_cache480299_e9_error_mapper: Final[
    ErrorMapper[SyncDataPostRefreshEmailIntegarionCache480299E9ErrorBody]
] = _SyncDataPostRefreshEmailIntegarionCache480299E9Error()
