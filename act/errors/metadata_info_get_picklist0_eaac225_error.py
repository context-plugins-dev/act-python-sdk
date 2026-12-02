from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

MetadataInfoGetPicklist0Eaac225ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _MetadataInfoGetPicklist0Eaac225Error:
    def map(self, status_code: int, content: bytes) -> MetadataInfoGetPicklist0Eaac225ErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


metadata_info_get_picklist0_eaac225_error_mapper: Final[
    ErrorMapper[MetadataInfoGetPicklist0Eaac225ErrorBody]
] = _MetadataInfoGetPicklist0Eaac225Error()
