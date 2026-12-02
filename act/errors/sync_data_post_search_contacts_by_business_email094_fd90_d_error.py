from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SyncDataPostSearchContactsByBusinessEmail094Fd90DErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SyncDataPostSearchContactsByBusinessEmail094Fd90DError:
    def map(self, status_code: int, content: bytes) -> SyncDataPostSearchContactsByBusinessEmail094Fd90DErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


sync_data_post_search_contacts_by_business_email094_fd90_d_error_mapper: Final[
    ErrorMapper[SyncDataPostSearchContactsByBusinessEmail094Fd90DErrorBody]
] = _SyncDataPostSearchContactsByBusinessEmail094Fd90DError()
