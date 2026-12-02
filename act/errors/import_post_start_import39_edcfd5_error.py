from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ImportPostStartImport39Edcfd5ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ImportPostStartImport39Edcfd5Error:
    def map(self, status_code: int, content: bytes) -> ImportPostStartImport39Edcfd5ErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


import_post_start_import39_edcfd5_error_mapper: Final[
    ErrorMapper[ImportPostStartImport39Edcfd5ErrorBody]
] = _ImportPostStartImport39Edcfd5Error()
