from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CompaniesDeleteCompanyB5D7C6B0ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CompaniesDeleteCompanyB5D7C6B0Error:
    def map(self, status_code: int, content: bytes) -> CompaniesDeleteCompanyB5D7C6B0ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


companies_delete_company_b5_d7_c6_b0_error_mapper: Final[
    ErrorMapper[CompaniesDeleteCompanyB5D7C6B0ErrorBody]
] = _CompaniesDeleteCompanyB5D7C6B0Error()
