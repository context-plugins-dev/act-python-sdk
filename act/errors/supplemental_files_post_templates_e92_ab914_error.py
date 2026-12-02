from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SupplementalFilesPostTemplatesE92Ab914ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SupplementalFilesPostTemplatesE92Ab914Error:
    def map(self, status_code: int, content: bytes) -> SupplementalFilesPostTemplatesE92Ab914ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 409 | 415 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


supplemental_files_post_templates_e92_ab914_error_mapper: Final[
    ErrorMapper[SupplementalFilesPostTemplatesE92Ab914ErrorBody]
] = _SupplementalFilesPostTemplatesE92Ab914Error()
