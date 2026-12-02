from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CompaniesGetAssociatedCompaniesFromCustomEntity86Bb9475ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CompaniesGetAssociatedCompaniesFromCustomEntity86Bb9475Error:
    def map(self, status_code: int, content: bytes) -> CompaniesGetAssociatedCompaniesFromCustomEntity86Bb9475ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


companies_get_associated_companies_from_custom_entity86_bb9475_error_mapper: Final[
    ErrorMapper[CompaniesGetAssociatedCompaniesFromCustomEntity86Bb9475ErrorBody]
] = _CompaniesGetAssociatedCompaniesFromCustomEntity86Bb9475Error()
