from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ImportPostImportMappingC381049DErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ImportPostImportMappingC381049DError:
    def map(self, status_code: int, content: bytes) -> ImportPostImportMappingC381049DErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


import_post_import_mapping_c381049_d_error_mapper: Final[
    ErrorMapper[ImportPostImportMappingC381049DErrorBody]
] = _ImportPostImportMappingC381049DError()
