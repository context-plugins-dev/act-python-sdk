from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

MetadataInfoGetAllowedDataTypesC0Bd5F64ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _MetadataInfoGetAllowedDataTypesC0Bd5F64Error:
    def map(self, status_code: int, content: bytes) -> MetadataInfoGetAllowedDataTypesC0Bd5F64ErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


metadata_info_get_allowed_data_types_c0_bd5_f64_error_mapper: Final[
    ErrorMapper[MetadataInfoGetAllowedDataTypesC0Bd5F64ErrorBody]
] = _MetadataInfoGetAllowedDataTypesC0Bd5F64Error()
