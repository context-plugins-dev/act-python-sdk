from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GroupsGetAssociatedGroupsFromOpportunityB7851Ae9ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GroupsGetAssociatedGroupsFromOpportunityB7851Ae9Error:
    def map(self, status_code: int, content: bytes) -> GroupsGetAssociatedGroupsFromOpportunityB7851Ae9ErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


groups_get_associated_groups_from_opportunity_b7851_ae9_error_mapper: Final[
    ErrorMapper[GroupsGetAssociatedGroupsFromOpportunityB7851Ae9ErrorBody]
] = _GroupsGetAssociatedGroupsFromOpportunityB7851Ae9Error()
