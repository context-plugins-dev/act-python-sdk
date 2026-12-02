from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UsersGetBf8BffdaErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UsersGetBf8BffdaError:
    def map(self, status_code: int, content: bytes) -> UsersGetBf8BffdaErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


users_get_bf8_bffda_error_mapper: Final[ErrorMapper[UsersGetBf8BffdaErrorBody]] = _UsersGetBf8BffdaError()
