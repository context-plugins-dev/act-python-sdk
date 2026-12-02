from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CompaniesPutCompanyAccessorsF48F95CaErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CompaniesPutCompanyAccessorsF48F95CaError:
    def map(self, status_code: int, content: bytes) -> CompaniesPutCompanyAccessorsF48F95CaErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


companies_put_company_accessors_f48_f95_ca_error_mapper: Final[
    ErrorMapper[CompaniesPutCompanyAccessorsF48F95CaErrorBody]
] = _CompaniesPutCompanyAccessorsF48F95CaError()
