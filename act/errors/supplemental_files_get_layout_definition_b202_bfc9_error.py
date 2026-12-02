from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SupplementalFilesGetLayoutDefinitionB202Bfc9ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SupplementalFilesGetLayoutDefinitionB202Bfc9Error:
    def map(self, status_code: int, content: bytes) -> SupplementalFilesGetLayoutDefinitionB202Bfc9ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


supplemental_files_get_layout_definition_b202_bfc9_error_mapper: Final[
    ErrorMapper[SupplementalFilesGetLayoutDefinitionB202Bfc9ErrorBody]
] = _SupplementalFilesGetLayoutDefinitionB202Bfc9Error()
