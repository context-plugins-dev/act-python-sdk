from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CompaniesPostCompany6941Acd1ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CompaniesPostCompany6941Acd1Error:
    def map(self, status_code: int, content: bytes) -> CompaniesPostCompany6941Acd1ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


companies_post_company6941_acd1_error_mapper: Final[
    ErrorMapper[CompaniesPostCompany6941Acd1ErrorBody]
] = _CompaniesPostCompany6941Acd1Error()
