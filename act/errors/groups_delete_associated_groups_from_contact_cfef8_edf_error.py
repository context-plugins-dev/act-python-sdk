from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GroupsDeleteAssociatedGroupsFromContactCfef8EdfErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GroupsDeleteAssociatedGroupsFromContactCfef8EdfError:
    def map(self, status_code: int, content: bytes) -> GroupsDeleteAssociatedGroupsFromContactCfef8EdfErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


groups_delete_associated_groups_from_contact_cfef8_edf_error_mapper: Final[
    ErrorMapper[GroupsDeleteAssociatedGroupsFromContactCfef8EdfErrorBody]
] = _GroupsDeleteAssociatedGroupsFromContactCfef8EdfError()
