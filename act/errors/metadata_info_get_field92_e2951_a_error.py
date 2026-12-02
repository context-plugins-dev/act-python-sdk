from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

MetadataInfoGetField92E2951AErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _MetadataInfoGetField92E2951AError:
    def map(self, status_code: int, content: bytes) -> MetadataInfoGetField92E2951AErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


metadata_info_get_field92_e2951_a_error_mapper: Final[
    ErrorMapper[MetadataInfoGetField92E2951AErrorBody]
] = _MetadataInfoGetField92E2951AError()
