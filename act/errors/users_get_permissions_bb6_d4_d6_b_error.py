from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UsersGetPermissionsBb6D4D6BErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UsersGetPermissionsBb6D4D6BError:
    def map(self, status_code: int, content: bytes) -> UsersGetPermissionsBb6D4D6BErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


users_get_permissions_bb6_d4_d6_b_error_mapper: Final[
    ErrorMapper[UsersGetPermissionsBb6D4D6BErrorBody]
] = _UsersGetPermissionsBb6D4D6BError()
