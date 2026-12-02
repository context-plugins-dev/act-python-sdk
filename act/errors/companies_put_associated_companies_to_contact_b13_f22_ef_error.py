from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CompaniesPutAssociatedCompaniesToContactB13F22EfErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CompaniesPutAssociatedCompaniesToContactB13F22EfError:
    def map(self, status_code: int, content: bytes) -> CompaniesPutAssociatedCompaniesToContactB13F22EfErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


companies_put_associated_companies_to_contact_b13_f22_ef_error_mapper: Final[
    ErrorMapper[CompaniesPutAssociatedCompaniesToContactB13F22EfErrorBody]
] = _CompaniesPutAssociatedCompaniesToContactB13F22EfError()
