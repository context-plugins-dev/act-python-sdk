from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UsersGetPermissionsDd385B36ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UsersGetPermissionsDd385B36Error:
    def map(self, status_code: int, content: bytes) -> UsersGetPermissionsDd385B36ErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


users_get_permissions_dd385_b36_error_mapper: Final[
    ErrorMapper[UsersGetPermissionsDd385B36ErrorBody]
] = _UsersGetPermissionsDd385B36Error()
