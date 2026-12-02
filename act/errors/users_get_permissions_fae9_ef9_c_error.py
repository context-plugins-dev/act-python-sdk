from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UsersGetPermissionsFae9Ef9CErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UsersGetPermissionsFae9Ef9CError:
    def map(self, status_code: int, content: bytes) -> UsersGetPermissionsFae9Ef9CErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


users_get_permissions_fae9_ef9_c_error_mapper: Final[
    ErrorMapper[UsersGetPermissionsFae9Ef9CErrorBody]
] = _UsersGetPermissionsFae9Ef9CError()
