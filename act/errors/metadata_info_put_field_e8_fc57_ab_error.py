from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

MetadataInfoPutFieldE8Fc57AbErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _MetadataInfoPutFieldE8Fc57AbError:
    def map(self, status_code: int, content: bytes) -> MetadataInfoPutFieldE8Fc57AbErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


metadata_info_put_field_e8_fc57_ab_error_mapper: Final[
    ErrorMapper[MetadataInfoPutFieldE8Fc57AbErrorBody]
] = _MetadataInfoPutFieldE8Fc57AbError()
