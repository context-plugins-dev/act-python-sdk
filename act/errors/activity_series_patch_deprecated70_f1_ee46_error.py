from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ActivitySeriesPatchDeprecated70F1Ee46ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ActivitySeriesPatchDeprecated70F1Ee46Error:
    def map(self, status_code: int, content: bytes) -> ActivitySeriesPatchDeprecated70F1Ee46ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


activity_series_patch_deprecated70_f1_ee46_error_mapper: Final[
    ErrorMapper[ActivitySeriesPatchDeprecated70F1Ee46ErrorBody]
] = _ActivitySeriesPatchDeprecated70F1Ee46Error()
