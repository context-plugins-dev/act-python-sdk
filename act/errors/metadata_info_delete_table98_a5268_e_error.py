from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

MetadataInfoDeleteTable98A5268EErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _MetadataInfoDeleteTable98A5268EError:
    def map(self, status_code: int, content: bytes) -> MetadataInfoDeleteTable98A5268EErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


metadata_info_delete_table98_a5268_e_error_mapper: Final[
    ErrorMapper[MetadataInfoDeleteTable98A5268EErrorBody]
] = _MetadataInfoDeleteTable98A5268EError()
