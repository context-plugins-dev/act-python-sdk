from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

MetadataInfoGetFields387Ca408ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _MetadataInfoGetFields387Ca408Error:
    def map(self, status_code: int, content: bytes) -> MetadataInfoGetFields387Ca408ErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


metadata_info_get_fields387_ca408_error_mapper: Final[
    ErrorMapper[MetadataInfoGetFields387Ca408ErrorBody]
] = _MetadataInfoGetFields387Ca408Error()
