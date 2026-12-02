from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GroupsDeleteAssociatedGroupsFromOpportunity4A000B6EErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GroupsDeleteAssociatedGroupsFromOpportunity4A000B6EError:
    def map(self, status_code: int, content: bytes) -> GroupsDeleteAssociatedGroupsFromOpportunity4A000B6EErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


groups_delete_associated_groups_from_opportunity4_a000_b6_e_error_mapper: Final[
    ErrorMapper[GroupsDeleteAssociatedGroupsFromOpportunity4A000B6EErrorBody]
] = _GroupsDeleteAssociatedGroupsFromOpportunity4A000B6EError()
