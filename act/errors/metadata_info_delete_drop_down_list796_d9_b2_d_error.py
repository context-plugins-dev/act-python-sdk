from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

MetadataInfoDeleteDropDownList796D9B2DErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _MetadataInfoDeleteDropDownList796D9B2DError:
    def map(self, status_code: int, content: bytes) -> MetadataInfoDeleteDropDownList796D9B2DErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


metadata_info_delete_drop_down_list796_d9_b2_d_error_mapper: Final[
    ErrorMapper[MetadataInfoDeleteDropDownList796D9B2DErrorBody]
] = _MetadataInfoDeleteDropDownList796D9B2DError()
