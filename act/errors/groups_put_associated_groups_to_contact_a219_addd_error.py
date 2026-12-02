from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GroupsPutAssociatedGroupsToContactA219AdddErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GroupsPutAssociatedGroupsToContactA219AdddError:
    def map(self, status_code: int, content: bytes) -> GroupsPutAssociatedGroupsToContactA219AdddErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


groups_put_associated_groups_to_contact_a219_addd_error_mapper: Final[
    ErrorMapper[GroupsPutAssociatedGroupsToContactA219AdddErrorBody]
] = _GroupsPutAssociatedGroupsToContactA219AdddError()
