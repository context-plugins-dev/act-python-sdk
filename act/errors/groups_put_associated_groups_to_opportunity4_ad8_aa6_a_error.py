from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GroupsPutAssociatedGroupsToOpportunity4Ad8Aa6AErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GroupsPutAssociatedGroupsToOpportunity4Ad8Aa6AError:
    def map(self, status_code: int, content: bytes) -> GroupsPutAssociatedGroupsToOpportunity4Ad8Aa6AErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


groups_put_associated_groups_to_opportunity4_ad8_aa6_a_error_mapper: Final[
    ErrorMapper[GroupsPutAssociatedGroupsToOpportunity4Ad8Aa6AErrorBody]
] = _GroupsPutAssociatedGroupsToOpportunity4Ad8Aa6AError()
