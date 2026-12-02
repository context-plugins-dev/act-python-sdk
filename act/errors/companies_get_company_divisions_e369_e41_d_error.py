from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CompaniesGetCompanyDivisionsE369E41DErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CompaniesGetCompanyDivisionsE369E41DError:
    def map(self, status_code: int, content: bytes) -> CompaniesGetCompanyDivisionsE369E41DErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


companies_get_company_divisions_e369_e41_d_error_mapper: Final[
    ErrorMapper[CompaniesGetCompanyDivisionsE369E41DErrorBody]
] = _CompaniesGetCompanyDivisionsE369E41DError()
