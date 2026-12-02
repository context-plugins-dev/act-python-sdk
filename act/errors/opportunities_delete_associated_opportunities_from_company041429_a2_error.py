from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

OpportunitiesDeleteAssociatedOpportunitiesFromCompany041429A2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _OpportunitiesDeleteAssociatedOpportunitiesFromCompany041429A2Error:
    def map(
        self, status_code: int, content: bytes
    ) -> OpportunitiesDeleteAssociatedOpportunitiesFromCompany041429A2ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


opportunities_delete_associated_opportunities_from_company041429_a2_error_mapper: Final[
    ErrorMapper[OpportunitiesDeleteAssociatedOpportunitiesFromCompany041429A2ErrorBody]
] = _OpportunitiesDeleteAssociatedOpportunitiesFromCompany041429A2Error()
