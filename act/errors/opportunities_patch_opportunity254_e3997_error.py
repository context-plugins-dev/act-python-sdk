from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

OpportunitiesPatchOpportunity254E3997ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _OpportunitiesPatchOpportunity254E3997Error:
    def map(self, status_code: int, content: bytes) -> OpportunitiesPatchOpportunity254E3997ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


opportunities_patch_opportunity254_e3997_error_mapper: Final[
    ErrorMapper[OpportunitiesPatchOpportunity254E3997ErrorBody]
] = _OpportunitiesPatchOpportunity254E3997Error()
