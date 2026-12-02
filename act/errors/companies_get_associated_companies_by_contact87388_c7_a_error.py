from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CompaniesGetAssociatedCompaniesByContact87388C7AErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CompaniesGetAssociatedCompaniesByContact87388C7AError:
    def map(self, status_code: int, content: bytes) -> CompaniesGetAssociatedCompaniesByContact87388C7AErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


companies_get_associated_companies_by_contact87388_c7_a_error_mapper: Final[
    ErrorMapper[CompaniesGetAssociatedCompaniesByContact87388C7AErrorBody]
] = _CompaniesGetAssociatedCompaniesByContact87388C7AError()
