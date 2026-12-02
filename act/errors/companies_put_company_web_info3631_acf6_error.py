from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CompaniesPutCompanyWebInfo3631Acf6ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CompaniesPutCompanyWebInfo3631Acf6Error:
    def map(self, status_code: int, content: bytes) -> CompaniesPutCompanyWebInfo3631Acf6ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


companies_put_company_web_info3631_acf6_error_mapper: Final[
    ErrorMapper[CompaniesPutCompanyWebInfo3631Acf6ErrorBody]
] = _CompaniesPutCompanyWebInfo3631Acf6Error()
