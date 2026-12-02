from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GeographicsGetContactGeolocations88Fa78BaErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GeographicsGetContactGeolocations88Fa78BaError:
    def map(self, status_code: int, content: bytes) -> GeographicsGetContactGeolocations88Fa78BaErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


geographics_get_contact_geolocations88_fa78_ba_error_mapper: Final[
    ErrorMapper[GeographicsGetContactGeolocations88Fa78BaErrorBody]
] = _GeographicsGetContactGeolocations88Fa78BaError()
