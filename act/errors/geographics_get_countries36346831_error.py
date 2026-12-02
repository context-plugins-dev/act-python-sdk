from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GeographicsGetCountries36346831ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GeographicsGetCountries36346831Error:
    def map(self, status_code: int, content: bytes) -> GeographicsGetCountries36346831ErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


geographics_get_countries36346831_error_mapper: Final[
    ErrorMapper[GeographicsGetCountries36346831ErrorBody]
] = _GeographicsGetCountries36346831Error()
