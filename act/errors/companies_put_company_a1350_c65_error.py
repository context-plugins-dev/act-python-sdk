from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CompaniesPutCompanyA1350C65ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CompaniesPutCompanyA1350C65Error:
    def map(self, status_code: int, content: bytes) -> CompaniesPutCompanyA1350C65ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


companies_put_company_a1350_c65_error_mapper: Final[
    ErrorMapper[CompaniesPutCompanyA1350C65ErrorBody]
] = _CompaniesPutCompanyA1350C65Error()
