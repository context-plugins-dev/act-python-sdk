from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

MetadataInfoGetDropDownPickListItemC1E8E2A4ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _MetadataInfoGetDropDownPickListItemC1E8E2A4Error:
    def map(self, status_code: int, content: bytes) -> MetadataInfoGetDropDownPickListItemC1E8E2A4ErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


metadata_info_get_drop_down_pick_list_item_c1_e8_e2_a4_error_mapper: Final[
    ErrorMapper[MetadataInfoGetDropDownPickListItemC1E8E2A4ErrorBody]
] = _MetadataInfoGetDropDownPickListItemC1E8E2A4Error()
