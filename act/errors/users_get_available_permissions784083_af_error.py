from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UsersGetAvailablePermissions784083AfErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UsersGetAvailablePermissions784083AfError:
    def map(self, status_code: int, content: bytes) -> UsersGetAvailablePermissions784083AfErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


users_get_available_permissions784083_af_error_mapper: Final[
    ErrorMapper[UsersGetAvailablePermissions784083AfErrorBody]
] = _UsersGetAvailablePermissions784083AfError()
