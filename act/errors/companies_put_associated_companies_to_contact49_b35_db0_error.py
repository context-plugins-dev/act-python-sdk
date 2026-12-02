from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CompaniesPutAssociatedCompaniesToContact49B35Db0ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CompaniesPutAssociatedCompaniesToContact49B35Db0Error:
    def map(self, status_code: int, content: bytes) -> CompaniesPutAssociatedCompaniesToContact49B35Db0ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


companies_put_associated_companies_to_contact49_b35_db0_error_mapper: Final[
    ErrorMapper[CompaniesPutAssociatedCompaniesToContact49B35Db0ErrorBody]
] = _CompaniesPutAssociatedCompaniesToContact49B35Db0Error()
