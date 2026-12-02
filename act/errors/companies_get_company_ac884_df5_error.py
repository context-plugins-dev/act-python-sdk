from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CompaniesGetCompanyAc884Df5ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CompaniesGetCompanyAc884Df5Error:
    def map(self, status_code: int, content: bytes) -> CompaniesGetCompanyAc884Df5ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


companies_get_company_ac884_df5_error_mapper: Final[
    ErrorMapper[CompaniesGetCompanyAc884Df5ErrorBody]
] = _CompaniesGetCompanyAc884Df5Error()
