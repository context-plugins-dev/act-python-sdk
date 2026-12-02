from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

MetadataInfoGetEntities76Edef77ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _MetadataInfoGetEntities76Edef77Error:
    def map(self, status_code: int, content: bytes) -> MetadataInfoGetEntities76Edef77ErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


metadata_info_get_entities76_edef77_error_mapper: Final[
    ErrorMapper[MetadataInfoGetEntities76Edef77ErrorBody]
] = _MetadataInfoGetEntities76Edef77Error()
