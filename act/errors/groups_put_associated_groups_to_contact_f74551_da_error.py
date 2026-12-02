from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GroupsPutAssociatedGroupsToContactF74551DaErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GroupsPutAssociatedGroupsToContactF74551DaError:
    def map(self, status_code: int, content: bytes) -> GroupsPutAssociatedGroupsToContactF74551DaErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


groups_put_associated_groups_to_contact_f74551_da_error_mapper: Final[
    ErrorMapper[GroupsPutAssociatedGroupsToContactF74551DaErrorBody]
] = _GroupsPutAssociatedGroupsToContactF74551DaError()
