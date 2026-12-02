from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GroupsPutAssociatedGroupsToOpportunity7Bca2FdeErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GroupsPutAssociatedGroupsToOpportunity7Bca2FdeError:
    def map(self, status_code: int, content: bytes) -> GroupsPutAssociatedGroupsToOpportunity7Bca2FdeErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


groups_put_associated_groups_to_opportunity7_bca2_fde_error_mapper: Final[
    ErrorMapper[GroupsPutAssociatedGroupsToOpportunity7Bca2FdeErrorBody]
] = _GroupsPutAssociatedGroupsToOpportunity7Bca2FdeError()
