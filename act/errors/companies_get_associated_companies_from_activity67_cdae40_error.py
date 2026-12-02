from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CompaniesGetAssociatedCompaniesFromActivity67Cdae40ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CompaniesGetAssociatedCompaniesFromActivity67Cdae40Error:
    def map(self, status_code: int, content: bytes) -> CompaniesGetAssociatedCompaniesFromActivity67Cdae40ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


companies_get_associated_companies_from_activity67_cdae40_error_mapper: Final[
    ErrorMapper[CompaniesGetAssociatedCompaniesFromActivity67Cdae40ErrorBody]
] = _CompaniesGetAssociatedCompaniesFromActivity67Cdae40Error()
