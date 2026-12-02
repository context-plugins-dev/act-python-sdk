from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GroupsGetAssociatedGroupsFromContact584D5498ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GroupsGetAssociatedGroupsFromContact584D5498Error:
    def map(self, status_code: int, content: bytes) -> GroupsGetAssociatedGroupsFromContact584D5498ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


groups_get_associated_groups_from_contact584_d5498_error_mapper: Final[
    ErrorMapper[GroupsGetAssociatedGroupsFromContact584D5498ErrorBody]
] = _GroupsGetAssociatedGroupsFromContact584D5498Error()
