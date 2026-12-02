from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

OpportunitiesGetAssociatedOpportunitiesFromCompanyD898E4CfErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _OpportunitiesGetAssociatedOpportunitiesFromCompanyD898E4CfError:
    def map(
        self, status_code: int, content: bytes
    ) -> OpportunitiesGetAssociatedOpportunitiesFromCompanyD898E4CfErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


opportunities_get_associated_opportunities_from_company_d898_e4_cf_error_mapper: Final[
    ErrorMapper[OpportunitiesGetAssociatedOpportunitiesFromCompanyD898E4CfErrorBody]
] = _OpportunitiesGetAssociatedOpportunitiesFromCompanyD898E4CfError()
