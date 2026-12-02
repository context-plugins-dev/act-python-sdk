from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GroupsGetGroupsDd9B20F4ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GroupsGetGroupsDd9B20F4Error:
    def map(self, status_code: int, content: bytes) -> GroupsGetGroupsDd9B20F4ErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


groups_get_groups_dd9_b20_f4_error_mapper: Final[
    ErrorMapper[GroupsGetGroupsDd9B20F4ErrorBody]
] = _GroupsGetGroupsDd9B20F4Error()
