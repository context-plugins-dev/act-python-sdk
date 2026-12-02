from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UsersDelete3C7F08EdErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UsersDelete3C7F08EdError:
    def map(self, status_code: int, content: bytes) -> UsersDelete3C7F08EdErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


users_delete3_c7_f08_ed_error_mapper: Final[ErrorMapper[UsersDelete3C7F08EdErrorBody]] = _UsersDelete3C7F08EdError()
