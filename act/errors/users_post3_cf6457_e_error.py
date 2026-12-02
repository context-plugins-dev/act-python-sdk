from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UsersPost3Cf6457EErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UsersPost3Cf6457EError:
    def map(self, status_code: int, content: bytes) -> UsersPost3Cf6457EErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


users_post3_cf6457_e_error_mapper: Final[ErrorMapper[UsersPost3Cf6457EErrorBody]] = _UsersPost3Cf6457EError()
