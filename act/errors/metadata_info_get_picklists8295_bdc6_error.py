from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

MetadataInfoGetPicklists8295Bdc6ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _MetadataInfoGetPicklists8295Bdc6Error:
    def map(self, status_code: int, content: bytes) -> MetadataInfoGetPicklists8295Bdc6ErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


metadata_info_get_picklists8295_bdc6_error_mapper: Final[
    ErrorMapper[MetadataInfoGetPicklists8295Bdc6ErrorBody]
] = _MetadataInfoGetPicklists8295Bdc6Error()
