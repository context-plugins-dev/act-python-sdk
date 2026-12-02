from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GroupsDeleteAssociatedGroupsFromContactD64A54E1ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GroupsDeleteAssociatedGroupsFromContactD64A54E1Error:
    def map(self, status_code: int, content: bytes) -> GroupsDeleteAssociatedGroupsFromContactD64A54E1ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


groups_delete_associated_groups_from_contact_d64_a54_e1_error_mapper: Final[
    ErrorMapper[GroupsDeleteAssociatedGroupsFromContactD64A54E1ErrorBody]
] = _GroupsDeleteAssociatedGroupsFromContactD64A54E1Error()
