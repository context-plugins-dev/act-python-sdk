from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

OpportunitiesDeleteAssociatedOpportunitiesFromContact73Bca205ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _OpportunitiesDeleteAssociatedOpportunitiesFromContact73Bca205Error:
    def map(
        self, status_code: int, content: bytes
    ) -> OpportunitiesDeleteAssociatedOpportunitiesFromContact73Bca205ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


opportunities_delete_associated_opportunities_from_contact73_bca205_error_mapper: Final[
    ErrorMapper[OpportunitiesDeleteAssociatedOpportunitiesFromContact73Bca205ErrorBody]
] = _OpportunitiesDeleteAssociatedOpportunitiesFromContact73Bca205Error()
