from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GroupsGetGroups99Bf0A48ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GroupsGetGroups99Bf0A48Error:
    def map(self, status_code: int, content: bytes) -> GroupsGetGroups99Bf0A48ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


groups_get_groups99_bf0_a48_error_mapper: Final[
    ErrorMapper[GroupsGetGroups99Bf0A48ErrorBody]
] = _GroupsGetGroups99Bf0A48Error()
