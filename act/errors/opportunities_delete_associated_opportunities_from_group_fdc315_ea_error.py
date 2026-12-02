from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

OpportunitiesDeleteAssociatedOpportunitiesFromGroupFdc315EaErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _OpportunitiesDeleteAssociatedOpportunitiesFromGroupFdc315EaError:
    def map(
        self, status_code: int, content: bytes
    ) -> OpportunitiesDeleteAssociatedOpportunitiesFromGroupFdc315EaErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


opportunities_delete_associated_opportunities_from_group_fdc315_ea_error_mapper: Final[
    ErrorMapper[OpportunitiesDeleteAssociatedOpportunitiesFromGroupFdc315EaErrorBody]
] = _OpportunitiesDeleteAssociatedOpportunitiesFromGroupFdc315EaError()
