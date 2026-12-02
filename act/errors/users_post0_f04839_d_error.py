from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UsersPost0F04839DErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UsersPost0F04839DError:
    def map(self, status_code: int, content: bytes) -> UsersPost0F04839DErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


users_post0_f04839_d_error_mapper: Final[ErrorMapper[UsersPost0F04839DErrorBody]] = _UsersPost0F04839DError()
