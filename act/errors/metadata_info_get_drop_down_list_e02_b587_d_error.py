from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

MetadataInfoGetDropDownListE02B587DErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _MetadataInfoGetDropDownListE02B587DError:
    def map(self, status_code: int, content: bytes) -> MetadataInfoGetDropDownListE02B587DErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


metadata_info_get_drop_down_list_e02_b587_d_error_mapper: Final[
    ErrorMapper[MetadataInfoGetDropDownListE02B587DErrorBody]
] = _MetadataInfoGetDropDownListE02B587DError()
