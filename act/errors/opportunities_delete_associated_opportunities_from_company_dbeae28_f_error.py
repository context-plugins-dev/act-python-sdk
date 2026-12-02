from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

OpportunitiesDeleteAssociatedOpportunitiesFromCompanyDbeae28FErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _OpportunitiesDeleteAssociatedOpportunitiesFromCompanyDbeae28FError:
    def map(
        self, status_code: int, content: bytes
    ) -> OpportunitiesDeleteAssociatedOpportunitiesFromCompanyDbeae28FErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


opportunities_delete_associated_opportunities_from_company_dbeae28_f_error_mapper: Final[
    ErrorMapper[OpportunitiesDeleteAssociatedOpportunitiesFromCompanyDbeae28FErrorBody]
] = _OpportunitiesDeleteAssociatedOpportunitiesFromCompanyDbeae28FError()
