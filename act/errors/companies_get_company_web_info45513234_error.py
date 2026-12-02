from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CompaniesGetCompanyWebInfo45513234ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CompaniesGetCompanyWebInfo45513234Error:
    def map(self, status_code: int, content: bytes) -> CompaniesGetCompanyWebInfo45513234ErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


companies_get_company_web_info45513234_error_mapper: Final[
    ErrorMapper[CompaniesGetCompanyWebInfo45513234ErrorBody]
] = _CompaniesGetCompanyWebInfo45513234Error()
