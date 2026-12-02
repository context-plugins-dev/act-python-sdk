from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ImportGetImportResult0Bf82A0AErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ImportGetImportResult0Bf82A0AError:
    def map(self, status_code: int, content: bytes) -> ImportGetImportResult0Bf82A0AErrorBody:
        match status_code:
            case 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


import_get_import_result0_bf82_a0_a_error_mapper: Final[
    ErrorMapper[ImportGetImportResult0Bf82A0AErrorBody]
] = _ImportGetImportResult0Bf82A0AError()
