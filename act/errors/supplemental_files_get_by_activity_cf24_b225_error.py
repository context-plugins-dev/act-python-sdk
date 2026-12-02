from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SupplementalFilesGetByActivityCf24B225ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SupplementalFilesGetByActivityCf24B225Error:
    def map(self, status_code: int, content: bytes) -> SupplementalFilesGetByActivityCf24B225ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


supplemental_files_get_by_activity_cf24_b225_error_mapper: Final[
    ErrorMapper[SupplementalFilesGetByActivityCf24B225ErrorBody]
] = _SupplementalFilesGetByActivityCf24B225Error()
