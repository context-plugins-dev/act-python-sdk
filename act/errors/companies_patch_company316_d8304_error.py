from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CompaniesPatchCompany316D8304ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CompaniesPatchCompany316D8304Error:
    def map(self, status_code: int, content: bytes) -> CompaniesPatchCompany316D8304ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


companies_patch_company316_d8304_error_mapper: Final[
    ErrorMapper[CompaniesPatchCompany316D8304ErrorBody]
] = _CompaniesPatchCompany316D8304Error()
