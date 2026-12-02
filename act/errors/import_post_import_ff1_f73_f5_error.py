from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ImportPostImportFf1F73F5ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ImportPostImportFf1F73F5Error:
    def map(self, status_code: int, content: bytes) -> ImportPostImportFf1F73F5ErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


import_post_import_ff1_f73_f5_error_mapper: Final[
    ErrorMapper[ImportPostImportFf1F73F5ErrorBody]
] = _ImportPostImportFf1F73F5Error()
