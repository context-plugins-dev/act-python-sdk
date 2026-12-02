from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CompaniesGetCompaniesBf3259E6ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CompaniesGetCompaniesBf3259E6Error:
    def map(self, status_code: int, content: bytes) -> CompaniesGetCompaniesBf3259E6ErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


companies_get_companies_bf3259_e6_error_mapper: Final[
    ErrorMapper[CompaniesGetCompaniesBf3259E6ErrorBody]
] = _CompaniesGetCompaniesBf3259E6Error()
