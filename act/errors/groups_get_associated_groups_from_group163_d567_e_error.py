from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GroupsGetAssociatedGroupsFromGroup163D567EErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GroupsGetAssociatedGroupsFromGroup163D567EError:
    def map(self, status_code: int, content: bytes) -> GroupsGetAssociatedGroupsFromGroup163D567EErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


groups_get_associated_groups_from_group163_d567_e_error_mapper: Final[
    ErrorMapper[GroupsGetAssociatedGroupsFromGroup163D567EErrorBody]
] = _GroupsGetAssociatedGroupsFromGroup163D567EError()
