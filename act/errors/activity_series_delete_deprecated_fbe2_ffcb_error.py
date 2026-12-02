from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ActivitySeriesDeleteDeprecatedFbe2FfcbErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ActivitySeriesDeleteDeprecatedFbe2FfcbError:
    def map(self, status_code: int, content: bytes) -> ActivitySeriesDeleteDeprecatedFbe2FfcbErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


activity_series_delete_deprecated_fbe2_ffcb_error_mapper: Final[
    ErrorMapper[ActivitySeriesDeleteDeprecatedFbe2FfcbErrorBody]
] = _ActivitySeriesDeleteDeprecatedFbe2FfcbError()
