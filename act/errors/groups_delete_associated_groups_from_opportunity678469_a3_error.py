from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GroupsDeleteAssociatedGroupsFromOpportunity678469A3ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GroupsDeleteAssociatedGroupsFromOpportunity678469A3Error:
    def map(self, status_code: int, content: bytes) -> GroupsDeleteAssociatedGroupsFromOpportunity678469A3ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


groups_delete_associated_groups_from_opportunity678469_a3_error_mapper: Final[
    ErrorMapper[GroupsDeleteAssociatedGroupsFromOpportunity678469A3ErrorBody]
] = _GroupsDeleteAssociatedGroupsFromOpportunity678469A3Error()
