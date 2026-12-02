from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

MetadataInfoGetDropDownPickListItems452A074FErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _MetadataInfoGetDropDownPickListItems452A074FError:
    def map(self, status_code: int, content: bytes) -> MetadataInfoGetDropDownPickListItems452A074FErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


metadata_info_get_drop_down_pick_list_items452_a074_f_error_mapper: Final[
    ErrorMapper[MetadataInfoGetDropDownPickListItems452A074FErrorBody]
] = _MetadataInfoGetDropDownPickListItems452A074FError()
