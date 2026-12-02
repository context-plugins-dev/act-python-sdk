from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UsersGet8564C547ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UsersGet8564C547Error:
    def map(self, status_code: int, content: bytes) -> UsersGet8564C547ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


users_get8564_c547_error_mapper: Final[ErrorMapper[UsersGet8564C547ErrorBody]] = _UsersGet8564C547Error()
