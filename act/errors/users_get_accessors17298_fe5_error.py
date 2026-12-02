from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UsersGetAccessors17298Fe5ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UsersGetAccessors17298Fe5Error:
    def map(self, status_code: int, content: bytes) -> UsersGetAccessors17298Fe5ErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


users_get_accessors17298_fe5_error_mapper: Final[
    ErrorMapper[UsersGetAccessors17298Fe5ErrorBody]
] = _UsersGetAccessors17298Fe5Error()
