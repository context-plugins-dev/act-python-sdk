from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SupplementalFilesGetLayoutDefinitionsA76A2FacErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SupplementalFilesGetLayoutDefinitionsA76A2FacError:
    def map(self, status_code: int, content: bytes) -> SupplementalFilesGetLayoutDefinitionsA76A2FacErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


supplemental_files_get_layout_definitions_a76_a2_fac_error_mapper: Final[
    ErrorMapper[SupplementalFilesGetLayoutDefinitionsA76A2FacErrorBody]
] = _SupplementalFilesGetLayoutDefinitionsA76A2FacError()
