from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

HistoryPatchB2B2Dd81ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _HistoryPatchB2B2Dd81Error:
    def map(self, status_code: int, content: bytes) -> HistoryPatchB2B2Dd81ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


history_patch_b2_b2_dd81_error_mapper: Final[ErrorMapper[HistoryPatchB2B2Dd81ErrorBody]] = _HistoryPatchB2B2Dd81Error()
