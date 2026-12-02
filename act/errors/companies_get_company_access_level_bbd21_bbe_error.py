from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CompaniesGetCompanyAccessLevelBbd21BbeErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CompaniesGetCompanyAccessLevelBbd21BbeError:
    def map(self, status_code: int, content: bytes) -> CompaniesGetCompanyAccessLevelBbd21BbeErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


companies_get_company_access_level_bbd21_bbe_error_mapper: Final[
    ErrorMapper[CompaniesGetCompanyAccessLevelBbd21BbeErrorBody]
] = _CompaniesGetCompanyAccessLevelBbd21BbeError()
