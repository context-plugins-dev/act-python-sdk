from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GroupsGetGroupAccessLevel907B2362ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GroupsGetGroupAccessLevel907B2362Error:
    def map(self, status_code: int, content: bytes) -> GroupsGetGroupAccessLevel907B2362ErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


groups_get_group_access_level907_b2362_error_mapper: Final[
    ErrorMapper[GroupsGetGroupAccessLevel907B2362ErrorBody]
] = _GroupsGetGroupAccessLevel907B2362Error()
