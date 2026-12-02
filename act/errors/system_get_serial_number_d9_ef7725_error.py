from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SystemGetSerialNumberD9Ef7725ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SystemGetSerialNumberD9Ef7725Error:
    def map(self, status_code: int, content: bytes) -> SystemGetSerialNumberD9Ef7725ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


system_get_serial_number_d9_ef7725_error_mapper: Final[
    ErrorMapper[SystemGetSerialNumberD9Ef7725ErrorBody]
] = _SystemGetSerialNumberD9Ef7725Error()
