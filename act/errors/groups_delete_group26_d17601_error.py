from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GroupsDeleteGroup26D17601ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GroupsDeleteGroup26D17601Error:
    def map(self, status_code: int, content: bytes) -> GroupsDeleteGroup26D17601ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


groups_delete_group26_d17601_error_mapper: Final[
    ErrorMapper[GroupsDeleteGroup26D17601ErrorBody]
] = _GroupsDeleteGroup26D17601Error()
