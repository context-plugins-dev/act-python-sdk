from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UsersGetPermissionsB71A17B9ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UsersGetPermissionsB71A17B9Error:
    def map(self, status_code: int, content: bytes) -> UsersGetPermissionsB71A17B9ErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


users_get_permissions_b71_a17_b9_error_mapper: Final[
    ErrorMapper[UsersGetPermissionsB71A17B9ErrorBody]
] = _UsersGetPermissionsB71A17B9Error()
