from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SystemGetVersion2833248CErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SystemGetVersion2833248CError:
    def map(self, status_code: int, content: bytes) -> SystemGetVersion2833248CErrorBody:
        match status_code:
            case 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


system_get_version2833248_c_error_mapper: Final[
    ErrorMapper[SystemGetVersion2833248CErrorBody]
] = _SystemGetVersion2833248CError()
