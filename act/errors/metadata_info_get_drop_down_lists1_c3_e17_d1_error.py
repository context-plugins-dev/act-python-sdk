from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

MetadataInfoGetDropDownLists1C3E17D1ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _MetadataInfoGetDropDownLists1C3E17D1Error:
    def map(self, status_code: int, content: bytes) -> MetadataInfoGetDropDownLists1C3E17D1ErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


metadata_info_get_drop_down_lists1_c3_e17_d1_error_mapper: Final[
    ErrorMapper[MetadataInfoGetDropDownLists1C3E17D1ErrorBody]
] = _MetadataInfoGetDropDownLists1C3E17D1Error()
