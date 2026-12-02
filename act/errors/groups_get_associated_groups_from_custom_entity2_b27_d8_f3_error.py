from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GroupsGetAssociatedGroupsFromCustomEntity2B27D8F3ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GroupsGetAssociatedGroupsFromCustomEntity2B27D8F3Error:
    def map(self, status_code: int, content: bytes) -> GroupsGetAssociatedGroupsFromCustomEntity2B27D8F3ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


groups_get_associated_groups_from_custom_entity2_b27_d8_f3_error_mapper: Final[
    ErrorMapper[GroupsGetAssociatedGroupsFromCustomEntity2B27D8F3ErrorBody]
] = _GroupsGetAssociatedGroupsFromCustomEntity2B27D8F3Error()
