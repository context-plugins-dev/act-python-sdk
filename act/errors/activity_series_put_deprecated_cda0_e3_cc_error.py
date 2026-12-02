from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ActivitySeriesPutDeprecatedCda0E3CcErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ActivitySeriesPutDeprecatedCda0E3CcError:
    def map(self, status_code: int, content: bytes) -> ActivitySeriesPutDeprecatedCda0E3CcErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


activity_series_put_deprecated_cda0_e3_cc_error_mapper: Final[
    ErrorMapper[ActivitySeriesPutDeprecatedCda0E3CcErrorBody]
] = _ActivitySeriesPutDeprecatedCda0E3CcError()
